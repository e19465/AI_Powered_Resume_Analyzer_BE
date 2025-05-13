from rest_framework.views import APIView
from rest_framework import status
from .models import PricingTier
from .serializers import PricingTierSerializer
from rest_framework.exceptions import (
    NotFound, 
    PermissionDenied
)
from rest_framework.permissions import (
    AllowAny, 
    IsAdminUser
)
from utils.api_response import ApiResponse
from utils.custom_exceptions import (
    BadRequest,
    SomethingWentWrong
)
from .schemas import (
    get_all_pricing_class,
    get_all_pricing_get,
    add_pricing_class,
    add_pricing_post,
    get_one_pricing_class,
    get_one_pricing_get,
    update_pricing_class,
    update_pricing_put,
    delete_pricing_class,
    delete_pricing_delete
)
##############################################################################################



"""
1. API to add new pricing data tier
"""
@add_pricing_class
class PricingTierCreateAPIView(APIView):
    permission_classes = [IsAdminUser]

    @add_pricing_post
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
            raise SomethingWentWrong(f"Something went wrong while creating pricing tier")



"""
2. API to get all pricing data tiers
"""
@get_all_pricing_class
class PricingTierListAPIView(APIView):
    permission_classes = [AllowAny]

    @get_all_pricing_get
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
            print(f"[Pricing Tier List Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while fetching all pricing tiers")



"""
3. API to get one pricing data tier
"""
@get_one_pricing_class
class PricingTierDetailAPIView(APIView):
    permission_classes = [AllowAny]

    @get_one_pricing_get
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
            print(f"[Pricing Tier Detail Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while fetching pricing tier")


"""
4. API to update pricing data tier
"""
@update_pricing_class
class PricingTierUpdateAPIView(APIView):
    permission_classes = [IsAdminUser]

    @update_pricing_put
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
            print(f"[Pricing Tier Update Error] : {e}")
            raise SomethingWentWrong(f"Something went wrong while updating pricing tier")



"""
4. API to delete pricing data tier
"""
@delete_pricing_class
class PricingTierDeleteAPIView(APIView):
    permission_classes = [IsAdminUser]
    
    @delete_pricing_delete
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
            print(f"[Pricing Tier Delete Error] : {e}")
            raise SomethingWentWrong("Something went wrong while deleting pricing tier")
