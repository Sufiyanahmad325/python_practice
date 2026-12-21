from django.shortcuts import render

def home(request):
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
    }
    return render(request, 'portfolio/index.html', context)



from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm

def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Beginner step: abhi console/log mein print kar rahe hain; baad mein EmailBackend/DB add kar sakte hain
            print("Contact Message:", form.cleaned_data)
            messages.success(request, 'Thanks! Aapka message receive ho gaya hai.')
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