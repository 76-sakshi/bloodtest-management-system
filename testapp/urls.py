from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('appointment/', views.appointment, name='appointment'),
    path('report/', views.report, name='report'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout, name='logout'),
]