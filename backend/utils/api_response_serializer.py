from rest_framework import serializers
##############################################################################################

class ApiResponseSerializer(serializers.Serializer):
    success = serializers.BooleanField()
    message = serializers.CharField(required=False, allow_null=True)
    error = serializers.CharField(required=False, allow_null=True)
    data = serializers.JSONField(required=False, allow_null=True)
