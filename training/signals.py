from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Registration

@receiver(post_save, sender=Registration)
def send_registration_confimation(sender, instance, created, **kwargs):
    if created:
        subject = f"Welcome to NexaTech Academy: {instance.course.title}"
        message = f"Hi {instance.full_name},\n\nThank you for registering for our {instance.course.title} program. Our team will contact you shortly with the schedule."
        from_email = 'training@nexatech.com'
        recipient_list = [instance.email]
        
        send_mail(subject, message, from_email, recipient_list)