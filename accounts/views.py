from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .decorators import role_required

def home(request):
    return render(request, 'accounts/home.html')

@login_required
def dashboard(request):

    role = request.user.profile.role

    if role == 'STUDENT':
        return redirect('student_dashboard')

    elif role == 'ORGANISER':
        return redirect('organiser_dashboard')

    elif role == 'VOLUNTEER':
        return redirect('volunteer_dashboard')

    elif role == 'ADMIN':
        return redirect('admin_dashboard')

    return redirect('login')


@role_required('STUDENT')
def student_dashboard(request):
    return render(
        request,
        'accounts/student_dashboard.html'
    )


@role_required('ORGANISER')
def organiser_dashboard(request):
    return render(
        request,
        'accounts/organiser_dashboard.html'
    )


@role_required('VOLUNTEER')
def volunteer_dashboard(request):
    return render(
        request,
        'accounts/volunteer_dashboard.html'
    )


@role_required('ADMIN')
def admin_dashboard(request):
    return render(
        request,
        'accounts/admin_dashboard.html'
    )
        
from .forms import StudentRegistrationForm

def register(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created successfully!')
            return redirect('login')  # Redirect to the login page after successful registration
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('dashboard')

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'accounts/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')  # Redirect to the login page after logout