from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    class Role(models.TextChoices):
        STUDENT = 'STUDENT', 'Student'
        PROCTOR = 'PROCTOR', 'Proctor'
        OFFICER = 'OFFICER', 'Student Services Officer'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
# Create your models here.
