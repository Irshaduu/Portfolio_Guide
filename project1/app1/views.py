from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html')

def themes(request):
    return render(request, 'themes.html')

def blue(request):
    return render(request, 'portfolio_blue.html')

def dark(request):
    return render(request, 'portfolio_dark.html')

def pink(request):
    return render(request, 'portfolio_pink.html')

def tale(request):
    return render(request, 'portfolio_tale.html')

def customize(request):
    return render(request, 'customize.html')

def run_blue(request):
    return render(request, 'run_blue.html')

def run_dark(request):
    return render(request, 'run_dark.html')

def run_pink(request):
    return render(request, 'run_pink.html')

def run_tale(request):
    return render(request, 'run_tale.html')


def screenshots(request):
    return render(request, 'screenshots.html')

def skills(request):
    return render(request, 'skills.html')

def run_skills(request):
    return render(request, 'run_skills.html')