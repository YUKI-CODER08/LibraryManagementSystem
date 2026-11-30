from django.contrib import admin
from .models import (
    DownloadHistory,
    ReadingHistory,
    LoginHistory
)


@admin.register(DownloadHistory)
class DownloadHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'downloaded_at')
    search_fields = ('user__username', 'book__title')


@admin.register(ReadingHistory)
class ReadingHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'last_page', 'started_at', 'last_read_at')
    search_fields = ('user__username', 'book__title')


@admin.register(LoginHistory)
class LoginHistoryAdmin(admin.ModelAdmin):
    list_display = ('username', 'ip_address', 'is_successful', 'login_at')
    search_fields = ('username', 'ip_address')