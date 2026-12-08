from django.contrib import admin
from app1.models import Student, Post


# admin.site.register(Student)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "age", "created_at")
    search_fields = ("name", )


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at", "updated_at", "id")
    search_fields = ("title", "body")
