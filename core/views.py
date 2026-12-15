from django.shortcuts import render, get_object_or_404
from .models import PortfolioItem, ServiceCategory
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Contact, Project
from django.core.mail import send_mail
from django.contrib import messages
from django.http import Http404

def home(request):
    # Featured items for the home page
    featured = PortfolioItem.objects.all().order_by('-completion_date')[:3]
    return render(request, 'core/index.html', {'featured': featured})

def portfolio(request):
    projects = PortfolioItem.objects.all().order_by('-completion_date')
    return render(request, 'core/portfolio.html', {'projects': projects})

def web_software(request):
    # Specifically filter for Web/Software category
    items = PortfolioItem.objects.filter(category__slug='web-software')
    return render(request, 'core/services/web_software.html', {'items': items})

def graphics(request):
    # Filter for Graphics (Logos, Flyers, etc.)
    items = PortfolioItem.objects.filter(category__slug='graphics')
    return render(request, 'core/graphics.html', {'items': items})

def privacy(request):
    return render(request, 'core/privacy.html')

def terms(request):
    return render(request, 'core/terms.html')

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # The content of the email you receive
        full_message = f"Message from: {name}\nEmail: {email}\n\n{message}"

        try:
            send_mail(
                subject=f"New Portfolio Inquiry from {name}",
                message=full_message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER], # Sends to yourself
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent successfully! I'll get back to you soon.")
        except Exception as e:
            messages.error(request, "There was an error sending your message. Please try again later.")

        return redirect('contact')

    return render(request, 'core/contact.html')

from .models import PortfolioItem # Ensure this matches our previous model build

def database_mgmt(request):
    # Fetch projects specifically for the Database category
    # We use .filter() to find database-related work for NexaTech
    items = PortfolioItem.objects.filter(category__slug='database-management')
    return render(request, 'core/services/database.html', {'items': items})

def marketing(request):
    # Fetch projects specifically for the Database category
    # We use .filter() to find database-related work for NexaTech
    items = PortfolioItem.objects.filter(category__slug='digital-marketing')
    return render(request, 'core/services/database.html', {'items': items})

def projects_view(request):
    projects = Project.objects.all()
    return render(request, 'core/projects.html', {'projects': projects})

def project_detail(request, slug):
    # Data for your projects
    projects_data = {
        'registration': {
            'title': 'Online Registration & Form Processing',
            'category': 'ICT Service',
            'icon': 'bi-file-earmark-text',
            'color': 'warning',
            'description': 'Comprehensive management of digital enrollment systems including data entry, validation, and submission for various institutions.',
            'details': ['School Admissions', 'Job Applications', 'Exam Forms', 'Data Validation'],
            'image': 'images/registration_preview.jpg',  # Path inside static folder
            'document': 'docs/registration_guide.pdf',   # Path inside static folder
        },
        'web-dev': {
            'title': 'Full Website Development',
            'category': 'Web Development',
            'icon': 'bi-code-slash',
            'color': 'primary',
            'description': 'High-performance web applications built with Django, focusing on scalability, security, and a seamless user experience.',
            'details': ['Responsive Design', 'Database Integration', 'Security Audit'],
            'image': 'images/web_dev_preview.jpg',       # Path inside static folder
            'document': 'docs/web_dev_portfolio.pdf',    # Path inside static folder
        },
        'database': {
            'title': 'Database Management System',
            'category': 'Database',
            'icon': 'bi-database-fill',
            'color': 'info',
            'description': 'Structural design and optimization of SQL databases for businesses to ensure data integrity and fast retrieval.',
            'details': ['MySQL Optimization', 'Schema Design', 'Data Recovery'],
            'image': 'images/database_preview.jpg',      # Path inside static folder
            'document': 'docs/database_schema_sample.pdf', # Path inside static folder
        },
        'design': {
            'title': 'Graphic Design Projects',
            'category': 'Design',
            'icon': 'bi-image',
            'color': 'danger',
            'description': 'Visual branding and creative marketing materials using CorelDRAW and Canva for various industries.',
            'details': ['Logo Vectorization', 'Print Media', 'Social Graphics'],
            'image': 'images/design_preview.jpg',        # Path inside static folder
            'document': 'docs/design_brand_guide.pdf',    # Path inside static folder
        }
    }

    project = projects_data.get(slug)

    # 1. Raise Http404 if the project is not found
    if not project:
        raise Http404("Project not found")

    # 2. Pass the 'project' dictionary to the template
    return render(request, 'core/project_detail.html', {'project': project})