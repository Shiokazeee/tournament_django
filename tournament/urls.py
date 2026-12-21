from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('rules/', views.rules, name='rules'),
    path('participants/', views.participants, name='participants'),
    path('registration/', views.registration, name='registration'),
    path('participants/<int:pk>/', views.participant_detail, name='participant_detail'),
    path('participants/<int:pk>/edit/', views.participant_edit, name='participant_edit')
]