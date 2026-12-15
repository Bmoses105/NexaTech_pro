from django.contrib import admin
# NEW CODE (Matches your updated models.py)
from .models import TrainingCourse, Enrollment, Registration

@admin.register(TrainingCourse)
class TrainingCourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'start_date', 'is_active')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'email', 'is_paid', 'date_registered')
    list_filter = ('is_paid', 'course')
    search_fields = ('full_name', 'email')


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'registration_date', 'is_paid')
    list_filter = ('course', 'is_paid')
    search_fields = ('full_name', 'email')
    
    # Custom action to quickly delete or manage signups
    actions = ['mark_as_paid']

    def mark_as_paid(self, request, queryset):
        queryset.update(is_paid=True)
    mark_as_paid.short_description = "Mark selected registrations as paid"