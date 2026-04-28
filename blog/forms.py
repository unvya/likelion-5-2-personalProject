from django import forms
from .models import Post, Comment, LetterDesign

class PostModelForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = ['title', 'body', 'design', 'photo', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'style': 'height:10rem'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'design': forms.RadioSelect(), # 라디오 버튼 형태로 변경
        }


class CommentForm(forms.ModelForm):
    class Meta: 
        model = Comment 
        fields = ['comment']
        widgets = {
            'comment': forms.TextInput(attrs={
                'class': 'form-control'
            })
        }