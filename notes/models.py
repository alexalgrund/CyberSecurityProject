from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

# # FIX 4: Store failed login attempts in the database
# class LoginAttempt(models.Model):
#     username = models.CharField(max_length=150, unique=True)
#     failed_attempts = models.IntegerField(default=0)
#     locked_until = models.DateTimeField(null=True, blank=True)