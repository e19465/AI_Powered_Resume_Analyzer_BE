import uuid
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.parsers import MultiPartParser
from utils.deepseek import ResumeAnalyzer
from django.db.models import Count, Avg, Max
from rest_framework.exceptions import (
    NotFound, 
    PermissionDenied
)
from .models import (
    JobDescription, 
    Resume, 
    AnalysisResult, 
    AnalysisTitles
)
from utils.cloudinary import (
    upload_file, 
    delete_multiple_files_by_urls
)
from .schemas import (
    analyzer_class,
    analyzer_post,
    group_results_by_analysis_class,
    group_results_by_analysis_get,
    get_analysis_by_analysis_uuid_class,
    get_analysis_by_analysis_uuid_get,
    delete_all_analysis_results_class,
    delete_all_analysis_results_delete,
    delete_analysis_group_class,
    delete_analysis_group_delete,
    delete_single_analysis_result_class,
    delete_single_analysis_result_delete,
    get_recent_analysis_results_class,
    get_recent_analysis_results_get
)
from .serializers import (
    ResumeSerializer, 
    AnalysisResultSerializer,
)
from django.db import transaction
from utils.api_response import ApiResponse
from utils.custom_exceptions import (
    BadRequest, 
    SomethingWentWrong,
    InsufficientCredits
)
from collections import defaultdict
from utils.constants import RESUME_FOLDER
from helpers.credits import (
    can_deduct_credits, 
    deduct_credits, 
    check_file_count_with_user_plan
)
from django.conf import settings
##############################################################################################



"""
1. API to analyze resumes against a job description
"""
@analyzer_class
class AnalyzeResumeView(APIView):
    parser_classes = [MultiPartParser]

    @analyzer_post
    def post(self, request, *args, **kwargs):
        try:
            request_user = request.user


            # Retrieve job description and resumes from request
            job_description_text = request.POST.get("job_description")
            resume_files = request.FILES.getlist("resumes") or []
            title = request.POST.get("title")

            # check if the user has enough credits to deduct
            can_deduct_credits(request_user, settings.PRICE_PER_RESUME)

            # check if the user has reached the maximum number of files for their plan
            check_file_count_with_user_plan(request_user, len(resume_files))

            # Save job description to the database
            job_desc = JobDescription.objects.create(
                user=request_user,
                text=job_description_text
            )

            analyzer = ResumeAnalyzer()
            resumes_data = []
            resume_instances = []

            for file in resume_files:
                file_name = file.name if file.name else "untitled"
                try:
                    # Upload the file and create Resume object
                    file_url = upload_file(file, RESUME_FOLDER)

                    if not file_url:
                        raise SomethingWentWrong("Error uploading file to Cloudinary")
                    

                    resume = Resume(user=request_user, file=file_url, original_filename=file_name)
                    resume_instances.append(resume)

                    # Extract text from resume
                    resume_text = analyzer.extract_text(file)
                    if resume_text.strip():  # Only add to list if resume has valid content
                        resumes_data.append({
                            "text": resume_text
                        })
                except Exception as e:
                    print(f"[Resume Processing Error] {file_name}: {e}")
                    raise SomethingWentWrong(f"Something went wrong while processing resume {file_name}")

            if not resumes_data:
                raise BadRequest("No valid resumes processed")

            # Save all Resume objects in batch
            resumes = Resume.objects.bulk_create(resume_instances)

            # After bulk_create, populate the resumes_data with the actual resume ids
            for i, resume in enumerate(resumes):
                resumes_data[i]["id"] = resume.id

            # Analyze all resumes in batch
            results = analyzer.compare_multiple_resumes(resumes_data, job_description_text)

            # Generate a unique analysis ID for this batch of analyses
            analysis_uuid = uuid.uuid4()

            if not results or "analyses" not in results:
                raise SomethingWentWrong("Error analyzing resumes: Invalid analysis result.")

            # Prepare a list of AnalysisResult objects to save in bulk
            analysis_results = [
                AnalysisResult(
                    resume_id=analysis["resume_id"],
                    job_description=job_desc,
                    score=analysis["score"],
                    strengths=analysis["strengths"],
                    improvements=analysis["improvements"],
                    is_best_match=(analysis["resume_id"] == results["best_match"]),
                    analysis=analysis_uuid
                )
                for analysis in results["analyses"]
            ]

            # Batch insert AnalysisResult objects into the database
            AnalysisResult.objects.bulk_create(analysis_results)

            # Create AnalysisTitles object
            AnalysisTitles.objects.create(
                title=title,
                analysis=analysis_uuid
            )

            response = {
                "analysis": str(analysis_uuid),
                "results": [
                    {
                        "score": analysis["score"],
                        "strengths": analysis["strengths"],
                        "improvements": analysis["improvements"],
                        "resume_id": analysis["resume_id"],
                        "original_filename": next((r.original_filename for r in resumes if r.id == analysis["resume_id"]), ""),
                        "file_url": next((r.file for r in resumes if r.id == analysis["resume_id"]), "")
                    }
                    for analysis in results["analyses"]
                ],
                "best_match": results["best_match"]
            }

            try:
                # deduct credits from the user's account
                resume_count = len(resume_files)
                deduct_credits(
                    request_user, 
                    resume_count * settings.PRICE_PER_RESUME,
                    description=f"Deducted {resume_count} * {settings.PRICE_PER_RESUME} credits for resume analysis"
                )
            except Exception as e:
                print(f"[Deduct Credits Error] : {e}")

            # Return the response with results and analysis
            return ApiResponse.success(
                message="Analysis results processed successfully", 
                data=response, 
                status_code=status.HTTP_201_CREATED
            )
        
        except InsufficientCredits as e:
            raise e
        except BadRequest as e:
            raise e
        except SomethingWentWrong as e:
            raise e
        except Exception as e:
            print(f"[Analyze Resume Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while analyzing resumes")



"""
2. API to group analysis results by analysis UUID
"""
@group_results_by_analysis_class
class GroupResultsByAnalysisView(APIView):

    @group_results_by_analysis_get
    def get(self, request, *args, **kwargs):
        try:
            user = request.user

            # Aggregate the results by analysis UUID (analysis field) but only for the current user's resumes
            analysis_results = AnalysisResult.objects.filter(
                resume__user=user  # Filter by the user associated with the resume
            ).values('analysis').annotate(
                resume_count=Count('id'),
                avg_score=Avg('score'),
                date=Max('analysis_date')
            ).order_by('analysis')

            # Prepare a list to store grouped results
            grouped_results = []

            for result in analysis_results:
                # Get the title for this analysis
                try:
                    title_obj = AnalysisTitles.objects.get(analysis=result['analysis'])
                    title = title_obj.title
                except AnalysisTitles.DoesNotExist:
                    title = "Untitled"

                grouped_results.append({
                    'analysis_uuid': str(result['analysis']),
                    'resume_count': result['resume_count'],
                    'avg_score': round(result['avg_score'], 2),
                    'date': result['date'],
                    'title': title
                })

            # Send the grouped results as a response
            return ApiResponse.success(
                message="Grouped results fetched successfully", 
                data=grouped_results, 
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            print(f"[Group Results Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while fetching grouped results")



"""
3. API to get analysis by analysis UUID
"""
@get_analysis_by_analysis_uuid_class
class GetAnalysisByAnalysisUUIDView(APIView):

    @get_analysis_by_analysis_uuid_get
    def get(self, request,analysis_uuid, *args, **kwargs):
        try:
            user = request.user
            try:
                analysis_uuid = uuid.UUID(analysis_uuid)
            except ValueError:
                raise BadRequest("Invalid Analysis ID")

            analysis_results = AnalysisResult.objects.filter(analysis=analysis_uuid, resume__user=user)

            if not analysis_results.exists():
                raise NotFound("No analysis results found for the provided UUID.")

            # Get analysis results and add resume details
            analysis_results_data = AnalysisResultSerializer(analysis_results, many=True).data
            job_description_data = analysis_results_data[0]['job_description']

            for result in analysis_results_data:
                resume = Resume.objects.get(id=result['resume']['id'])
                resume_data = ResumeSerializer(resume).data
                result['resume_details'] = resume_data

            response = {
                'job_description': job_description_data,
                'results': analysis_results_data
            }


            return ApiResponse.success(
                message="Analysis results fetched successfully", 
                data=response, 
                status_code=status.HTTP_200_OK
            )
        
        except BadRequest as e:
            raise e
        except NotFound as e:
            raise e
        except Exception as e:
            print(f"[Get Analysis By Analysis UUID Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while fetching analysis")



"""
4. API to delete all analysis results for the current user
"""
@delete_all_analysis_results_class
class DeleteAllAnalysisResultsView(APIView):

    @delete_all_analysis_results_delete
    def delete(self, request, *args, **kwargs):
        try:
            user = request.user
            results = AnalysisResult.objects.filter(resume__user=user)

            if not results.exists():
                raise NotFound("No analysis results found for this user.")

            # Get the resume IDs and their associated file URLs
            resume_ids = list(results.values_list('resume_id', flat=True))
            resumes = Resume.objects.filter(id__in=resume_ids, user=user)
            
            # Collect all file URLs to delete
            file_urls = [resume.file for resume in resumes]

            # Now delete the AnalysisResults, Resumes, and JobDescriptions
            job_ids = list(results.values_list('job_description_id', flat=True))

            # Get all analysis UUIDs
            analysis_uuids = list(results.values_list('analysis', flat=True))

            with transaction.atomic():
                results.delete()
                resumes.delete()
                JobDescription.objects.filter(id__in=job_ids, user=user).delete()
                AnalysisTitles.objects.filter(analysis__in=analysis_uuids).delete()
            
            # Delete the files first (Cloudinary deletion)
            if file_urls:
                 delete_multiple_files_by_urls(file_urls, folder_name=RESUME_FOLDER)
                

            # Return a success response
            return ApiResponse.success(
                message="All your analysis results and related data have been deleted.",
                status_code=status.HTTP_200_OK
            )
        except NotFound as e:
            raise e
        except Exception as e:
            print(f"[Delete All Analysis Results Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while deleting all analysis results")



"""
5. API to delete a single analysis group by analysis UUID
"""
@delete_analysis_group_class
class DeleteAnalysisGroupView(APIView):

    @delete_analysis_group_delete
    def delete(self, request, analysis_uuid, *args, **kwargs):
        try:
            # Validate the analysis UUID
            try:
                analysis_uuid = uuid.UUID(analysis_uuid)
            except ValueError:
                raise BadRequest("Invalid Analysis ID")

            user = request.user
            results = AnalysisResult.objects.filter(analysis=analysis_uuid)

            if not results.exists():
                raise NotFound("No analysis results found for the provided UUID.")

            if not results.filter(resume__user=user).exists():
                raise PermissionDenied("You do not have permission to delete this analysis group.")

            # Collect IDs before deleting results
            resume_ids = list(results.values_list('resume_id', flat=True))
            job_ids = list(results.values_list('job_description_id', flat=True))

            # Collect the URLs of the associated files for deletion
            resume_files = list(Resume.objects.filter(id__in=resume_ids).values_list('file', flat=True))
            
            with transaction.atomic():
                results.delete()
                Resume.objects.filter(id__in=resume_ids, user=user).delete()
                JobDescription.objects.filter(id__in=job_ids, user=user).delete()
                AnalysisTitles.objects.filter(analysis=analysis_uuid).delete()

            if resume_files:
                delete_multiple_files_by_urls(resume_files, folder_name=RESUME_FOLDER)

            # return Response
            return ApiResponse.success(
                message=f"Analysis results for UUID {analysis_uuid} and related data deleted.",
                status_code=status.HTTP_204_NO_CONTENT
            )
        except BadRequest as e:
            raise e
        except NotFound as e:
            raise e
        except PermissionDenied as e:
            raise e
        except Exception as e:
            print(f"[Delete Analysis Group Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while deleting group of analysis")



"""
6. API to delete a single analysis result by its ID
"""
@delete_single_analysis_result_class
class DeleteSingleAnalysisResultView(APIView):

    @delete_single_analysis_result_delete
    def delete(self, request, analysis_result_id, *args, **kwargs):
        try:
            result = AnalysisResult.objects.get(id=analysis_result_id)

            if result.resume.user != request.user:
                raise PermissionDenied(
                    "You do not have permission to delete this analysis result."
                )

            resume = result.resume
            job_description = result.job_description

            # Collect the URL of the resume file for deletion
            resume_file_url = resume.file
            resume_files = [resume_file_url]  # Prepare the list of URLs to delete

            with transaction.atomic():
                # Check if there are other analysis results for this job description
                other_results_exist = AnalysisResult.objects.filter(
                    job_description=job_description
                ).exclude(id=analysis_result_id).exists()

                result.delete()
                resume.delete()
                
                # Only delete job description if no other analysis results reference it
                if not other_results_exist:
                    job_description.delete()

            if resume_file_url and resume_files:
                delete_multiple_files_by_urls(resume_files, folder_name=RESUME_FOLDER)

            # return Response
            return ApiResponse.success(
                message=f"AnalysisResult {analysis_result_id} and related data deleted.",
                status_code=status.HTTP_204_NO_CONTENT
            )
        except AnalysisResult.DoesNotExist:
            raise NotFound("AnalysisResult not found.")
        except PermissionDenied as e:
            raise e
        except Exception as e:
            print(f"[Delete Single Analysis Result Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while deleting analysis result by ID")



"""
7. API to get recent analysis results
"""
@get_recent_analysis_results_class
class GetRecentAnalysisResultsView(APIView):

    @get_recent_analysis_results_get
    def get(self, request, *args, **kwargs):
        try:
            user = request.user
            try:
                limit = int(request.query_params.get("limit", 5))
            except ValueError:
                limit = 5

            # Fetch results with prefetch_related and select_related
            results = (
                AnalysisResult.objects
                .filter(resume__user=user)
                .order_by('-analysis_date')
                .select_related('resume', 'job_description')
                .prefetch_related('resume__user')  # if needed
                .only(  # Specify only needed fields
                    'id',
                    'analysis',
                    'analysis_date',
                    'score',
                    'is_best_match',
                    'resume__id',
                    'resume__original_filename',
                    'resume__file',
                    'job_description__text'
                )[:limit]
            )

            # Get analysis UUIDs for batch title fetching
            analysis_uuids = {result.analysis for result in results}
            
            # Fetch all titles in one query
            titles = {
                title.analysis: title.title 
                for title in AnalysisTitles.objects.filter(analysis__in=analysis_uuids)
            }

            # Group by analysis UUID
            grouped = defaultdict(list)
            for result in results:
                grouped[result.analysis].append(result)

            response_data = []
            for analysis_uuid, items in grouped.items():
                first = items[0]
                
                resumes_data = []
                for r in items:
                    resumes_data.append({
                        "id": r.resume.id,
                        "original_filename": r.resume.original_filename,
                        "file": r.resume.file if r.resume.file else None,
                        "score": r.score,
                        "is_best_match": r.is_best_match
                    })

                response_data.append({
                    "id": str(first.id),
                    "analysis": str(analysis_uuid),
                    "title": titles.get(analysis_uuid, f"{first.job_description.text} Analysis"),
                    "analysis_date": first.analysis_date.date(),
                    "resumes": resumes_data
                })

            return ApiResponse.success(
                message="Recent analysis results fetched successfully",
                data=response_data,
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            print(f"[Get Recent Analysis Results Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching recent analysis results")

