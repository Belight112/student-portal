# students/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import StudentRegisterForm, LoginForm, AssignmentUploadForm
from .models import StudentProfile, Assignment, Announcement, CourseMaterial, Result

def register_view(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            # Check if username already exists
            if User.objects.filter(username=username).exists():
                form.add_error('username', 'Username already taken.')
            else:
                user = User.objects.create_user(username=username, password=password)
                student = form.save(commit=False)
                student.user = user
                student.role = 'student'  # Assign default role
                student.save()
                return redirect('success')
    else:
        form = StudentRegisterForm()

    return render(request, 'students/register.html', {'form': form})


def login_view(request):
    error = None
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                error = "Invalid username or password."
    else:
        form = LoginForm()
    return render(request, 'students/login.html', {'form': form, 'error': error})


@login_required(login_url='/login/')
def dashboard(request):
    student = get_object_or_404(StudentProfile, user=request.user)

    if student.role == 'teacher':
        all_assignments = Assignment.objects.all()
        all_results = Result.objects.all()
        return render(request, 'students/teacher_dashboard.html', {
            'teacher': student,
            'assignments': all_assignments,
            'results': all_results,
        })

    else:
        assignments = Assignment.objects.filter(student=student)
        announcements = Announcement.objects.all().order_by('-created_at')
        materials = CourseMaterial.objects.all().order_by('-uploaded_at')
        results = Result.objects.filter(student=student)  # ✅ THIS LINE WAS MISSING

        return render(request, 'students/dashboard.html', {
            'student': student,
            'assignments': assignments,
            'announcements': announcements,
            'materials': materials,
            'results': results,

        })


@login_required(login_url='/login/')
def upload_assignment(request):
    if request.method == 'POST':
        form = AssignmentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.student = get_object_or_404(StudentProfile, user=request.user)
            assignment.save()
            return redirect('dashboard')
    else:
        form = AssignmentUploadForm()
    return render(request, 'students/upload.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


def success_view(request):
    return render(request, 'students/success.html')


@login_required
def results_view(request):
    student = get_object_or_404(StudentProfile, user=request.user)
    results = Result.objects.filter(student=student)
    return render(request, 'students/results.html', {'results': results})
