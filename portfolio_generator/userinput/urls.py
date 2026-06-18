# userinput/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.profile_input, name='profile_input'),
    path('skills/', views.skill_input, name='skill_input'),
    path('projects/', views.project_input, name='project_input'),
    path('select-theme/', views.select_theme, name='select_theme'),
    path('portfolio/<str:theme>/', views.generate_portfolio, name='generate_portfolio'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('portfolio/<uuid:portfolio_id>/', views.portfolio, name='generate_portfolio'),

]
