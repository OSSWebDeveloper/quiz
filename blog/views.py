from .models import *
from .forms import NameForm

# Create your views here.

from django.shortcuts import render, redirect



def welcome(request):
    return render(request, 'blog/welcome.html')
