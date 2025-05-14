from django.conf import settings
from .models import Plan
##############################################################################################


def create_default_plans(sender, **kwargs):
    print("Creating default plans...")
    plans = [
        {
            "name": settings.FREE_PLAN_NAME,
            "free_credits": settings.FREE_CREDITS_REGISTRATION,
            "analyses_per_month": settings.FREE_TIER_MONTHLY_ANALYSES,
            "price_per_month": settings.FREE_TIER_MONTHLY_PRICE,
            "max_files": settings.MAX_FILES_FREE,
        },
        {
            "name": settings.PRO_PLAN_NAME,
            "free_credits": 0,
            "analyses_per_month": settings.PRO_TIER_MONTHLY_ANALYSES,
            "price_per_month": settings.PRO_TIER_MONTHLY_PRICE,
            "max_files": settings.MAX_FILES_PRO,
        },
        {
            "name": settings.ENTERPRISE_PLAN_NAME,
            "free_credits": 0,
            "analyses_per_month": settings.ENTERPRISE_TIER_MONTHLY_ANALYSES,
            "price_per_month": settings.ENTERPRISE_TIER_MONTHLY_PRICE,
            "max_files": settings.MAX_FILES_ENTERPRISE,
        },
    ]

    for plan_data in plans:
        Plan.objects.update_or_create(name=plan_data['name'], defaults=plan_data)

    print("Default plans created successfully.")
