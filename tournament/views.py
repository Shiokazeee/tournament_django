from idlelib.debugobj_r import remote_object_tree_item

from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from .forms import ParticipantForm
from .models import Participant


def home(request: HttpRequest) -> HttpResponse:
    prizes = [
        {
            'place': 1,
            'name': 'Игровой компьютер'
        },
        {
            'place': 2,
            'name': 'Планшет'
        },
        {
            'place': 3,
            'name': 'Игровые наушники'
        },
        {
            'place': 4,
            'name': 'Мерч'
        }
    ]

    context = {
        'tournament_name': 'Pixel arena',
        'registration_open': True,
        'prizes': prizes
    }
    return render(request, 'tournament/index.html', context)


def rules(request: HttpRequest) -> HttpResponse:
    return HttpResponse('Правила турнира: уважайте соперников и приходите вовремя')


def participants(request: HttpRequest) -> HttpResponse:
    participants_list = Participant.objects.order_by('nickname')
    return render(request, 'tournament/participants.html',  {'participants': participants_list})


def registration(request: HttpRequest) -> HttpResponse:
    return render(request, 'tournament/registration.html', {'form': ParticipantForm()})