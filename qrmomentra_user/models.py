from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
import uuid
# Create your models here.

class CustomAccountManager(BaseUserManager):
    def create_superuser(self, email, name, password, **other_fields):
        other_fields.setdefault('is_staff', True)
        other_fields.setdefault('is_superuser', True)
        other_fields.setdefault('is_active', True)

        return self.create_user(email, name, password, **other_fields)
    
    def create_user(self, email, name, password, **other_fields):
        email = self.normalize_email(email)
        user = self.model(email=email, name=name, **other_fields)
        user.set_password(password)
        user.save()
        return user

class User(AbstractBaseUser, PermissionsMixin):
    class Type(models.TextChoices):
        BUSINESS = 'B', 'BUSINESS'
        CUSTOMER = 'C', 'CUSTOMER'

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=150, blank=False, null=False)
    phone = models.CharField(max_length=20, blank=False, null=False)
    type = models.CharField(max_length=1, choices=Type.choices, default=Type.CUSTOMER)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)

    objects = CustomAccountManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    class Meta: 
        db_table = 'auth_user'

    def __str__(self):
        return self.name
