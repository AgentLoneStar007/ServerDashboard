# Imports
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # Attributes
    avatar: models.ImageField = models.ImageField(null=True)

    # String representation of the model
    def __str__(self) -> str:
        return f"{self.username}"