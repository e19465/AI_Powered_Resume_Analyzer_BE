from rest_framework.views import APIView
from rest_framework import status
from .models import (
    Plan,
    CreditAccount
)
from .serializers import PlanSerializer
from utils.api_response import ApiResponse
from rest_framework.exceptions import  NotFound
from rest_framework.permissions import IsAdminUser
from utils.custom_exceptions import (
    BadRequest,
    SomethingWentWrong
)
from analyzer.models import Resume
from django.conf import settings
from rest_framework.permissions import AllowAny
##############################################################################################


"""
1. API to create a new plan
"""
class CreatePlanView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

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
class ListPlansView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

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
class GetSinglePlanView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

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
class UpdatePlanView(APIView):
    permission_classes = [IsAdminUser]
    serializer_class = PlanSerializer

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
class DeletePlanView(APIView):
    permission_classes = [IsAdminUser]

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
class AvailabeCreditsAnalysisCountView(APIView):
    permission_classes = [AllowAny]
    def get(self, request, *args, **kwargs):
        try:
            # user = request.user
            # credit_account = CreditAccount.objects.get(user=user)
            # available_credits = credit_account.credits
            # resume_count = Resume.objects.filter(user=user).count()
            # price_per_resume = settings.PRICE_PER_RESUME
            # response = {
            #     "available_credits": available_credits,
            #     "resume_count": resume_count,
            #     "price_per_resume": price_per_resume,
            # }
            raise Exception("test")
            return ApiResponse.success(
                message="Available credits analysis count fetched successfully",
                data=response,
                status_code=status.HTTP_200_OK)
        except CreditAccount.DoesNotExist:
            raise NotFound(f"Credit account for user user.id not found")
        except Exception as e:
            print(f"[Available Credits Analysis Count Error] : {e}")
            raise SomethingWentWrong("Something went wrong while fetching available credits analysis count")

