from rest_framework import serializers
from .models import PricingTier, Feature
##############################################################################################

class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = ['id', 'text']

class PricingTierSerializer(serializers.ModelSerializer):
    features = FeatureSerializer(many=True)

    class Meta:
        model = PricingTier
        fields = ['id', 'name', 'price', 'period', 'description', 'notes', 'popular', 'features']

    def create(self, validated_data):
        features_data = validated_data.pop('features')
        tier = PricingTier.objects.create(**validated_data)
        for feature in features_data:
            Feature.objects.create(pricing_tier=tier, **feature)
        return tier

    def update(self, instance, validated_data):
        features_data = validated_data.pop('features', [])
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        instance.features.all().delete()
        for feature in features_data:
            Feature.objects.create(pricing_tier=instance, **feature)
        return instance
