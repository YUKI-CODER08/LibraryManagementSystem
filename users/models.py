from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    phone_number = models.CharField(
        max_length=20,
        blank=True
    )
    
    profile_picture = models.ImageField(
    upload_to='profile_pictures/',
    blank=True,
    null=True
)

    bio = models.TextField(
        blank=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.username
    
    