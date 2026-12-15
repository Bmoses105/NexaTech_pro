from django.db import models

class TrainingCourse(models.Model):
    """Represents a course offered by NexaTech"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, help_text="Used for the URL (e.g. web-dev-2026)")
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateField()
    duration = models.CharField(max_length=100, help_text="e.g. 12 Weeks")
    is_active = models.BooleanField(default=True, help_text="Uncheck this to hide the course")

    def __str__(self):
        return self.title

class Registration(models.Model):
    course = models.ForeignKey(TrainingCourse, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    registration_date = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.full_name} - {self.course.title}"






class Enrollment(models.Model):
    """Represents a student registration and payment status"""
    course = models.ForeignKey(TrainingCourse, on_delete=models.CASCADE, related_name='students')
    
    # Student Info
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    
    # Registration Metadata
    date_registered = models.DateTimeField(auto_now_add=True)
    
    # Payment Tracking (Crucial for Paystack integration)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    payment_reference = models.CharField(max_length=100, blank=True, null=True, unique=True)
    is_paid = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False, help_text="Admin manual verification")

    class Meta:
        ordering = ['-date_registered']

    def __str__(self):
        return f"{self.full_name} - {self.course.title}"