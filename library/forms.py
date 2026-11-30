from django import forms
from .models import Book, Author, Category


class BookForm(forms.ModelForm):

    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={
            'class': 'form-select',
            'size': '4'
        })
    )

    categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={
            'class': 'form-select',
            'size': '4'
        })
    )

    class Meta:
        model = Book
        fields = [
            'title',
            'authors',
            'categories',
            'description',
            'language',
            'pages',
            'cover_image',
            'pdf_file',
            'status',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
            'language': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'pages': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'cover_image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.jpg,.jpeg,.png,.webp'
            }),
            'pdf_file': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf'
            }),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
        }


class AuthorForm(forms.ModelForm):

    class Meta:
        model = Author
        fields = ['name', 'bio']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter author name'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter author biography'
            }),
        }


# CATEGORY FORM

class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['name', 'description']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter category name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter category description'
            }),
        }