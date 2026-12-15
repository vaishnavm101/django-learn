"""
URL configuration for django_proj1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.home_view, name="home_view"),
    path("posts", views.posts_view, name="all_posts"),
    # path("posts", views.PostListView.as_view(), name="all_posts"),
    path("post/details/<int:id>", views.post_detail_view, name="post_detail"),
    # path("post/details/<int:id>", views.PostDetailView.as_view(), name="post_detail"),
    path("posts/create", views.post_create_view, name="post_create"),
    # path("posts/create", views.PostCreateView.as_view(), name="post_create"),
    path("post/update/<int:id>", views.post_update_view, name="post_update"),
    path("post/delete/<int:id>", views.post_delete_view, name="post_delete"),
    path("register", views.register_view, name="register"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout")
]




# In views if I write something like this:


#  return redirect("post_create")
