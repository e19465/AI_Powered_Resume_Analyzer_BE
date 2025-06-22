import uuid
from collections import defaultdict
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.parsers import MultiPartParser
from utils.deepseek import ResumeAnalyzer
from django.db.models import Count, Avg, Max, OuterRef, Subquery
from django.db import transaction
from django.conf import settings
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
    AnalysisResultSerializer,
)
from utils.api_response import ApiResponse
from utils.custom_exceptions import (
    BadRequest, 
    SomethingWentWrong,
    InsufficientCredits
)
from utils.shared import (
    upload_file_to_aws_return_url,
    delete_files_from_aws
)
from helpers.credits import (
    can_deduct_credits, 
    deduct_credits, 
    check_file_count_with_user_plan
)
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

            if not title or not job_description_text:
                raise BadRequest("Title and job description are required")

            # check if the user has enough credits to deduct
            # can_deduct_credits(request_user, settings.PRICE_PER_RESUME)

            # check if the user has reached the maximum number of files for their plan
            check_file_count_with_user_plan(request_user, len(resume_files))

            # Save job description to the database
            job_desc = JobDescription.objects.create(
                user=request_user,
                text=job_description_text
            )

            analysis_title = AnalysisTitles.objects.create(
                text=title
            )

            analyzer = ResumeAnalyzer()
            resumes_data = []
            resume_instances = []
            file_urls = []

            for file in resume_files:
                file_name = file.name if file.name else "untitled"
                file_url = None
                try:
                    # Upload the file and create Resume object
                    # file_url = upload_file(file, RESUME_FOLDER)
                    file_url = upload_file_to_aws_return_url(file, request_user.id)

                    # delete the job description and analysis title if the file is invalid
                    if not file_url:
                        print("[Error uploading file] : URL not received Deleting job description and analysis title")
                        job_desc.delete()
                        analysis_title.delete()
                        raise SomethingWentWrong("Error uploading file")

                    file_urls.append(file_url)
                    resume = Resume(user=request_user, file=file_url, original_filename=file_name)
                    resume_instances.append(resume)

                    # Extract text from resume
                    resume_text = analyzer.extract_text(file)
                    if resume_text.strip():  # Only add to list if resume has valid content
                        resumes_data.append({
                            "text": resume_text
                        })
                except Exception as e:
                    # delete the job description and analysis title if the resume is invalid
                    print("[Error processing resume] : Deleting job description and analysis title")
                    job_desc.delete()
                    analysis_title.delete()
                    if file_url:
                        # delete the file from AWS S3
                        delete_files_from_aws([file_url])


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

            # delete the job description and analysis title if the analysis is invalid
            if not results or "analyses" not in results:
                job_desc.delete()
                analysis_title.delete()
                Resume.objects.filter(id__in=[r.id for r in resumes if r.id]).delete()
                if file_urls:
                    delete_files_from_aws(file_urls)
                print("[Error analyzing resumes] : Invalid analysis result. Deleting job description and analysis title, and resume files")
                raise SomethingWentWrong("Error analyzing resumes: Invalid analysis result.")

            # Prepare a list of AnalysisResult objects to save in bulk
            analysis_results = [
                AnalysisResult(
                    resume_id=analysis["resume_id"],
                    job_description=job_desc,
                    title=analysis_title,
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

            # Subquery to get one title per group (e.g., the latest one)
            title_subquery = AnalysisResult.objects.filter(
                analysis=OuterRef('analysis')
            ).order_by('-analysis_date').values('title__text')[:1]

            analysis_results = AnalysisResult.objects.filter(
                resume__user=user
            ).values('analysis').annotate(
                resume_count=Count('id'),
                avg_score=Avg('score'),
                date=Max('analysis_date'),
                title=Subquery(title_subquery)
            ).order_by('analysis')

            return ApiResponse.success(
                message="Grouped results fetched successfully", 
                data=analysis_results, 
                status_code=status.HTTP_200_OK
            )

        except Exception as e:
            print(f"[Group Results Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching grouped results")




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

            title = analysis_results.first().title.text

            response = {
                "title": title,
                "results": analysis_results_data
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
            title_ids = list(results.values_list('title_id', flat=True))

            with transaction.atomic():
                results.delete()
                resumes.delete()
                JobDescription.objects.filter(id__in=job_ids, user=user).delete()
                AnalysisTitles.objects.filter(id__in=title_ids).delete()
            
            # Delete the files first (Cloudinary deletion)
            if file_urls:
                # delete_multiple_files_by_urls(file_urls, folder_name=RESUME_FOLDER)
                delete_files_from_aws(file_urls)
                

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
            resume_ids = list(results.values_list('resume_id', flat=True).distinct())
            resume_files = list(Resume.objects.filter(id__in=resume_ids).values_list('file', flat=True).distinct())
            job_ids = list(results.values_list('job_description_id', flat=True).distinct())
            title_ids = list(results.values_list('title_id', flat=True).distinct())

            
            print("[Delete Analysis Group] : Deleting analysis results, resumes, job descriptions, and analysis titles")
            print("Deleting Resume Ids: ", resume_ids)
            print("Deleting Job Ids: ", job_ids)
            print("Deleting Title Ids: ", title_ids)
            print("Deleting Resume Files: ", resume_files)

            with transaction.atomic():
                results.delete()
                Resume.objects.filter(id__in=resume_ids, user=user).delete()
                JobDescription.objects.filter(id__in=job_ids, user=user).delete()
                AnalysisTitles.objects.filter(id__in=title_ids).delete()
                if resume_files:
                    delete_files_from_aws(resume_files)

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
            result = AnalysisResult.objects.select_related("resume", "job_description", "title").get(id=analysis_result_id)

            if result.resume.user != request.user:
                raise PermissionDenied("You do not have permission to delete this analysis result.")

            resume = result.resume
            job_description = result.job_description
            title = result.title
            resume_file_url = resume.file

            with transaction.atomic():
                result.delete()

                # Delete resume only if not referenced elsewhere
                if not AnalysisResult.objects.filter(resume=resume).exists():
                    resume.delete()
                    if resume_file_url:
                        # delete_multiple_files_by_urls([resume_file_url], folder_name=RESUME_FOLDER)
                        delete_files_from_aws([resume_file_url])

                # Delete job_description if unused
                if not AnalysisResult.objects.filter(job_description=job_description).exists():
                    job_description.delete()

                # Delete analysis title if no result references it
                if not AnalysisResult.objects.filter(title=title).exists():
                    title.delete()

            return ApiResponse.success(
                message=f"AnalysisResult {analysis_result_id} and related data deleted.",
                status_code=status.HTTP_204_NO_CONTENT
            )

        except AnalysisResult.DoesNotExist:
            raise NotFound("AnalysisResult not found.")
        except PermissionDenied:
            raise
        except Exception as e:
            print(f"[Delete Single Analysis Result Error]: {e}")
            raise SomethingWentWrong("Something went wrong while deleting the analysis result.")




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
                .select_related('resume', 'title')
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
                    'title__text'
                )[:limit]
            )

            # Get analysis UUIDs for batch title fetching
            analysis_uuids = {result.analysis for result in results}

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
                    "id": first.id,
                    "analysis": str(analysis_uuid),
                    "title": first.title.text,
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

