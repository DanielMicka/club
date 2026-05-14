from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Training, Match, PlayerStats
from .forms import TrainingForm, MatchForm
from .models import Training, Match


def dashboard(request):
    if request.user.role == 'coach':
        return redirect('coach_dashboard')
    return redirect('player_dashboard')


def home_view(request):
    return render(request, 'home.html')

@login_required
def player_dashboard(request):
    trainings = Training.objects.all().order_by('date')
    matches = Match.objects.all().order_by('date')

    return render(request, 'player/player_dashboard.html', {
        'user': request.user,
        'trainings': trainings,
        'matches': matches,
    })
@login_required
def player_profile(request):
    return render(request, 'player/player_profile.html', {'user': request.user})

@login_required
def player_stats(request):
    stats, created = PlayerStats.objects.get_or_create(player=request.user)
    return render(request, 'player/player_stats.html', {'stats': stats})

@login_required
def coach_dashboard(request):
    trainings = Training.objects.all().order_by('date')
    matches = Match.objects.all().order_by('date')

    return render(request, 'coach/coach_dashboard.html', {
        'trainings': trainings,
        'matches': matches,
    })

@login_required
def coach_profile(request):
    if request.user.role != 'coach':
        return redirect('dashboard')

    return render(request, 'coach/profile.html', {
        'user': request.user,
        'code': request.user.coach_code,
    })


@login_required
def add_training(request):
    if request.user.role != 'coach':
        return redirect('dashboard')

    form = TrainingForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('coach_dashboard')

    return render(request, 'coach/add_training.html', {'form': form})

@login_required
def add_match(request):
    if request.user.role != 'coach':
        return redirect('dashboard')

    form = MatchForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('coach_dashboard')

    return render(request, 'coach/add_match.html', {'form': form})

