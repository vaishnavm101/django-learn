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
    students = Student.objects.all()
    print(f"All students: {students}") 
    return render(request, "home.html")



def posts_view(request):
    posts = Post.objects.all() # posts will be of type Query Set
    data = {
        "posts": posts
    }
    return render(request, "posts.html", data)