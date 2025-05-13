from django.apps import AppConfig
from django.db.models.signals import post_migrate
##############################################################################################

class WalletConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'wallet'

    def ready(self):
        from .plans import create_default_plans
        post_migrate.connect(create_default_plans, sender=self)
