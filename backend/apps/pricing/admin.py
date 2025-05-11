from django.contrib import admin
from .models import PricingTier, Feature
##############################################################################################

@admin.register(PricingTier)
class PricingTierAdmin(admin.ModelAdmin):
    readonly_fields = ['id']
    fields = [field.name for field in PricingTier._meta.fields]

@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    readonly_fields = ['id']
    fields = [field.name for field in Feature._meta.fields]

