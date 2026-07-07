from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Student
from .models import Company
from .models import Job,Application
from .models import Contact
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail

def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:

            student = Student.objects.get(
                email=email,
                password=password
            )

            request.session['student_id'] = student.id
            request.session['student_name'] = student.full_name
            request.session['student_email'] = student.email

            messages.success(
                request,
                "Login Successful"
            )

            return redirect('dashboard')

        except Student.DoesNotExist:

            messages.error(
                request,
                "Invalid Email or Password"
            )

    return render(
        request,
        'accounts/login.html'
    )

def student_register(request):

    if request.method == "POST":

        email = request.POST.get("email")


        if Student.objects.filter(email=email).exists():
            messages.error(
                request,
                "Email already registered."
            )
            return redirect("student_register")

        Student.objects.create(
            full_name=request.POST.get("full_name"),
            branch=request.POST.get("branch"),
            email=email,
            phone=request.POST.get("phone"),
            password=request.POST.get("password")
        )

        messages.success(
            request,
            "Registration Successful! Please Login."
        )

        return redirect("login")

    return render(request, "accounts/student_register.html")

def home(request):
    return render(request, 'home.html')

def forgot_password(request):

    if request.method == "POST":

        email = request.POST.get("email")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        if new_password != confirm_password:

            messages.error(
                request,
                "Passwords do not match."
            )

            return redirect("forgot_password")

        student = Student.objects.filter(
            email__iexact=email
        ).first()

        if not student:

            messages.error(
                request,
                "Email not found."
            )

            return redirect("forgot_password")

        student.password = new_password
        student.save()

        messages.success(
            request,
            "Password changed successfully. Please login."
        )

        return redirect("login")

    return render(
        request,
        "accounts/forgot_password.html"
    )


def logout_view(request):

    if 'student_id' in request.session:
        del request.session['student_id']

    return redirect('login')

def about(request):
    return render(request,'about.html')

def company_register(request):

    if request.method == "POST":

        company_name = request.POST.get("company_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        location = request.POST.get("location")
        website = request.POST.get("website")
        password = request.POST.get("password")

        if Company.objects.filter(email=email).exists():

            messages.error(
                request,
                "Company email already exists."
            )

            return redirect("company_register")

        Company.objects.create(

            company_name=company_name,
            email=email,
            phone=phone,
            location=location,
            website=website,
            password=password

        )

        messages.success(
            request,
            "Company registered successfully."
        )

        return redirect("company_login")

    return render(
        request,
        "accounts/company_register.html"
    )

def dashboard(request):

    if not request.session.get("student_id"):
        return redirect("login")

    return render(
        request,
        "accounts/dashboard.html"
    )
def profile(request):

    student = Student.objects.get(
        id=request.session['student_id']
    )

    return render(
        request,
        'accounts/profile.html',
        {'student': student}
    )
def upload_resume(request):

    student = Student.objects.get(
        id=request.session['student_id']
    )

    if request.method == 'POST':

        student.resume = request.FILES['resume']

        student.save()

        messages.success(
            request,
            "Resume Uploaded Successfully"
        )

    return render(
        request,
        'accounts/upload_resume.html'
    )
def jobs(request):

    jobs = Job.objects.all()

    return render(
        request,
        'accounts/jobs.html',
        {'jobs': jobs}
    )
def applied_job(request, id):

    if 'student_id' not in request.session:
        return redirect('login')

    student = Student.objects.get(
        id=request.session['student_id']
    )

    job = get_object_or_404(Job, id=id)

    Application.objects.create(
        student_name=student.full_name,
        student_email=student.email,
        job=job
    )

    return redirect('applied_jobs')


def applied_jobs(request):

    if 'student_id' not in request.session:
        return redirect('login')

    student = Student.objects.get(
        id=request.session['student_id']
    )

    applications = Application.objects.filter(
        student_email=student.email
    )

    return render(
    request,
    'accounts/applied_jobs.html',
    {'applications': applications}
)

def placement_status(request):

    applications = Application.objects.filter(
        student_email=request.session.get('student_email')
    )

    print(applications)  # Add this line

    return render(
        request,
        'accounts/placement_status.html',
        {'applications': applications}
    )


def reports(request):

    total_students = Student.objects.count()

    total_companies = Company.objects.count()

    total_jobs = Job.objects.count()

    total_applications = Application.objects.count()

    context = {

        'total_students': total_students,

        'total_companies': total_companies,

        'total_jobs': total_jobs,

        'total_applications': total_applications,
    }

    return render(
        request,
        'accounts/reports.html',
        context
    )



def company_login(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            company = Company.objects.get(
                email=email,
                password=password
            )

            request.session["company_id"] = company.id
            request.session["company_name"] = company.company_name

            return redirect("company_dashboard")

        except Company.DoesNotExist:

            messages.error(
                request,
                "Invalid Email or Password"
            )

    return render(
        request,
        "accounts/company_login.html"
    )
def company_logout(request):

    request.session.flush()

    return redirect("home")

def company_dashboard(request):

    if not request.session.get("company_id"):

        return redirect("company_login")

    return render(
        request,
        "accounts/company_dashboard.html"
    )


def post_job(request):

    if request.method == "POST":

        Job.objects.create(

            job_title=request.POST.get("job_title"),

            company_name=request.POST.get("company_name"),

            location=request.POST.get("location"),

            salary=request.POST.get("salary"),

            eligibility=request.POST.get("eligibility"),

            last_date=request.POST.get("last_date"),

            description=request.POST.get("description")
        )

        return redirect("company_dashboard")

    return render( request,"accounts/post_job.html")


def applicants(request):

    applications = Application.objects.all()

    return render(
        request,
        'accounts/applicants.html',
        {'applications': applications}
    )

def manage_jobs(request):

    jobs = Job.objects.all()

    return render(
        request,
        'accounts/manage_jobs.html',
        {'jobs': jobs}
    )

def shortlist_student(request, app_id):

    application = Application.objects.get(id=app_id)

    application.status = "Shortlisted"

    application.save()

    return redirect('applicants')

def reject_student(request, app_id):

    application = Application.objects.get(id=app_id)

    application.status = "Rejected"

    application.save()

    return redirect('applicants')

def select_student(request, app_id):

    application = Application.objects.get(id=app_id)

    application.status = "Selected"

    application.save()

    return redirect('applicants')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        full_message = f"""
Name: {name}
Email: {email}

Message:
{message}
"""

        send_mail(
            subject,
            full_message,
            'sahebanisha7@gmail.com',
            ['sahebanisha7@gmail.com'],
        )

        return render(request, "accounts/contact.html", {
            "success": "Message sent successfully!"
        })

    
    return render(request, "accounts/contact.html")