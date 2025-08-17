from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    GOALS = [("lose","Lose Fat"),("gain","Gain Muscle"),("maint","Maintain")]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    height_cm = models.PositiveIntegerField(null=True, blank=True)
    weight_kg = models.FloatField(null=True, blank=True)
    goal = models.CharField(max_length=10, choices=GOALS, default="maint")
    activity_level = models.CharField(max_length=20, default="moderate")
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)
    def __str__(self): return self.user.username