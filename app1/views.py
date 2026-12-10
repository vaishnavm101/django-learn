from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from app1.models import Student, Post

# Create your views here.

# def home_view(request):
#     print("Request came to home view....")
#     response = """
#     <h1>Welcome to the homepage of our web application</h1>
#     <h2>This is developed in Django</h2>
#     """
#     return HttpResponse(response)



def home_view(request):
    print("Request came to home view...")
    return render(request, "home.html")



def posts_view(request):
    allPosts = Post.objects.all()
    data = {
        "posts": allPosts
    }
    return render(request, "posts.html", data)


def post_detail_view(request, id):
    print(f"Post ID: {id}")
    post = Post.objects.get(id=id)
    data = {
        "post": post
    }
    return render(request, "post_detail.html", data)



def post_create_view(request):
    if request.method == "POST":
        title = request.POST.get("title")
        body = request.POST.get("body")
        print(f"Title: {title} Body: {body}")

        Post.objects.create(title=title, body=body)
        return redirect("all_posts")

    return render(request, "post-create.html")



def post_update_view(request, id):
    # post = Post.objects.get(id=id)
    post = get_object_or_404(Post, id=id)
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


def post_delete_view(request, id):
    post = get_object_or_404(Post, id=id)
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
    return render(request, "login.html")