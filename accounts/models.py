from django.db import models

class Student(models.Model):

    full_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    branch = models.CharField(max_length=50)

    cgpa = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        blank=True,
        null=True
    )

    skills = models.TextField(blank=True, null=True)

    address = models.TextField(blank=True, null=True)

    password = models.CharField(max_length=100)

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.full_name

class Company(models.Model):

    company_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15)

    website = models.URLField(blank=True)

    location = models.CharField(max_length=100)

    password = models.CharField(max_length=100)

    def __str__(self):
        return self.company_name
    
class Job(models.Model):

    job_title = models.CharField(max_length=200)

    company_name = models.CharField(max_length=200)

    location = models.CharField(max_length=100)

    salary = models.CharField(max_length=50)

    eligibility = models.CharField(max_length=100)

    last_date = models.DateField()

    description = models.TextField()

    def __str__(self):
        return self.job_title
    
class Application(models.Model):

    student_name = models.CharField(max_length=100)

    student_email = models.EmailField()

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=50,
        default='Applied'
    )

    applied_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.student_name
    
    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)