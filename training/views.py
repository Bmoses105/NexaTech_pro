from django.shortcuts import render, redirect
from .models import Registration
from django.conf import settings
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, redirect, get_object_or_404
from .models import TrainingCourse, Enrollment
import requests

def register_view(request, course_id):
    # This grabs the specific course the user clicked on
    course = get_object_or_404(TrainingCourse, id=course_id)
    
    if request.method == "POST":
        # Handle form saving here
        pass

    return render(request, 'training/register.html', {'course': course})

def course_list(request):
    courses = TrainingCourse.objects.all()
    return render(request, 'training/course_list.html', {'courses': courses})

def register(request, course_id):
    course = get_object_or_404(TrainingCourse, id=course_id)
    if request.method == "POST":
        full_name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        
        Registration=Enrollment.objects.create(
            course=course,
            full_name=full_name,
            email=email,
            phone_number=phone
        )
        return render(request, 'training/checkout.html', {
            'Registration': Registration,
            'course': course,
            'paystack_public_key': "pk_test_yopk_test_78cc5c8c3c2482e6268fd133c8aa3839600643cf" # Get this from Paystack dashboard
        })
    
    return render(request, 'training/register.html', {'course': course})


def initialize_payment(request, registration_id):
    registration = Registration.objects.get(id=registration_id)
    url = "https://api.paystack.co/transaction/initialize"
    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "email": registration.email,
        "amount": int(registration.course.price * 100), # Amount in kobo/cents
        "callback_url": "https://nexatech.com/training/verify-payment/"
    }
    
    response = requests.post(url, headers=headers, json=data)
    res_data = response.json()
    
    if res_data['status']:
        return redirect(res_data['data']['authorization_url'])
    return render(request, 'training/error.html')


def registration_success(request):
    # This renders your success.html template
    return render(request, 'training/success.html')