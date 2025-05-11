from rest_framework.views import APIView
from rest_framework import status
from .models import PricingTier
from .serializers import PricingTierSerializer
from rest_framework.exceptions import ValidationError, NotFound, PermissionDenied
from rest_framework.permissions import AllowAny, IsAdminUser
from utils.api_response import ApiResponse
from utils.custom_exceptions import BadRequest
##############################################################################################

# Create
class PricingTierCreateAPIView(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        try:
            serializer = PricingTierSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return ApiResponse.success(
                    message="Pricing tier created successfully",
                    data=serializer.data,
                    status_code=status.HTTP_201_CREATED
                )
            raise BadRequest(serializer.errors)
        except PermissionDenied as e:
            raise e
        except BadRequest as e:
            raise e
        except Exception as e:
            print("An error occurred:", str(e))
            raise ValidationError(str(e))

# Read
class PricingTierListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        try:
            tiers = PricingTier.objects.all()
            serializer = PricingTierSerializer(tiers, many=True)
            return ApiResponse.success(
                message="Pricing tiers fetched successfully",
                data=serializer.data,
                    status_code=status.HTTP_200_OK
                )
        except Exception as e:
            raise ValidationError(str(e))

class PricingTierDetailAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, **kwargs):
        try:
            pricing_id = kwargs['pricing_id']
            tier = PricingTier.objects.get(id=pricing_id)
            serializer = PricingTierSerializer(tier)
            return ApiResponse.success(
                message="Pricing tier fetched successfully",
                data=serializer.data,
                    status_code=status.HTTP_200_OK
                )
        except PricingTier.DoesNotExist:
            raise NotFound(detail="Pricing tier not found")
        except Exception as e:
            raise ValidationError(str(e))

# Update
class PricingTierUpdateAPIView(APIView):
    permission_classes = [IsAdminUser]

    def put(self, request, **kwargs):
        try:
            pricing_id = kwargs['pricing_id']   
            tier = PricingTier.objects.get(id=pricing_id)
            serializer = PricingTierSerializer(tier, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return ApiResponse.success(
                    message="Pricing tier updated successfully",
                    data=serializer.data,
                        status_code=status.HTTP_200_OK
                    )
            raise BadRequest(serializer.errors)
        except PricingTier.DoesNotExist:
            raise NotFound(detail="Pricing tier not found")
        except BadRequest as e:
            raise e
        except Exception as e:
            raise ValidationError(str(e))

# Delete
class PricingTierDeleteAPIView(APIView):
    permission_classes = [IsAdminUser]
    
    def delete(self, request, **kwargs):
        try:
            pricing_id = kwargs['pricing_id']
            tier = PricingTier.objects.get(id=pricing_id)
            tier.delete()
            return ApiResponse.success(
                message="Pricing tier deleted successfully",
                status_code=status.HTTP_204_NO_CONTENT
            )
        except PricingTier.DoesNotExist:
            raise NotFound(detail="Pricing tier not found")
        except Exception as e:
            raise ValidationError(str(e))
