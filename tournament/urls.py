from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('rules/', views.rules, name='rules'),
    path('participants/', views.participants, name='participants'),
    path('registration/', views.registration, name='registration')
]