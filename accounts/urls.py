from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.superuser_login, name='superuser_login'),
    path('welcome/', views.welcome, name='welcome'),
]
