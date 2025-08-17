from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Exercise(models.Model):
    name = models.CharField(max_length=120, unique=True)
    body_part = models.CharField(max_length=60)
    video_url = models.URLField(blank=True)
    def __str__(self): return self.name

class Workout(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    def __str__(self): return self.title

class WorkoutItem(models.Model):
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE, related_name="items")
    exercise = models.ForeignKey(Exercise, on_delete=models.PROTECT)
    sets = models.PositiveIntegerField(default=3)
    reps = models.CharField(max_length=20, default="10-12")
    rest_sec = models.PositiveIntegerField(default=60)

class WorkoutLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    workout = models.ForeignKey(Workout, on_delete=models.SET_NULL, null=True)
    notes = models.TextField(blank=True)
    completed = models.BooleanField(default=False)