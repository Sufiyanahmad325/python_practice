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