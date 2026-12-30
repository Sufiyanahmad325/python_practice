from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import ContactMessage


def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                message=form.cleaned_data['message'],
            )
            messages.success(request, 'Thanks! Aapka message save ho gaya hai.')
            return redirect('home')
    else:
        form = ContactForm()

    context = {
        'name': 'Sufiyan Ahmad',
        'role': 'Full-Stack Developer',
        'bio': 'Building clean, practical web and mobile apps with Django, React, and modern UI.',
        'skills': ['Python', 'Django', 'React', 'JavaScript', 'SQL', 'Git'],
        'projects': [
            {
                'title': 'Hospital Management System',
                'stack': 'React, Node.js, MongoDB',
                'summary': 'Role-based portals with appointment booking and slot limits.',
            },
            {
                'title': 'Image & PDF Compressor',
                'stack': 'React, Node.js, Ghostscript',
                'summary': 'Full-stack compression workflow with fast client-server flow.',
            },
        ],
        'form': form,
    }
    return render(request, 'portfolio/index.html', context)