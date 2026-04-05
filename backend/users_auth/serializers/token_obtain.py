from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from common.enums.user_enums import Roles

User = get_user_model()


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        
        token = super().get_token(user)

        token['email'] = user.email
        token['role'] =user.role
        token['fullname']=user.fullname
        return token

    def validate(self, attrs):
    
        data = super().validate(attrs)

        data['user'] ={
            'id': self.user.id,
            'fullname':self.user.fullname,
            'email': self.user.email,
            'role': self.user.role,
            'is_active': self.user.is_active,
        }
        return data
