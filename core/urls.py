from django.urls import path
from . import views
from .views import contact_view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', contact_view, name='contact'),
    path('portfolio/', views.portfolio, name='portfolio'),
    
    # Specific Service Pages
    path('web-software/', views.web_software, name='web_software'),
    path('database/', views.database_mgmt, name='database'),
    path('digital-marketing/', views.marketing, name='marketing'),
    path('graphics/', views.graphics, name='graphics'),
    path('projects/', views.projects_view, name='projects'),
    path('projects/<str:slug>/', views.project_detail, name='project_detail'),
  
    
    # Legal Pages
    path('privacy-policy/', views.privacy, name='privacy'),
    path('terms/', views.terms, name='terms'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)