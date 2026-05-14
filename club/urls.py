"""
URL configuration for club project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import register_view, login_view, logout_view
from sportclub.views import add_match, add_training, coach_dashboard, coach_profile, dashboard, player_dashboard, player_stats, player_profile  # podle tvé appky
from django.shortcuts import redirect
from sportclub.views import home_view



urlpatterns = [
    path('', home_view, name='home'),
    path('admin/', admin.site.urls),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('player/', player_dashboard, name='player_dashboard'),
    path('player/profile/', player_profile, name='player_profile'),
    path('player/stats/', player_stats, name='player_stats'),
    path('logout/', logout_view, name='logout'),
    path('coach/dashboard/', coach_dashboard, name='coach_dashboard'),
    path('coach/add-training/', add_training, name='add_training'),
    path('coach/add-match/', add_match, name='add_match'),
    path('coach/code/', lambda request: redirect('coach_code'), name='coach_code'),
    path('coach/profile/', coach_profile, name='coach_profile'),
    
]


