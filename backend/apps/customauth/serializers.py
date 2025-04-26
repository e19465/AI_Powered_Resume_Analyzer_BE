from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
##############################################################################################

"""
Serializer for obtaining JWT tokens. We can add custom fields here.
"""
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data['is_admin'] = self.user.is_staff
        data['email'] = self.user.email
        return data

    """
    This method is used to add custom claims to the token.
    """
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['is_admin'] = user.is_staff
        token['email'] = user.email
        return token
