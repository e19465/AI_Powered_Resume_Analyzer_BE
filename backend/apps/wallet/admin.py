from django.contrib import admin
from .models import (
    CreditAccount, 
    CreditTransaction, 
    Plan, 
    UserPlanProfile
)
##############################################################################################

@admin.register(CreditAccount)
class CreditAccountAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'user']
    fields = [field.name for field in CreditAccount._meta.fields]



@admin.register(CreditTransaction)
class CreditTransactionAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'account', 'timestamp']
    fields = [field.name for field in CreditTransaction._meta.fields]



@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'name']
    fields = [field.name for field in Plan._meta.fields]



@admin.register(UserPlanProfile)
class UserPlanProfileAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'user', 'plan', 'plan_start', 'plan_end']
    fields = [field.name for field in UserPlanProfile._meta.fields]
