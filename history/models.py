from django.conf import settings
from django.db import models


class DownloadHistory(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='download_history'
    )

    book = models.ForeignKey(
        'library.Book',
        on_delete=models.PROTECT,
        related_name='download_histories'
    )

    downloaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-downloaded_at']

    def __str__(self):
        return f'{self.user.username} - {self.book.title}'


class ReadingHistory(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reading_history'
    )

    book = models.ForeignKey(
        'library.Book',
        on_delete=models.PROTECT,
        related_name='reading_histories'
    )

    last_page = models.PositiveIntegerField(default=1)

    started_at = models.DateTimeField(auto_now_add=True)
    last_read_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-last_read_at']
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'book'],
                name='unique_user_reading_history'
            )
        ]

    def __str__(self):
        return f'{self.user.username} - {self.book.title}'


class LoginHistory(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='login_history'
    )

    username = models.CharField(max_length=150)

    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True
    )

    is_successful = models.BooleanField(default=False)

    login_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-login_at']

    def __str__(self):
        return f'{self.username} - {self.login_at}'