from django.shortcuts import render, get_object_or_404
from .models import Workout, WorkoutLog
from datetime import date

def dashboard(request):
    if request.user.is_authenticated:
        todays_logs = WorkoutLog.objects.filter(user=request.user, date=date.today())
    else:
        todays_logs = WorkoutLog.objects.none()
    stats = {"completed": todays_logs.filter(completed=True).count(),
             "planned": todays_logs.count()}
    return render(request, "training/dashboard.html", {"stats": stats})

def workout_detail(request, pk):
    workout = get_object_or_404(Workout, pk=pk)
    return render(request, "training/workout_detail.html", {"workout": workout})
