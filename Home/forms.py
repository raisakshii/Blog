from django import forms
from .models import Blog, Category


class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'image', 'content', 'category', 'section', 'Main_post', 'status']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 6}),
        }
