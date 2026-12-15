from django.db import models

class Service(models.Model):
    SERVICE_CATEGORIES = [
        ('WEB', 'Web Development'),
        ('MKT', 'Digital Marketing'),
        ('DB', 'Database & IT Solutions'),
        ('EDU', 'ICT Training'),
    ]
    
    title = models.CharField(max_length=100)
    category = models.CharField(max_length=3, choices=SERVICE_CATEGORIES)
    icon_class = models.CharField(max_length=50, help_text="FontAwesome class e.g., 'fa-database'")
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class ServiceCategory(models.Model):
    name = models.CharField(max_length=100) # e.g., Web Development, Graphic Design
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class PortfolioItem(models.Model):
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    client_name = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='portfolio/')
    description = models.TextField()
    completion_date = models.DateField()
    link = models.URLField(blank=True, help_text="Link to live project if applicable")

    def __str__(self):
        return self.title

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    tech_stack = models.CharField(max_length=200)

    def __str__(self):
        return self.title