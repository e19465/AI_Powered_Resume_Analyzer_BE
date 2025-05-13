from django.conf import settings
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import Plan
##############################################################################################

@receiver(post_migrate)
def create_default_plans(sender, **kwargs):
    plans = [
        {
            "name": "FREE",
            "free_credits": int(settings.FREE_CREDITS_REGISTRATION or 0),
            "analyses_per_month": int(settings.FREE_TIER_MONTHLY_ANALYSES or 0),
            "price_per_month": float(settings.FREE_TIER_MONTHLY_PRICE or 0),
        },
        {
            "name": "PRO",
            "free_credits": 0,
            "analyses_per_month": int(settings.PRO_TIER_MONTHLY_ANALYSES or 0),
            "price_per_month": float(settings.PRO_TIER_MONTHLY_PRICE or 0),
        },
        {
            "name": "ENTERPRISE",
            "free_credits": 0,
            "analyses_per_month": int(settings.ENTERPRISE_TIER_MONTHLY_ANALYSES or 0),
            "price_per_month": float(settings.ENTERPRISE_TIER_MONTHLY_PRICE or 0),
        },
    ]

    for plan_data in plans:
        Plan.objects.update_or_create(
            name=plan_data["name"],
            defaults=plan_data
        )
