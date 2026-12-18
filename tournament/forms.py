from django import forms
from tournament.models import Participant


class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ['name', 'nickname', 'email', 'age']