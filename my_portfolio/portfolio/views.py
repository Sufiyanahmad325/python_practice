from django.shortcuts import render

# Create your views here.


def home(request):
    context = {
        'name': 'Your Name',
        'role': 'Full-Stack Developer',
    }
    return render(request, 'portfolio/index.html', context)