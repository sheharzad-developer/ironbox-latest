from rest_framework import serializers
from .models import Workout, WorkoutItem
class WorkoutItemSerializer(serializers.ModelSerializer):
    class Meta: model = WorkoutItem; fields = "__all__"
class WorkoutSerializer(serializers.ModelSerializer):
    items = WorkoutItemSerializer(many=True, read_only=True)
    class Meta: model = Workout; fields = ["id","title","description","items"]