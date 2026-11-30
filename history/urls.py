from django.urls import path
from . import views

urlpatterns = [
    # USER READING HISTORY
    path(
        'reading-history/',
        views.reading_history_view,
        name='reading_history'
    ),

    # ADMIN DOWNLOAD HISTORY
    path(
        'download-history/',
        views.download_history_view,
        name='download_history'
    ),

    # ADMIN LOGIN HISTORY
    path(
        'login-history/',
        views.login_history_view,
        name='login_history'
    ),
    
    path(
    'my-download-history/',
    views.user_download_history_view,
    name='user_download_history'
),
    path(
    'my-reading-history/',
    views.user_reading_history_view,
    name='user_reading_history'
),
    
    
]