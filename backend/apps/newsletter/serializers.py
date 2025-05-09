from rest_framework import serializers
from .models import NewsLetter

class NewsLetterSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsLetter
        fields = "__all__"

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data["email"] = instance.email
        return data


class ValidateEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
