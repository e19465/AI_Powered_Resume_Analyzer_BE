from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from django.contrib.auth import get_user_model
from wallet.models import (
    Plan, 
    UserPlanProfile, 
    CreditAccount
)

User = get_user_model()
##############################################################################################

@receiver(post_save, sender=User)
def assign_default_plan_and_credits(sender, instance, created, **kwargs):
    if created:
        free_plan, _ = Plan.objects.get_or_create(
            name='FREE',
            defaults={
                'free_credits': int(settings.FREE_CREDITS_REGISTRATION or 0),
                'analyses_per_month': int(settings.FREE_TIER_MONTHLY_ANALYSES or 0),
                'price_per_month': float(settings.FREE_TIER_MONTHLY_PRICE or 0),
            }
        )

        UserPlanProfile.objects.get_or_create(user=instance, plan=free_plan)

        CreditAccount.objects.get_or_create(
            user=instance,
            defaults={'credits': int(settings.FREE_CREDITS_REGISTRATION or 0)}
        )
