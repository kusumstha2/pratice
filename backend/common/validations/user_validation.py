from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

def validate_email(value):
    if User.objects.filter(email=value).exists():
        raise serializers.ValidationError("This email is already registered.")
    return value

def validate_password(value):
    if not any(char.isdigit() for char in value):
        raise serializers.ValidationError("Password must contain at least one number.")
    return value