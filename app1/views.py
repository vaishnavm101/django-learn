from django.shortcuts import render
from django.http import HttpResponse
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
    return render(request, "post-create.html")