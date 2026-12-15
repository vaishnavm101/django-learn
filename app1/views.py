from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from app1.models import Student, Post
from django.contrib.auth.decorators import login_required

from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy



# Create your views here.

# def home_view(request):
#     print("Request came to home view....")
#     response = """
#     <h1>Welcome to the homepage of our web application</h1>
#     <h2>This is developed in Django</h2>
#     """
#     return HttpResponse(response)



def home_view(request):
    return render(request, "home.html")



def posts_view(request):
    allPosts = Post.objects.all()
    data = {
        "posts": allPosts
    }
    return render(request, "posts.html", data)


class PostListView(ListView):
    model = Post
    template_name = "posts.html"
    context_object_name = "posts"


def post_detail_view(request, id):
    print(f"Post ID: {id}")
    # post = Post.objects.get(id=id)
    post = get_object_or_404(Post, id=id)
    data = {
        "post": post
    }
    return render(request, "post_detail.html", data)


class PostDetailView(DetailView):
    model = Post
    template_name = "post_detail.html"
    context_object_name = "post"
    pk_url_kwarg = "id"


@login_required
def post_create_view(request):
    if request.method == "POST":
        title = request.POST.get("title")
        body = request.POST.get("body")
        print(f"Title: {title} Body: {body}")

        Post.objects.create(title=title, body=body, author=request.user)
        return redirect("all_posts")

    return render(request, "post-create.html")


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ["title", "body"]
    template_name = "post-create.html"
    success_url = reverse_lazy("all_posts")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    



@login_required
def post_update_view(request, id):
    post = Post.objects.get(id=id)
    # post = get_object_or_404(Post, id=id)
    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to edit this post.")
    data = {
        "post": post
    }
    if request.method == "POST":
        title = request.POST.get("title")
        body = request.POST.get("body")
        post.title = title
        post.body = body
        post.save()
        return redirect("all_posts")
    return render(request, "post-update.html", data)

@login_required
def post_delete_view(request, id):
    post = get_object_or_404(Post, id=id)
    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to delete this post.")
    post.delete()
    print("Post is delete!")
    return redirect("all_posts")



def register_view(request):
    if request.method == "POST":
        # Now we have to create new user's account
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        # User.objects.create(username=username, email=email, password=password)

        user = User(username=username, email=email)
        user.set_password(password)
        user.save()
        return redirect("all_posts")
        print(f"Username: {username} Email: : {email} Password: {password}")
    return render(request, "register.html")
    
    

def login_view(request):
    data = {}
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        print(f"username: {username} password: {password}")
        user = authenticate(request, username=username, password=password)
        if user:
            print("Authentication was successfull!")
            login(request, user)
            return redirect("home_view")
        else:
            print("Failure in authentication!!!!")
            data["message"] = "Invalid username/password" 
    return render(request, "login.html", data)



def logout_view(request):
    logout(request)
    return redirect("home_view")



