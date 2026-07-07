from django.contrib import admin
from .models import Student,Company
from .models import Job
from .models import Application
from .models import Contact


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'full_name',
        'email',
        'phone',
        'branch',
        'cgpa',
    )

    search_fields = (
        'full_name',
        'email',
        'branch',
        
    )

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'email',
        'phone',
        'location'
    )

    search_fields = (
        'company_name',
        'email'
    )

@admin.register(Job)

class JobAdmin(admin.ModelAdmin):

    list_display = (
        'job_title',
        'company_name',
        'salary',
        'location'
    )

    search_fields = (
        'job_title',
        'company_name'
    )
admin.site.register(Application)

admin.site.site_header = "CareerBridge Admin"

admin.site.site_title = "CareerBridge"

admin.site.index_title = "Placement Management System"

admin.site.register(Contact)