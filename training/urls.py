from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('register/<int:course_id>/', views.register, name='register'),
    path('payment/initialize/<int:registration_id>/', views.initialize_payment, name='pay'),
    path('success/', views.registration_success, name='registration_success'),
]