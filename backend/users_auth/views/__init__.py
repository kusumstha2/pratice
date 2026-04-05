from .user_register import UserRegisterAPIView
from .token_login import LoginAPIView
from .staff_create import  StaffRegisterAPIView
from .user_logout import LogoutAPIView
from .user_list import UserListAPIView
from .user_soft_delete import UserSoftDeleteAPIView

__all__ = [
    "UserRegisterAPIView",
    "LoginAPIView",
    "StaffRegisterAPIView",
    "LogoutAPIView",
    "UserListAPIView",
    "UserSoftDeleteAPIView",
]