from rest_framework.views import APIView
from rest_framework import status
from .models import (
    Plan,
    CreditAccount,
    UserPlanProfile
)
from .serializers import (
    PlanSerializer, 
    UserPlanProfileSerializer
)
from utils.api_response import ApiResponse
from rest_framework.exceptions import  NotFound
from rest_framework.permissions import IsAdminUser
from utils.custom_exceptions import (
    BadRequest,
    SomethingWentWrong
)
from .schemas import (
    get_user_plan_class,
    get_user_plan_get,
    list_plans_class,
    list_plans_get,
    create_plan_class,
    create_plan_post,
    get_single_plan_class,
    get_single_plan_get,
    update_plan_class,
    update_plan_put,
    delete_plan_class,
    delete_plan_delete,
    availabe_credits_analysis_count_class,
    availabe_credits_analysis_count_get
)
from analyzer.models import Resume
from django.conf import settings
##############################################################################################


"""
1. API to create a new plan
"""
@create_plan_class
class CreatePlanView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

    @create_plan_post
    def post(self, request):
        try:
            serializer = self.serializer_class(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return ApiResponse.success(
                    message="Plan created successfully",
                    data=serializer.data,
                    status_code=status.HTTP_201_CREATED
                )
            raise BadRequest(serializer.errors)
        except Exception as e:
            print(f"[Create Plan Error] : {e}")
            raise SomethingWentWrong("Something went wrong while creating plan")



"""
2. API to list all plans
"""
@list_plans_class
class ListPlansView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

    @list_plans_get
    def get(self, request):
        try:
            plans = Plan.objects.all()
            serializer = self.serializer_class(plans, many=True)
            return ApiResponse.success(
                message="Plans fetched successfully",
                data=serializer.data,
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            print(f"[List Plans Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching all plans")
    


"""
3. API to get a single plan
"""
@get_single_plan_class
class GetSinglePlanView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

    @get_single_plan_get
    def get(self, request, plan_id):
        try:
            plan = Plan.objects.get(id=plan_id)
            serializer = self.serializer_class(plan)
            return ApiResponse.success(
                message="Plan fetched successfully",
                data=serializer.data,
                status_code=status.HTTP_200_OK
            )
        except Plan.DoesNotExist:
            raise NotFound(f"Plan with id {plan_id} not found")
        except Exception as e:
            print(f"[Get Single Plan Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching plan")



"""
4. API to update a plan
"""
@update_plan_class
class UpdatePlanView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

    @update_plan_put
    def put(self, request, plan_id):
        try:
            plan = Plan.objects.get(id=plan_id)
            serializer = self.serializer_class(plan, data=request.data, partial=False)
            if serializer.is_valid():
                serializer.save()
                return ApiResponse.success(
                    message="Plan updated successfully",
                    data=serializer.data,
                    status_code=status.HTTP_200_OK
                )
            raise BadRequest(serializer.errors)
        except Exception as e:
            print(f"[Update Plan Error] : {e}")
            raise SomethingWentWrong("Something went wrong while updating plan")



"""
5. API to delete a plan
"""
@delete_plan_class
class DeletePlanView(APIView):
    permission_classes = [IsAdminUser]

    @delete_plan_delete
    def delete(self, request, plan_id):
        try:
            plan = Plan.objects.get(id=plan_id)
            plan.delete()
            return ApiResponse.success(
                message="Plan deleted successfully",
                status_code=status.HTTP_204_NO_CONTENT
            )
        except Plan.DoesNotExist:
            raise NotFound(f"Plan with id {plan_id} not found")
        except Exception as e:
            print(f"[Delete Plan Error] : {e}")
            raise SomethingWentWrong("Something went wrong while deleting plan")



"""
6. API to get the available credits and analysis count
"""
@availabe_credits_analysis_count_class
class AvailabeCreditsAnalysisCountView(APIView):

    @availabe_credits_analysis_count_get
    def get(self, request, *args, **kwargs):
        try:
            user = request.user
            credit_account = CreditAccount.objects.get(user=user)
            available_credits = credit_account.credits
            resume_count = Resume.objects.filter(user=user).count()
            price_per_resume = settings.PRICE_PER_RESUME
            response = {
                "available_credits": available_credits,
                "resume_count": resume_count,
                "price_per_resume": price_per_resume,
            }
            return ApiResponse.success(
                message="Available credits analysis count fetched successfully",
                data=response,
                status_code=status.HTTP_200_OK)
        except CreditAccount.DoesNotExist:
            raise NotFound(f"Credit account for user user.id not found")
        except Exception as e:
            print(f"[Available Credits Analysis Count Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching available credits analysis count")



"""
7. API to get the user plan
"""
@get_user_plan_class
class GetUserPlanView(APIView):

    @get_user_plan_get
    def get(self, request, *args, **kwargs):
        try:
            user = request.user
            user_plan = UserPlanProfile.objects.get(user=user)
            serializer = UserPlanProfileSerializer(user_plan)

            return ApiResponse.success(
                message="User plan fetched successfully",
                data=serializer.data,
                status_code=status.HTTP_200_OK
            )
        except UserPlanProfile.DoesNotExist:
            raise NotFound(f"User plan for user not found")
        except Exception as e:
            print(f"[Get User Plan Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching user plan")
