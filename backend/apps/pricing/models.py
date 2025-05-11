from django.db import models
##############################################################################################

class PricingTier(models.Model):
    name = models.CharField(max_length=50, unique=True)
    price = models.CharField(max_length=20)
    period = models.CharField(max_length=20, blank=True)
    description = models.TextField()
    notes = models.TextField(blank=True)
    popular = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.price} - {self.period}"

class Feature(models.Model):
    pricing_tier = models.ForeignKey(PricingTier, related_name='features', on_delete=models.CASCADE)
    text = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.pricing_tier.name} - {self.text}"
