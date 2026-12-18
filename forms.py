from django import forms
from .models import Blog, Comment
class BlogForm(forms.ModelForm):
    class Meta:
        model=Blog; fields=["title","content","image"]
        widgets={"title":forms.TextInput(attrs={"class":"form-control","placeholder":"Blog title"}),
                 "content":forms.Textarea(attrs={"class":"form-control","rows":8,"placeholder":"Write your Python article..."}),
                 "image":forms.ClearableFileInput(attrs={"class":"form-control"})}
class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment; fields=["text"]
        widgets={"text":forms.Textarea(attrs={"class":"form-control","rows":3,"placeholder":"Write a comment..."})}
