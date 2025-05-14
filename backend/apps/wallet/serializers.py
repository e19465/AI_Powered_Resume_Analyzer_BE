from rest_framework import serializers
from .models import (
    CreditAccount, 
    CreditTransaction,
    Plan,
    UserPlanProfile
)
##############################################################################################



class CreditAccountSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)  # Shows username or email

    class Meta:
        model = CreditAccount
        fields = "__all__"
        read_only_fields = ['user']


class CreditTransactionSerializer(serializers.ModelSerializer):
    account = CreditAccountSerializer(read_only=True)
    account_id = serializers.PrimaryKeyRelatedField(
        queryset=CreditAccount.objects.all(),
        write_only=True,
        source='account'
    )

    class Meta:
        model = CreditTransaction
        fields = "__all__"
        read_only_fields = ['id', 'timestamp']


class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = "__all__"


class UserPlanProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    plan = PlanSerializer(read_only=True)
    plan_id = serializers.PrimaryKeyRelatedField(
        queryset=Plan.objects.all(),
        write_only=True,
        source='plan'
    )

    class Meta:
        model = UserPlanProfile
        fields = "__all__"
        read_only_fields = ['user', 'plan', 'plan_start', 'plan_end']