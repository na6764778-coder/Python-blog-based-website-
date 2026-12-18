from django.urls import path
from . import views
urlpatterns=[
path("",views.home,name="home"),path("signup/",views.signup_view,name="signup"),
path("login/",views.login_view,name="login"),path("logout/",views.logout_view,name="logout"),
path("blog/<int:pk>/",views.detail,name="detail"),path("dashboard/",views.dashboard,name="dashboard"),
path("blog/create/",views.create_blog,name="create_blog"),path("blog/<int:pk>/edit/",views.edit_blog,name="edit_blog"),
path("blog/<int:pk>/delete/",views.delete_blog,name="delete_blog")]
