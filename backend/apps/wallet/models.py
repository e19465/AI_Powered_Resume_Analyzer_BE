from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()
##############################################################################################

class CreditAccount(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='credit_account')
    credits = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.user.email} - {self.credits}"



class CreditTransaction(models.Model):
    account = models.ForeignKey(CreditAccount, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=20, choices=[('ADD', 'Add'), ('DEDUCT', 'Deduct')])
    timestamp = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.account.user.username} - {self.amount} - {self.type}"



class Plan(models.Model):
    PLAN_CHOICES = [('FREE', 'Free'), ('PRO', 'Pro'), ('ENTERPRISE', 'Enterprise')]
    name = models.CharField(max_length=20, choices=PLAN_CHOICES, unique=True)
    free_credits = models.IntegerField(default=0)
    analyses_per_month = models.IntegerField(default=0)
    price_per_month = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return self.name



class UserPlanProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='user_plan_profile')
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True, related_name='user_plan_profile')
    plan_start = models.DateTimeField(auto_now_add=True)
    plan_end = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.email} - {self.plan.name}"
