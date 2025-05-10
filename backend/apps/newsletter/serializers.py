import uuid
from rest_framework import serializers
from .models import NewsLetter
from utils.custom_exceptions import BadRequest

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


class NewsLetterSendSubscribeLinkSerializer(serializers.Serializer):
    email = serializers.EmailField()

class NewsLetterSubscribeViewSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    token = serializers.CharField(required=True)

class NewsLetterSendUnsubscribeLinkSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)


