
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from django.views.decorators.cache import cache_page
from django.core.cache import cache
from django.http import HttpResponseForbidden
from .forms import RegistrationForm, ProfileForm, ChangePasswordForm, PasswordResetForm, PasswordResetConfirmForm
from .models import Profile
from django.contrib.auth.decorators import login_required
import uuid

def _check_rate_limit(identifier, limit=5, window=300):
    """Rate limiting: max `limit` requests per `window` seconds."""
    key = f'rate_limit:{identifier}'
    attempts = cache.get(key, 0)
    if attempts >= limit:
        return False
    cache.set(key, attempts + 1, window)
    return True

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data.get('email')
            user.save()
            Profile.objects.create(user=user, full_name=form.cleaned_data.get('full_name'))
            user = authenticate(request, username=user.username, password=form.cleaned_data.get('password1'))
            if user is not None:
                login(request, user)
                messages.success(request, 'Account created and you are now logged in.')
                return redirect('home')
            else:
                messages.success(request, 'Account created successfully. Please sign in.')
                return redirect('login_register')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = RegistrationForm()

    return render(request, 'pages/loginAndregister.html', {'register_form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Signed in successfully.')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials.')
            return redirect('login_register')

    return render(request, 'pages/loginAndregister.html', {'register_form': RegistrationForm()})

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')

@login_required
def profile(request):
    profile = getattr(request.user, 'profile', None)
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            if profile is None:
                profile = Profile.objects.create(user=request.user)
            profile.full_name = data.get('full_name')
            profile.phone_number = data.get('phone_number')
            profile.address = data.get('address')
            profile.save()
            
            # Update email if changed
            new_email = data.get('email')
            if new_email != request.user.email:
                request.user.email = new_email
                request.user.save()
            
            messages.success(request, 'Profile updated.')
            return redirect('profile')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        initial = {}
        if profile:
            initial = {
                'full_name': profile.full_name,
                'phone_number': profile.phone_number,
                'address': profile.address,
            }
        initial['email'] = request.user.email
        form = ProfileForm(initial=initial)

    total_spent = sum(order.total_amount for order in request.user.orders.all())
    completed_orders = request.user.orders.filter(status='delivered').count()
    return render(request, 'pages/profile.html', {
        'profile_form': form,
        'total_spent': total_spent,
        'completed_orders': completed_orders
    })

@login_required
def change_password(request):
    if request.method == 'POST':
        form = ChangePasswordForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Password changed successfully.')
            return redirect('profile')
    else:
        form = ChangePasswordForm(request.user)
    return render(request, 'pages/changePassword.html', {'form': form})

def password_reset(request):
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            try:
                user = User.objects.get(email=email)
                token = default_token_generator.make_token(user)
                uid = urlsafe_base64_encode(force_bytes(user.pk))
                reset_url = request.build_absolute_uri(reverse('password_reset_confirm', kwargs={'uidb64': uid, 'token': token}))
                
                send_mail(
                    'Password Reset Request',
                    f'Click the link below to reset your password:\n\n{reset_url}\n\nThis link expires in 1 hour.',
                    'noreply@isyswear.local',
                    [email],
                    fail_silently=False,
                )
                messages.success(request, 'Password reset link sent to your email.')
                return redirect('login_register')
            except User.DoesNotExist:
                messages.info(request, 'If that email is registered, you will receive a password reset link.')
                return redirect('login_register')
    else:
        form = PasswordResetForm()
    return render(request, 'pages/passwordReset.html', {'form': form})

def password_reset_confirm(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        messages.error(request, 'Invalid reset link.')
        return redirect('login_register')
    
    if not default_token_generator.check_token(user, token):
        messages.error(request, 'Reset link has expired.')
        return redirect('login_register')
    
    if request.method == 'POST':
        form = PasswordResetConfirmForm(user, request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Password reset successfully. You can now sign in.')
            return redirect('login_register')
    else:
        form = PasswordResetConfirmForm(user)
    
    return render(request, 'pages/passwordResetConfirm.html', {'form': form, 'uid': uidb64, 'token': token})

from django.contrib.auth.decorators import login_required

@login_required
def delete_confirm(request):
    if request.method == 'POST':
        confirm_text = request.POST.get('confirm_text', '').strip().upper()
        if confirm_text == 'DELETE MY ACCOUNT':
            user = request.user
            logout(request)
            user.delete()
            messages.success(request, "Your account has been deleted successfully.")
            return redirect('home')
        else:
            messages.error(request, "Confirmation text did not match. Account not deleted.")
            return redirect('profile')
    
    return render(request, 'pages/delete_confirm.html', {'user': request.user})

def delete_account(request):
    return delete_confirm(request)  # alias for compatibility


# Role selection view
def role_select_view(request):
    """Landing page for role selection - redirects to admin or student login."""
    return render(request, 'pages/role_select.html')

# email verification is no longer required; the view remains only for
# compatibility but is effectively disabled.
#
# def verify_email(request, token):
#     # original implementation removed
#     messages.info(request, 'Email confirmation is not required in this setup.')
#     return redirect('login_register')

# def send_verification_email(request, user):
#     # no-op since email confirmation has been disabled
#     pass
