from django import forms
from django.core.validators import ValidationError
from .models import Category, Ad, Comment, Rating

class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'E’lon nomi'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tavsif yozing'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Narx'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
        labels = {
            'name': "Nomi:",
            'description': "Haqida:",
            'price': "Narxi:",
            'image': "Rasmi:",
            'category': "Turi:"
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise ValidationError("narx 0 dan katta bo'lishi kerak !!!")
        return price



class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'nom bering !'
            })
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)

# class RatingForm(forms.ModelForm):
#     class Meta:
#         model = Rating
#         fields = ()
