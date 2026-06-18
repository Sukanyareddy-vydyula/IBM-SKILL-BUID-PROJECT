# Register your models here.
# userinput/admin.py
from django.contrib import admin
from .models import Profile, Skill, Project

admin.site.register(Profile)
admin.site.register(Skill)
admin.site.register(Project)
