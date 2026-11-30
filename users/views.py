from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.urls import reverse

from .forms import RegisterForm
from history.models import LoginHistory
from dashboard.models import ActivityLog
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy

# ==========================================
# SAVE ACTIVITY LOG
# ==========================================

def save_activity_log(user, action, description, request):
    ActivityLog.objects.create(
        user=user,
        action=action,
        description=description,
        ip_address=request.META.get('REMOTE_ADDR')
    )


# ==========================================
# CUSTOM LOGIN VIEW
# ==========================================

class CustomLoginView(LoginView):

    template_name = 'users/login.html'

    def get_client_ip(self):
        return self.request.META.get('REMOTE_ADDR')

    def save_login_history(self, username, user=None, successful=False):
        LoginHistory.objects.create(
            user=user,
            username=username,
            ip_address=self.get_client_ip(),
            is_successful=successful
        )

    def form_valid(self, form):
        user = form.get_user()

        # Save Login History
        self.save_login_history(
            username=user.username,
            user=user,
            successful=True
        )

        # Save Activity Log
        save_activity_log(
            user=user,
            action='login',
            description=f'{user.username} logged into the system.',
            request=self.request
        )

        return super().form_valid(form)

    def form_invalid(self, form):
        username = self.request.POST.get('username', '').strip()

        # Save Failed Login History
        self.save_login_history(
            username=username,
            successful=False
        )

        # Save Failed Login Activity
        save_activity_log(
            user=None,
            action='login',
            description=f'Failed login attempt for username: {username}',
            request=self.request
        )

        return super().form_invalid(form)

    def get_success_url(self):
        if self.request.user.is_staff:
            return reverse('admin_dashboard')

        return reverse('user_dashboard')


# ==========================================
# USER REGISTRATION
# ==========================================

def register_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your account has been created successfully. Please log in.'
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {
        'form': form
    })


# ==========================================
# USER DASHBOARD
# ==========================================

@login_required(login_url='login')
def user_dashboard_view(request):

    if request.user.is_staff:
        return redirect('admin_dashboard')

    from library.models import Book
    from history.models import ReadingHistory, DownloadHistory

    user = request.user

    context = {
        'total_books': Book.objects.filter(status='published').count(),

        'books_read': ReadingHistory.objects.filter(
            user=user
        ).count(),

        'books_downloaded': DownloadHistory.objects.filter(
            user=user
        ).count(),

        'account_status': 'Active' if user.is_active else 'Inactive',

        'recent_books': Book.objects.filter(
            status='published'
        ).order_by('-created_at')[:5],
    }

    return render(request, 'users/dashboard.html', context)


# ==========================================
# CUSTOM LOGOUT
# ==========================================

@login_required(login_url='login')
def logout_view(request):

    if request.method == 'POST':

        username = request.user.username

        # Save Activity Log before logout
        save_activity_log(
            user=request.user,
            action='logout',
            description=f'{username} logged out of the system.',
            request=request
        )

        logout(request)

        messages.success(
            request,
            'You have logged out successfully.'
        )

        return redirect('home')

    return redirect('home')
# ==========================================
# USER PROFILE
# ==========================================

@login_required(login_url='login')
def user_profile_view(request):

    if request.user.is_staff:
        return redirect('admin_dashboard')

    user = request.user

    if request.method == 'POST':

        user.first_name = request.POST.get('first_name', '').strip()
        user.last_name = request.POST.get('last_name', '').strip()
        user.email = request.POST.get('email', '').strip()
        user.phone_number = request.POST.get('phone_number', '').strip()
        user.bio = request.POST.get('bio', '').strip()

        user.save()

        messages.success(
            request,
            'Your profile has been updated successfully.'
        )

        return redirect('user_profile')

    context = {
        'profile_user': user,
    }

    return render(
        request,
        'users/profile.html',
        context
    )
class CustomPasswordChangeView(PasswordChangeView):
    
    template_name = 'users/change_password.html'

    success_url = reverse_lazy('user_profile')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        print("CHANGE PASSWORD VIEW IS WORKING")
        print("FORM:", context.get('form'))

        return context

    def form_valid(self, form):
        messages.success(
            self.request,
            'Your password has been changed successfully.'
        )

        return super().form_valid(form)