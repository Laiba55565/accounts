from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, UserProfileForm
from .models import UserProfile

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('profile_list')  # this should match your URL name
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})
    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_list(request):
    profiles = UserProfile.objects.all()
    return render(request, 'accounts/profile_list.html', {'profiles': profiles})

@login_required
def profile_update(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)
    form = UserProfileForm(request.POST or None, instance=profile)
    if form.is_valid():
        form.save()
        return redirect('profile_list')
    return render(request, 'accounts/profile_form.html', {'form': form})

@login_required
def profile_delete(request, pk):
    profile = get_object_or_404(UserProfile, pk=pk)
    if request.method == 'POST':
        profile.delete()
        return redirect('profile_list')
    return render(request, 'accounts/profile_confirm_delete.html', {'profile': profile})
