from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView
from users_auth.serializers import MyTokenObtainPairSerializer
from users_auth.models import User

class LoginAPIView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
    username_field = User.EMAIL_FIELD
