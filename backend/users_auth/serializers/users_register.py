from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken
from common.enums.user_enums import Roles
from common.validations import validate_email,validate_password

User = get_user_model()

class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'email',"fullname", 'password', 'phone_number']
        read_only_fields = ['id']

    def validate_email(self, value):
        return validate_email(value)

   
    def validate_password(self, value):
        return validate_password(value)
    

    def create(self, validated_data):
        validated_data['role'] = Roles.CUSTOMER 
        user = User.objects.create_user(**validated_data)
        # WIP: send welcome email here
        return user
    
   