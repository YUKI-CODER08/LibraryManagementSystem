from django.conf import settings
from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=150)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Book(models.Model):

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]

    title = models.CharField(max_length=255)
    
    description = models.TextField(blank=True)

    language = models.CharField(max_length=50, default='English')

    pages = models.PositiveIntegerField(null=True, blank=True)

    pdf_file = models.FileField(
        upload_to='private/books/',
        blank=True,
        null=True
    )
    
    cover_image = models.ImageField(
        upload_to='book_covers/',
        blank=True,
        null=True
    )

    authors = models.ManyToManyField(
        Author,
        through='BookAuthor',
        related_name='books'
    )

    categories = models.ManyToManyField(
        Category,
        through='BookCategory',
        related_name='books'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_books'
    )

    view_count = models.PositiveIntegerField(default=0)
    download_count = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class BookAuthor(models.Model):

    ROLE_CHOICES = [
        ('author', 'Author'),
        ('co_author', 'Co-Author'),
        ('editor', 'Editor'),
        ('translator', 'Translator'),
    ]

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='author'
    )

    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['order']
        constraints = [
            models.UniqueConstraint(
                fields=['book', 'author'],
                name='unique_book_author'
            )
        ]

    def __str__(self):
        return f'{self.author.name} - {self.book.title}'


class BookCategory(models.Model):

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['book', 'category'],
                name='unique_book_category'
            )
        ]

    def __str__(self):
        return f'{self.book.title} - {self.category.name}'