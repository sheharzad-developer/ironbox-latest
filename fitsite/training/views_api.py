from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import Workout
from .serializers import WorkoutSerializer
class WorkoutViewSet(ReadOnlyModelViewSet):
    queryset = Workout.objects.all()
    serializer_class = WorkoutSerializer