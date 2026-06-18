# userinput/views.py
from django.shortcuts import render, redirect
from .forms import ProfileForm, SkillForm, ProjectForm
from .models import Profile, Skill, Project

def portfolio(request, portfolio_id):
    profile = Profile.objects.get(portfolio_id=portfolio_id)
    return render(request, 'portfolio.html', {'profile': profile})

def dashboard(request):
    portfolios = Profile.objects.all().order_by('-created_at')
    return render(request, 'dashboard.html', {'portfolios': portfolios})


def profile_input(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('skill_input')
    else:
        form = ProfileForm()
    return render(request, 'form.html', {'form': form, 'step': 'Profile'})

def skill_input(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('project_input')
    else:
        form = SkillForm()
    return render(request, 'form.html', {'form': form, 'step': 'Skills'})

def project_input(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('select_theme')
    else:
        form = ProjectForm()
    return render(request, 'form.html', {'form': form, 'step': 'Projects'})

def select_theme(request):
    if request.method == 'POST':
        theme = request.POST.get('theme')
        return redirect('generate_portfolio', theme=theme)
    return render(request, 'select_theme.html')

def generate_portfolio(request, theme):
    profile = Profile.objects.last()
    skills = Skill.objects.values_list('name', flat=True)
    projects = Project.objects.all()

    template = 'portfolio_theme1.html' if theme == 'theme1' else 'portfolio_theme2.html'
    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects
    }
    return render(request, template, context)
