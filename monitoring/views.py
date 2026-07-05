from django.shortcuts import render, redirect
from django.db.models import Count
from .models import User, Candidate, Vote


# Home
def home(request):
    return render(request, "index.html")


# Register
def register(request):
    if request.method == "POST":
        User.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            password=request.POST["password"],
            role=request.POST["role"]
        )
        return redirect("/login/")

    return render(request, "register.html")


# Login
def login(request):

    if request.method == "POST":

        email = request.POST["email"]
        password = request.POST["password"]

        try:
            user = User.objects.get(email=email, password=password)

            if user.role == "Admin":
                return redirect("/admin-dashboard/")

            elif user.role == "Citizen":
                return redirect("/citizen/")

            elif user.role == "Observer":
                return redirect("/observer/")

        except User.DoesNotExist:
            return render(request, "login.html", {
                "error": "Invalid Email or Password"
            })

    return render(request, "login.html")


# Admin Dashboard
def admin_dashboard(request):
    return render(request, "admin_dashboard.html")


# Citizen Dashboard
def citizen(request):
    return render(request, "citizen.html")


# Observer Dashboard
def observer(request):
    return render(request, "observer.html")


# Candidate Management
def candidate(request):

    if request.method == "POST":
        Candidate.objects.create(
            name=request.POST["name"],
            party=request.POST["party"],
            symbol=request.POST["symbol"]
        )
        return redirect("/candidate/")

    candidates = Candidate.objects.all()

    return render(request, "candidate.html", {
        "candidates": candidates
    })


# Vote
def vote(request):

    candidates = Candidate.objects.all()

    if request.method == "POST":

        candidate = Candidate.objects.get(
            id=request.POST["candidate_id"]
        )

        voter = User.objects.first()

        Vote.objects.create(
            voter=voter,
            candidate=candidate
        )

        return redirect("/result/")

    return render(request, "vote.html", {
        "candidates": candidates
    })


# Result
def result(request):

    results = Candidate.objects.annotate(
        total_votes=Count("vote")
    )

    return render(request, "result.html", {
        "results": results
    })


# Profile
def profile(request):
    user = User.objects.first()
    return render(request, "profile.html", {
        "user": user
    })


# Logout
def logout(request):
    return redirect("/")