from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age =  models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    
    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=150)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # is_deleted = models.BooleanField(default=False)

    # String representation of a post
    def __str__(self):
        return self.title
    