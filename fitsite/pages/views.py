from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from .models import Coach

def home(request):
    hero = {
        "headline": "Transform Your Body. Elevate Your Life.",
        "sub": "Coach-guided programs, smart nutrition, and daily accountability—built for busy people.",
        "cta_primary": "Start Free",
        "cta_secondary": "See Programs",
    }
    features = [
        {"title": "Goal-Based Plans", "desc": "Fat loss, lean muscle, strength, or recomposition."},
        {"title": "Coach Support", "desc": "Weekly check-ins, form feedback, and habit nudges."},
        {"title": "Nutrition Made Simple", "desc": "Macros, meal ideas, and grocery templates."},
    ]
    programs = [
        {"name": "Lean 8", "desc": "8-week fat loss blueprint", "badge": "Popular"},
        {"name": "Strong 12", "desc": "12-week strength + hypertrophy", "badge": "New"},
        {"name": "Recomp 16", "desc": "16-week body recomposition", "badge": "Intense"},
    ]
    return render(request, "pages/home.html", {"hero": hero, "features": features, "programs": programs})

def programs(request):
    return render(request, "pages/programs.html")

def pricing(request):
    plans = [
        {"name": "Starter", "price": "Free", "items": ["Sample plan", "Weekly tips", "Email support"]},
        {"name": "Coach+", "price": "$49/mo", "items": ["Custom plan", "Coach chat", "Progress review"]},
        {"name": "Elite", "price": "$99/mo", "items": ["Everything in Coach+", "Weekly calls", "Form checks"]},
    ]
    return render(request, "pages/pricing.html", {"plans": plans})

def testimonials(request):
    reviews = [
        {"name": "Ayesha", "text": "Lost 7kg in 8 weeks—without giving up social life."},
        {"name": "Hamza", "text": "Stronger, leaner, better routines. Coaching was clutch."},
        {"name": "Fatima", "text": "Love the meal ideas and accountability reminders."},
    ]
    return render(request, "pages/testimonials.html", {"reviews": reviews})

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name","")
        email = request.POST.get("email","")
        message = request.POST.get("message","")
        if not (name and email and message):
            messages.error(request, "Please fill out all fields.")
            return redirect("contact")
        # This prints to console during development (EMAIL_BACKEND=console)
        send_mail(
            subject=f"New inquiry from {name}",
            message=f"From: {name} <{email}>\n\n{message}",
            from_email=None,
            recipient_list=["coach@fitsite.local"],
        )
        messages.success(request, "Thanks! We'll get back to you shortly.")
        return redirect("contact")
    return render(request, "pages/contact.html")

def coaches(request):
    coaches_list = Coach.objects.all().order_by('name')
    return render(request, 'pages/coaches.html', {'coaches': coaches_list})