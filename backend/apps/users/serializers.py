from djoser.serializers import UserCreateSerializer
from django.contrib.auth import get_user_model

User = get_user_model()
##############################################################################################

class CustomUserCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = User
        fields = "__all__"

    def create(self, validated_data):
        print("...using custom user create serializer...")
        user = super().create(validated_data)

        #! we can customize djoser user registration here if needed, like below
        # Assign FREE plan
        # free_plan, _ = Plan.objects.get_or_create(name='FREE')

        # # Create related profile
        # UserPlanProfile.objects.create(user=user, plan=free_plan)

        # # Create credit account with 5 free credits
        # CreditAccount.objects.create(user=user, credits=settings.FREE_CREDITS_REGISTRATION)

        return user