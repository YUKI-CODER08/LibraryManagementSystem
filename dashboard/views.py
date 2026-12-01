from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.db.models import Q
from django.views.decorators.http import require_POST

from library.models import Book, Author, Category
from .models import ActivityLog


User = get_user_model()


# HOME PAGE
def home_view(request):

    search_query = request.GET.get('search', '').strip()
    category_id = request.GET.get('category', '').strip()

    books = Book.objects.filter(
        status='published'
    ).prefetch_related(
        'authors',
        'categories'
    )

    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(authors__name__icontains=search_query) |
            Q(categories__name__icontains=search_query)
        ).distinct()

    selected_category = None

    if category_id:
        books = books.filter(
            categories__id=category_id
        ).distinct()

        selected_category = Category.objects.filter(
            id=category_id
        ).first()

    latest_books = Book.objects.filter(
        status='published'
    ).prefetch_related(
        'authors',
        'categories'
    ).order_by('-created_at')[:6]

    popular_books = Book.objects.filter(
        status='published'
    ).prefetch_related(
        'authors',
        'categories'
    ).order_by(
        '-view_count',
        '-download_count'
    )[:6]

    categories = Category.objects.all()

    context = {
        'search_query': search_query,
        'category_id': category_id,
        'selected_category': selected_category,
        'books': books[:6],
        'latest_books': latest_books,
        'popular_books': popular_books,
        'categories': categories,
        'total_books': books.count(),
    }

    return render(
        request,
        'dashboard/home.html',
        context
    )


# ADMIN DASHBOARD
@staff_member_required(login_url='login')
def admin_dashboard_view(request):

    context = {
        'total_books': Book.objects.count(),

        'total_users': User.objects.count(),

        'total_authors': Author.objects.count(),

        'total_categories': Category.objects.count(),

        # Latest 6 books for Admin Dashboard
        'recent_books': Book.objects.prefetch_related(
            'authors',
            'categories'
        ).order_by('-created_at')[:6],

        'recent_activities': ActivityLog.objects.select_related(
            'user'
        ).order_by('-created_at')[:5],
    }

    return render(
        request,
        'dashboard/admin_dashboard.html',
        context
    )


# MANAGE USERS
@staff_member_required(login_url='login')
def manage_users_view(request):

    search_query = request.GET.get('search', '')

    users = User.objects.all().order_by('-date_joined')

    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query)
        )

    context = {
        'users': users,
        'search_query': search_query,

        'total_users': User.objects.count(),

        'active_users': User.objects.filter(
            is_active=True
        ).count(),

        'inactive_users': User.objects.filter(
            is_active=False
        ).count(),
    }

    return render(
        request,
        'dashboard/manage_users.html',
        context
    )


# ACTIVATE / DEACTIVATE USER
@staff_member_required(login_url='login')
@require_POST
def toggle_user_status_view(request, user_id):

    target_user = get_object_or_404(
        User,
        id=user_id
    )

    if target_user.is_staff:

        messages.error(
            request,
            'Staff accounts cannot be changed here.'
        )

    elif target_user == request.user:

        messages.error(
            request,
            'You cannot deactivate your own account.'
        )

    else:

        target_user.is_active = not target_user.is_active
        target_user.save()

        if target_user.is_active:

            messages.success(
                request,
                'User account activated successfully.'
            )

        else:

            messages.success(
                request,
                'User account deactivated successfully.'
            )

    return redirect('manage_users')


# ACTIVITY LOGS
@staff_member_required(login_url='login')
def activity_logs_view(request):

    activities = ActivityLog.objects.select_related(
        'user'
    ).order_by('-created_at')

    context = {
        'activities': activities,

        'total_activities': activities.count(),

        'login_activities': activities.filter(
            action='login'
        ).count(),

        'create_activities': activities.filter(
            action='create'
        ).count(),

        'update_activities': activities.filter(
            action='update'
        ).count(),

        'delete_activities': activities.filter(
            action='delete'
        ).count(),
    }

    return render(
        request,
        'dashboard/activity_logs.html',
        context
    )