from django.conf import settings
from .models import Plan
##############################################################################################


def create_default_plans(sender, **kwargs):
    print("Creating default plans...")
    plans = [
        {
            "name": settings.FREE_PLAN_NAME,
            "free_credits": float(settings.FREE_CREDITS_REGISTRATION or 0),
            "analyses_per_month": int(settings.FREE_TIER_MONTHLY_ANALYSES or 0),
            "price_per_month": float(settings.FREE_TIER_MONTHLY_PRICE or 0),
        },
        {
            "name": settings.PRO_PLAN_NAME,
            "free_credits": 0,
            "analyses_per_month": int(settings.PRO_TIER_MONTHLY_ANALYSES or 0),
            "price_per_month": float(settings.PRO_TIER_MONTHLY_PRICE or 0),
        },
        {
            "name": settings.ENTERPRISE_PLAN_NAME,
            "free_credits": 0,
            "analyses_per_month": int(settings.ENTERPRISE_TIER_MONTHLY_ANALYSES or 0),
            "price_per_month": float(settings.ENTERPRISE_TIER_MONTHLY_PRICE or 0),
        },
    ]

    for plan_data in plans:
        Plan.objects.update_or_create(name=plan_data['name'], defaults=plan_data)

    print("Default plans created successfully.")
