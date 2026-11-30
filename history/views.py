
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

from .models import (
    ReadingHistory,
    DownloadHistory,
    LoginHistory
)


# USER READING HISTORY

@login_required(login_url='login')
def reading_history_view(request):

    reading_histories = ReadingHistory.objects.filter(
        user=request.user
    ).select_related(
        'book'
    ).order_by(
        '-last_read_at'
    )

    context = {
        'reading_histories': reading_histories,
        'total_reading': reading_histories.count(),
    }

    return render(
        request,
        'history/reading_history.html',
        context
    )


# ADMIN DOWNLOAD HISTORY

@staff_member_required(login_url='login')
def download_history_view(request):

    download_histories = DownloadHistory.objects.select_related(
        'user',
        'book'
    ).order_by(
        '-downloaded_at'
    )

    context = {
        'download_histories': download_histories,
        'total_downloads': download_histories.count(),
    }

    return render(
        request,
        'history/download_history.html',
        context
    )


# ADMIN LOGIN HISTORY

@staff_member_required(login_url='login')
def login_history_view(request):

    login_histories = LoginHistory.objects.select_related(
        'user'
    ).order_by(
        '-login_at'
    )

    context = {
        'login_histories': login_histories,
        'total_attempts': login_histories.count(),
        'successful_logins': login_histories.filter(
            is_successful=True
        ).count(),
        'failed_logins': login_histories.filter(
            is_successful=False
        ).count(),
    }

    return render(
        request,
        'history/login_history.html',
        context
    )
    
    
    # ==========================================
# USER DOWNLOAD HISTORY
# ==========================================

@login_required(login_url='login')
def user_download_history_view(request):

    download_histories = DownloadHistory.objects.filter(
        user=request.user
    ).select_related('book').order_by('-downloaded_at')

    context = {
        'download_histories': download_histories,
        'total_download': download_histories.count(),
    }

    return render(
        request,
        'history/user_download_history.html',
        context
    )


# ==========================================
# USER READING HISTORY
# ==========================================

@login_required(login_url='login')
def user_reading_history_view(request):

    reading_histories = ReadingHistory.objects.filter(
        user=request.user
    ).select_related('book').order_by('-last_read_at')

    context = {
        'reading_histories': reading_histories,
        'total_reading': reading_histories.count(),
    }

    return render(
        request,
        'history/user_reading_history.html',
        context
    )