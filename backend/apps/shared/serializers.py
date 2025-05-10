from rest_framework import serializers
##############################################################################################


class SendContactEmailViewSerializer(serializers.Serializer):
    email = serializers.EmailField()
    reason = serializers.CharField()
    description = serializers.CharField()
