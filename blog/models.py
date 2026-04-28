from django.db import models
from django.contrib.auth.models import User

class LetterDesign(models.Model):
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='letter_designs/')

    def __str__(self):
        return self.name

class Post(models.Model):
    CATEGORY_CHOICES = [('exp', '경험의 편지'), ('cheer', '행운의 편지')]

    title = models.CharField(verbose_name="제목", max_length=128)
    body = models.TextField(verbose_name="내용", default="")
    created_at = models.DateTimeField(verbose_name="작성일", auto_now_add=True)
    photo = models.ImageField(verbose_name="이미지", blank = True, null = True, upload_to = 'blog_photo')
    category = models.CharField(max_length=6, choices=CATEGORY_CHOICES, default="exp")
    design = models.ForeignKey(LetterDesign, on_delete=models.SET_NULL, null=True, verbose_name="편지지 디자인")
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    def __str__(self):  #admin에서 글 제목을 표시
        return self.title

class Comment(models.Model):
    comment = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)
    article = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    def __str__(self): 
        return self.comment