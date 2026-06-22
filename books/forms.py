from django import forms
from .models import Book, Review,Category  

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'description', 'borrowprice', 'quantity', 'image', 'catagory']
        

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name'] 