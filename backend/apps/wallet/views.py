from rest_framework.views import APIView
from rest_framework import status
from .models import Plan
from .serializers import PlanSerializer
from utils.api_response import ApiResponse
from rest_framework.exceptions import ValidationError, NotFound
from rest_framework.permissions import IsAdminUser
from utils.custom_exceptions import BadRequest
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
            raise ValidationError(str(e))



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
            raise e
    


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
            raise e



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
            raise ValidationError(str(e))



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
            raise e

