from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    path(
        'admin-dashboard/',
        views.admin_dashboard_view,
        name='admin_dashboard'
    ),

    path(
        'admin-dashboard/manage-users/',
        views.manage_users_view,
        name='manage_users'
    ),

    path(
        'admin-dashboard/manage-users/toggle/<int:user_id>/',
        views.toggle_user_status_view,
        name='toggle_user_status'
    ),
    
    # ACTIVITY LOGS
path(
    'admin-dashboard/activity-logs/',
    views.activity_logs_view,
    name='activity_logs'
),
]