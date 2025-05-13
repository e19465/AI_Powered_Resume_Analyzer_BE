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
        fields = ['user', 'credits']


class CreditTransactionSerializer(serializers.ModelSerializer):
    account = CreditAccountSerializer(read_only=True)
    account_id = serializers.PrimaryKeyRelatedField(
        queryset=CreditAccount.objects.all(),
        write_only=True,
        source='account'
    )

    class Meta:
        model = CreditTransaction
        fields = ['id', 'account', 'account_id', 'amount', 'type', 'timestamp', 'description']
        read_only_fields = ['id', 'timestamp']


class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = ['id', 'name', 'analyses_per_month', 'price_per_month']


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
        fields = ['user', 'plan', 'plan_id', 'plan_start', 'plan_end']
        read_only_fields = ['user', 'plan', 'plan_start', 'plan_end']