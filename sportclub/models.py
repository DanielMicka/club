from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid
import random
import string

class User(AbstractUser):
    ROLE_CHOICES = (
        ('player', 'Hráč'),
        ('coach', 'Trenér'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=20)
    coach_code = models.CharField(max_length=12, blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.role == 'coach' and not self.coach_code:
            self.coach_code = generate_coach_code()
        super().save(*args, **kwargs)

class PlayerStats(models.Model):
    player = models.OneToOneField(User, on_delete=models.CASCADE)
    matches = models.IntegerField(default=0)
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    penalty_minutes = models.IntegerField(default=0)

class Training(models.Model):
    date = models.DateTimeField()
    description = models.CharField(max_length=255)


class Match(models.Model):
    date = models.DateTimeField()
    opponent = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

def generate_coach_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))