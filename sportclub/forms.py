from django import forms
from .models import Training, Match

class TrainingForm(forms.ModelForm):
    class Meta:
        model = Training
        fields = ['date', 'description']

class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['date', 'opponent', 'location']
