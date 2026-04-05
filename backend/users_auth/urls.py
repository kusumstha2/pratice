from django.urls import path
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)
from users_auth.views import UserRegisterAPIView,StaffRegisterAPIView,LogoutAPIView, UserSoftDeleteAPIView,UserListAPIView
from rest_framework_simplejwt.views import TokenObtainPairView
from users_auth.serializers import MyTokenObtainPairSerializer

urlpatterns = [
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', UserRegisterAPIView.as_view(), name='customer-register'),
    path('login/', TokenObtainPairView.as_view(serializer_class=MyTokenObtainPairSerializer), name='login'),
    path('staff/create/', StaffRegisterAPIView.as_view(), name='staff-create'),
    path('logout/',LogoutAPIView.as_view() , name = "logout"),
    path('users/<int:pk>/deactivate/', UserSoftDeleteAPIView.as_view(), name='user-deactivate'),
    path ('users/',UserListAPIView.as_view(),name="users-list"),

]

