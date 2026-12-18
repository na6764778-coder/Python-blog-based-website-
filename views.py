from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout,authenticate
from django.contrib import messages
from django.db.models import Q
from .models import Blog
from .forms import BlogForm,CommentForm

def home(request):
    q=request.GET.get("q","").strip()
    blogs=Blog.objects.all().select_related("author")
    if q: blogs=blogs.filter(Q(title__icontains=q)|Q(content__icontains=q)|Q(author__username__icontains=q))
    return render(request,"blogsite/home.html",{"blogs":blogs,"q":q})
def signup_view(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid(): user=form.save(); login(request,user); return redirect("home")
    else: form=UserCreationForm()
    return render(request,"blogsite/form.html",{"form":form,"title":"Create Account","button":"Sign Up"})
def login_view(request):
    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid(): login(request,form.get_user()); return redirect("home")
    else: form=AuthenticationForm()
    return render(request,"blogsite/form.html",{"form":form,"title":"Sign In","button":"Sign In"})
def logout_view(request): logout(request); return redirect("home")
def detail(request,pk):
    blog=get_object_or_404(Blog,pk=pk)
    form=CommentForm()
    if request.method=="POST":
        if not request.user.is_authenticated: return redirect("login")
        form=CommentForm(request.POST)
        if form.is_valid(): c=form.save(commit=False); c.blog=blog; c.user=request.user; c.save(); return redirect("detail",pk=pk)
    return render(request,"blogsite/detail.html",{"blog":blog,"form":form})
@login_required
def dashboard(request): return render(request,"blogsite/dashboard.html",{"blogs":request.user.blogs.all()})
@login_required
def create_blog(request):
    form=BlogForm(request.POST or None,request.FILES or None)
    if form.is_valid(): b=form.save(commit=False); b.author=request.user; b.save(); messages.success(request,"Blog published successfully."); return redirect("dashboard")
    return render(request,"blogsite/form.html",{"form":form,"title":"Create Blog","button":"Publish Blog"})
@login_required
def edit_blog(request,pk):
    blog=get_object_or_404(Blog,pk=pk,author=request.user)
    form=BlogForm(request.POST or None,request.FILES or None,instance=blog)
    if form.is_valid(): form.save(); return redirect("dashboard")
    return render(request,"blogsite/form.html",{"form":form,"title":"Edit Blog","button":"Update Blog"})
@login_required
def delete_blog(request,pk):
    blog=get_object_or_404(Blog,pk=pk,author=request.user)
    if request.method=="POST": blog.delete(); messages.success(request,"Blog deleted.")
    return redirect("dashboard")
