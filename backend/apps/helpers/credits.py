from wallet.models import (
    CreditAccount, 
    CreditTransaction, 
    UserPlanProfile, 
    Plan
)
from utils.custom_exceptions import (
    InsufficientCredits, 
    SomethingWentWrong, BadRequest
)
from django.conf import settings
##############################################################################################



"""
1. Function to pre process the amount, get or create the credit account
"""
def pre_process_amount(user, amount):
    """
    Pre processes the amount and returns the credit account and amount.
    :param user: User instance
    :param amount: float
    :return: tuple of credit account and amount
    """
    try:
        # check amount is valid
        if not isinstance(amount, (float, int)):
            raise BadRequest("Amount must be a number.")
        
        # print(f"[Amount is valid] : {amount}")

        # check if the amount is positive
        if amount <= 0:
            raise BadRequest("Amount must be positive.")
        
        # print(f"[Amount is positive] : {amount}")

        # get or create the credit account
        account, _ = CreditAccount.objects.get_or_create(
            user=user,
            defaults={'credits': settings.FREE_CREDITS_REGISTRATION}
        )

        # print(f"[Credit account] : {account}")

        return account, amount
    except Exception as e:
        print(f"[Pre Process Amount Error] : {e}")
        raise SomethingWentWrong("Something went wrong while pre processing the amount")



"""
2. Function to check if the user has enough credits to deduct
"""
def can_deduct_credits(user, amount):
    """
    Checks whether the given amount can be deducted from the user's credit account.
    :param user: User instance
    :param amount: float
    :return: bool
    """
    try:
        # pre process the amount, get or create the credit account
        account, amount = pre_process_amount(user, amount)

        # check if the user has enough credits
        difference =  account.credits - float(amount)
        # print(f"[Difference] : {difference}")

        if difference >= 0:
            return True
        else:
            raise InsufficientCredits("Insufficient credits. Please recharge your account.")
    except InsufficientCredits as e:
        raise e
    except BadRequest as e:
        raise e
    except SomethingWentWrong as e:
        raise e
    except Exception as e:
        print(f"[Can Deduct Credits Error] : {e}")
        raise SomethingWentWrong("Something went wrong while checking if the user has enough credits")



"""
3. Function to deduct credits from the user's account
""" 
def deduct_credits(user, amount, description="Deducted credits for service usage"):
    """
    Deducts credits from the user's account if possible and logs a transaction.
    If the account doesn't exist, create one with 5 credits before deduction.
    
    :param user: User instance
    :param amount: float
    :param description: Optional description for the transaction
    :raises: InsufficientCredits if balance is too low
    """
    try:
        # print(f"[Deduct Credits] : {user}, {amount}, {description}")
        
        # pre process the amount, get or create the credit account
        account, amount = pre_process_amount(user, amount)

        # print(f"[Account received] : {account}")
        # print(f"[Amount received] : {amount}")

        # check if the user has enough credits
        if account.credits < amount:
            raise InsufficientCredits("Insufficient credits.")
        
        # print(f"[Account has enough credits] : {account.credits >= amount}")

        # Deduct and save
        account.credits -= amount
        account.save()

        # print(f"[Account after deduction] : {account.credits}")

        # Log the transaction
        CreditTransaction.objects.create(
            account=account,
            amount=amount,
            type='DEDUCT',
            description=description
        )
    except BadRequest as e:
        raise e
    except InsufficientCredits as e:
        raise e
    except SomethingWentWrong as e:
        raise e
    except Exception as e:
        print(f"[Deduct Credits Error] : {e}")
        raise SomethingWentWrong("Something went wrong while deducting credits")



"""
4. Function to add credits to the user's account
"""
def add_credits(user, amount, description="Added credits"):
    """
    Adds credits to the user's account and logs a transaction.
    :param user: User instance
    :param amount: float
    :param description: Optional description for the transaction
    :raises: ValidationError if user has no credit account
    """
    try:
        # pre process the amount, get or create the credit account
        account, amount = pre_process_amount(user, amount)

        # Add credits and save
        account.credits += amount
        account.save()

        # Log the transaction
        CreditTransaction.objects.create(
            account=account,
            amount=amount,
            type='ADD',
            description=description
        )
    except BadRequest as e:
        raise e
    except SomethingWentWrong as e:
        raise e
    except Exception as e:
        print(f"[Add Credits Error] : {e}")
        raise SomethingWentWrong("Something went wrong while adding credits")



"""
5. Function to check the file count with the user's plan
"""
def check_file_count_with_user_plan(user, files_count):
    """
    Checks the file count with the user's plan.
    :param user: User instance
    :param files_count: int
    :return: bool
    """
    try:
        free_plan, _ = Plan.objects.get_or_create(
            name='FREE',
            defaults={
                'free_credits': settings.FREE_CREDITS_REGISTRATION,
                'analyses_per_month': settings.FREE_TIER_MONTHLY_ANALYSES,
                'price_per_month': settings.FREE_TIER_MONTHLY_PRICE,
                'max_files': settings.MAX_FILES_FREE,
            }
        )

        # get the user's plan
        plan_profile, _ = UserPlanProfile.objects.get_or_create(
            user=user,
            defaults={'plan': free_plan}
        )

        # check if the file count is less than the plan's max files
        if files_count <= plan_profile.plan.max_files:
            return True
        else:
            raise BadRequest("You have reached the maximum number of files for your plan.")
    except BadRequest as e:
        raise e
    except SomethingWentWrong as e:
        raise e
    except Exception as e:
        print(f"[Check File Count With User Plan Error] : {e}")
        raise SomethingWentWrong("Something went wrong while checking the file count with the user's plan")


