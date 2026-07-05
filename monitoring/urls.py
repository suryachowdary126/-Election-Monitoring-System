from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    # Dashboards
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('citizen/', views.citizen, name='citizen'),
    path('observer/', views.observer, name='observer'),

    # Candidate
    path('candidate/', views.candidate, name='candidate'),

    # Vote
    path('vote/', views.vote, name='vote'),

    # Result
    path('result/', views.result, name='result'),

    # Profile
    path('profile/', views.profile, name='profile'),
]