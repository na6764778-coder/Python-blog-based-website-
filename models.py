from django.db import models
from django.contrib.auth.models import User
class Blog(models.Model):
    title=models.CharField(max_length=200)
    content=models.TextField()
    image=models.ImageField(upload_to="blogs/",blank=True,null=True)
    author=models.ForeignKey(User,on_delete=models.CASCADE,related_name="blogs")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self): return self.title
class Comment(models.Model):
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,related_name="comments")
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    text=models.TextField(max_length=1000)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.user.username}: {self.text[:30]}"
