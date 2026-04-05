from django.contrib.auth.models import AbstractUser
from django.db import models
from common.enums.user_enums import Roles
from .user_manager import UserManager
from common.models import BaseModel
from common.validators import phone_regex

class User(AbstractUser, BaseModel):
    username = None
    fullname = models.CharField(max_length=250)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.CUSTOMER)
    
    phone_number = models.CharField(
        max_length=15,
        validators=[phone_regex],
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False) 
    

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email
    

