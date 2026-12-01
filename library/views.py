from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError, Q
from django.http import FileResponse, Http404

from dashboard.models import ActivityLog
from history.models import ReadingHistory, DownloadHistory

from .models import Book, BookAuthor, Author, Category
from .forms import BookForm, AuthorForm, CategoryForm

import os
import mimetypes


# ==========================================
# SAVE ACTIVITY LOG
# ==========================================

def save_activity_log(request, action, description):

    ActivityLog.objects.create(
        user=request.user,
        action=action,
        description=description,
        ip_address=request.META.get('REMOTE_ADDR')
    )


# ==========================================
# BOOK AUTHOR & CATEGORY FUNCTIONS
# ==========================================

def save_book_authors(book, authors):

    BookAuthor.objects.filter(book=book).delete()

    for index, author in enumerate(authors, start=1):

        BookAuthor.objects.create(
            book=book,
            author=author,
            order=index
        )


def save_book_categories(book, categories):

    book.categories.set(categories)


# ==========================================
# ADMIN BOOK DETAIL
# ==========================================

@staff_member_required(login_url='login')
def admin_book_detail_view(request, pk):

    book = get_object_or_404(
        Book.objects.prefetch_related(
            'authors',
            'categories'
        ),
        pk=pk
    )

    context = {
        'book': book,
    }

    return render(
        request,
        'library/admin_book_detail.html',
        context
    )


# ==========================================
# BOOK MANAGEMENT
# ==========================================

# BOOK LIST

@staff_member_required(login_url='login')
def book_list_view(request):

    books = Book.objects.prefetch_related(
        'authors',
        'categories'
    ).all()

    context = {
        'books': books
    }

    return render(
        request,
        'library/book_list.html',
        context
    )


# ADD BOOK

@staff_member_required(login_url='login')
def book_create_view(request):

    if request.method == 'POST':

        form = BookForm(request.POST, request.FILES)

        if form.is_valid():

            book = form.save(commit=False)
            book.created_by = request.user
            book.save()

            save_book_authors(
                book,
                form.cleaned_data['authors']
            )

            save_book_categories(
                book,
                form.cleaned_data['categories']
            )

            save_activity_log(
                request,
                'create',
                f'Added a new book: {book.title}'
            )

            messages.success(
                request,
                'Book added successfully!'
            )

            return redirect('book_list')

    else:

        form = BookForm()

    return render(
        request,
        'library/book_form.html',
        {
            'form': form,
            'title': 'Add New Book'
        }
    )


# EDIT BOOK

@staff_member_required(login_url='login')
def book_edit_view(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':

        form = BookForm(
            request.POST,
            request.FILES,
            instance=book
        )

        if form.is_valid():

            book = form.save()

            save_book_authors(
                book,
                form.cleaned_data['authors']
            )

            save_book_categories(
                book,
                form.cleaned_data['categories']
            )

            save_activity_log(
                request,
                'update',
                f'Updated book: {book.title}'
            )

            messages.success(
                request,
                'Book updated successfully!'
            )

            return redirect('book_list')

    else:

        form = BookForm(instance=book)

    return render(
        request,
        'library/book_form.html',
        {
            'form': form,
            'title': 'Edit Book'
        }
    )


# DELETE BOOK

@staff_member_required(login_url='login')
def book_delete_view(request, pk):

    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':

        book_title = book.title

        try:

            book.delete()

            save_activity_log(
                request,
                'delete',
                f'Deleted book: {book_title}'
            )

            messages.success(
                request,
                'Book deleted successfully!'
            )

        except ProtectedError:

            messages.error(
                request,
                'Cannot delete this book because it is referenced by other records.'
            )

        return redirect('book_list')

    return render(
        request,
        'library/book_confirm_delete.html',
        {
            'book': book
        }
    )


# ==========================================
# AUTHOR MANAGEMENT
# ==========================================

# AUTHOR LIST

@staff_member_required(login_url='login')
def author_list_view(request):

    authors = Author.objects.all()

    return render(
        request,
        'library/author_list.html',
        {
            'authors': authors
        }
    )


# ADD AUTHOR

@staff_member_required(login_url='login')
def author_create_view(request):

    if request.method == 'POST':

        form = AuthorForm(request.POST)

        if form.is_valid():

            author = form.save()

            save_activity_log(
                request,
                'create',
                f'Added a new author: {author}'
            )

            messages.success(
                request,
                'Author added successfully!'
            )

            return redirect('author_list')

    else:

        form = AuthorForm()

    return render(
        request,
        'library/author_form.html',
        {
            'form': form,
            'title': 'Add New Author'
        }
    )


# EDIT AUTHOR

@staff_member_required(login_url='login')
def author_edit_view(request, pk):

    author = get_object_or_404(Author, pk=pk)

    if request.method == 'POST':

        form = AuthorForm(
            request.POST,
            instance=author
        )

        if form.is_valid():

            author = form.save()

            save_activity_log(
                request,
                'update',
                f'Updated author: {author}'
            )

            messages.success(
                request,
                'Author updated successfully!'
            )

            return redirect('author_list')

    else:

        form = AuthorForm(instance=author)

    return render(
        request,
        'library/author_form.html',
        {
            'form': form,
            'title': 'Edit Author'
        }
    )


# DELETE AUTHOR

@staff_member_required(login_url='login')
def author_delete_view(request, pk):

    author = get_object_or_404(Author, pk=pk)

    if request.method == 'POST':

        author_name = str(author)

        try:

            author.delete()

            save_activity_log(
                request,
                'delete',
                f'Deleted author: {author_name}'
            )

            messages.success(
                request,
                'Author deleted successfully!'
            )

        except ProtectedError:

            messages.error(
                request,
                'Cannot delete this author because they are assigned to books.'
            )

        return redirect('author_list')

    return render(
        request,
        'library/author_confirm_delete.html',
        {
            'author': author
        }
    )


# ==========================================
# CATEGORY MANAGEMENT
# ==========================================

# CATEGORY LIST

@staff_member_required(login_url='login')
def category_list_view(request):

    categories = Category.objects.all()

    return render(
        request,
        'library/category_list.html',
        {
            'categories': categories
        }
    )


# ADD CATEGORY

@staff_member_required(login_url='login')
def category_create_view(request):

    if request.method == 'POST':

        form = CategoryForm(request.POST)

        if form.is_valid():

            category = form.save()

            save_activity_log(
                request,
                'create',
                f'Added a new category: {category}'
            )

            messages.success(
                request,
                'Category added successfully!'
            )

            return redirect('category_list')

    else:

        form = CategoryForm()

    return render(
        request,
        'library/category_form.html',
        {
            'form': form,
            'title': 'Add New Category'
        }
    )


# EDIT CATEGORY

@staff_member_required(login_url='login')
def category_edit_view(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':

        form = CategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            category = form.save()

            save_activity_log(
                request,
                'update',
                f'Updated category: {category}'
            )

            messages.success(
                request,
                'Category updated successfully!'
            )

            return redirect('category_list')

    else:

        form = CategoryForm(instance=category)

    return render(
        request,
        'library/category_form.html',
        {
            'form': form,
            'title': 'Edit Category'
        }
    )


# DELETE CATEGORY

@staff_member_required(login_url='login')
def category_delete_view(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':

        category_name = str(category)

        try:

            category.delete()

            save_activity_log(
                request,
                'delete',
                f'Deleted category: {category_name}'
            )

            messages.success(
                request,
                'Category deleted successfully!'
            )

        except ProtectedError:

            messages.error(
                request,
                'Cannot delete this category because it is assigned to books.'
            )

        return redirect('category_list')

    return render(
        request,
        'library/category_confirm_delete.html',
        {
            'category': category
        }
    )


# ==========================================
# USER BROWSE BOOKS
# ==========================================

@login_required(login_url='login')
def user_book_list_view(request):

    search_query = request.GET.get('search', '').strip()
    category_id = request.GET.get('category', '')

    books = Book.objects.filter(
        status='published'
    ).prefetch_related(
        'authors',
        'categories'
    )

    # SEARCH BOOKS

    if search_query:

        books = books.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(authors__name__icontains=search_query) |
            Q(categories__name__icontains=search_query)
        ).distinct()

    # CATEGORY FILTER

    if category_id:

        books = books.filter(
            categories__id=category_id
        ).distinct()

    categories = Category.objects.all()

    context = {
        'books': books,
        'search_query': search_query,
        'total_books': books.count(),
        'categories': categories,
        'selected_category': category_id,
    }

    return render(
        request,
        'library/user_book_list.html',
        context
    )


# ==========================================
# USER BOOK DETAIL
# ==========================================

@login_required(login_url='login')
def user_book_detail_view(request, pk):

    book = get_object_or_404(
        Book.objects.prefetch_related(
            'authors',
            'categories'
        ),
        pk=pk,
        status='published'
    )

    context = {
        'book': book,
    }

    return render(
        request,
        'library/book_detail.html',
        context
    )


# ==========================================
# USER READ BOOK
# ==========================================

@login_required(login_url='login')
def read_book_view(request, pk):

    book = get_object_or_404(
        Book,
        pk=pk,
        status='published'
    )

    if not book.pdf_file:

        raise Http404("PDF file is not available.")

    # SAVE READING HISTORY

    reading_history, created = ReadingHistory.objects.get_or_create(
        user=request.user,
        book=book
    )

    if not created:

        reading_history.save()

    # UPDATE VIEW COUNT

    book.view_count += 1

    book.save(
        update_fields=['view_count']
    )

    # SAVE ACTIVITY LOG

    save_activity_log(
        request,
        'read',
        f'Read book: {book.title}'
    )

    # OPEN PDF

    return FileResponse(
        book.pdf_file.open('rb'),
        content_type='application/pdf',
        as_attachment=False,
        filename=os.path.basename(book.pdf_file.name)
    )


# ==========================================
# USER DOWNLOAD BOOK
# ==========================================

@login_required(login_url='login')
def download_book_view(request, pk):

    book = get_object_or_404(
        Book,
        pk=pk,
        status='published'
    )

    if not book.pdf_file:

        raise Http404("PDF file is not available.")

    # SAVE DOWNLOAD HISTORY

    DownloadHistory.objects.create(
        user=request.user,
        book=book
    )

    # UPDATE DOWNLOAD COUNT

    book.download_count += 1

    book.save(
        update_fields=['download_count']
    )

    # SAVE ACTIVITY LOG

    save_activity_log(
        request,
        'download',
        f'Downloaded book: {book.title}'
    )

    # DOWNLOAD PDF

    return FileResponse(
        book.pdf_file.open('rb'),
        content_type='application/pdf',
        as_attachment=True,
        filename=os.path.basename(book.pdf_file.name)
    )
# ==========================================
# PUBLIC BOOK COVER
# ==========================================

def public_book_cover_view(request, pk):
    
    # Admin can view all book covers
    if request.user.is_authenticated and request.user.is_staff:
        book = get_object_or_404(Book, pk=pk)

    # Everyone else can view published book covers
    else:
        book = get_object_or_404(Book, pk=pk, status='published')

    if not book.cover_image:
        raise Http404("Book cover is not available.")

    try:
        file = book.cover_image.open('rb')
    except (FileNotFoundError, OSError):
        raise Http404("Book cover not found.")

    content_type, _ = mimetypes.guess_type(book.cover_image.name)

    return FileResponse(
        file,
        content_type=content_type or 'application/octet-stream',
        as_attachment=False
    )