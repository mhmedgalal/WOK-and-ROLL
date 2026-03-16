from django.urls import reverse
from .models import Profile
from django.shortcuts import redirect, render
from .forms import SignupForm,ProfileForm,UserForm 
from django.contrib.auth import authenticate, login, logout

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from menu.models import Menu
# Create your views here.
def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            # Save user and ensure email is persisted
            user = form.save()
            if 'email' in form.cleaned_data:
                user.email = form.cleaned_data.get('email') or user.email
                user.save()

            # Ensure a Profile exists for the new user (idempotent)
            Profile.objects.get_or_create(user=user)

            # Authenticate and log the user in
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('accounts:profile')
            # fallback: redirect to login if authentication failed
            return redirect('login')
    else:
        form = SignupForm()

    return render(request,'registration/signup.html',{'form': form})
    


def profile(request):
    # Use get_or_create to ensure a Profile always exists for the user
    pro, created = Profile.objects.get_or_create(user=request.user)
    favorite_count = pro.favorites.count()
    favorites_count = favorite_count
    profile_image = pro.get_profile_image()
    favorites = pro.favorites.all()
    return render(request,'acc/profile.html',{'p': pro, 'profile_image': profile_image , 'favorites': favorites, 'favorite_count': favorite_count, 'favorites_count': favorites_count})


def edit_profile(request):
    profile = Profile.objects.get(user=request.user)
    if request.method == 'POST':
        p = ProfileForm(request.POST, request.FILES, instance=profile)
        u = UserForm(request.POST, instance=request.user)

        if p.is_valid() and u.is_valid():
            u.save()
            my_profile = p.save(commit=False)
            my_profile.user = request.user
            my_profile.save()
            return redirect('accounts:profile')
        else:
            # Debug: print form errors
            if not u.is_valid():
                return("UserForm errors:", u.errors)
            if not p.is_valid():
                return("ProfileForm errors:", p.errors)
    else:
        p = ProfileForm(instance=profile)
        u = UserForm(instance=request.user)

    return render(request, 'acc/edit_profile.html', {"p": p, "u": u})


@login_required
def toggle_favorite(request, menu_id):
    """Toggle favorite for a menu item (sandwich). Expects POST. Returns JSON."""
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        menu_item = Menu.objects.get(pk=menu_id)
    except Menu.DoesNotExist:
        return JsonResponse({'error': 'Menu item not found'}, status=404)

    profile, created = Profile.objects.get_or_create(user=request.user)
    favorited = profile.toggle_favorite(menu_item)
    # Return updated favorites count so clients can update UI without full reload
    return JsonResponse({'favorited': favorited, 'menu_id': menu_id, 'favorites_count': profile.favorites.count()})


def logout_view(request):
    """Log out the user and redirect to home."""
    logout(request)
    return redirect('home')
    