from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

# Create your tests here.

class DemoTest(TestCase):
    def test_first_testcase(self):
        self.assertEqual(100, 100)
        self.assertEqual(10 > 5, 5 > 2)


class PostsTests(TestCase):
    # def setUp(self):
    #     self.user = 
    
    def test_create_post_non_loggedin_user(self):
        response = self.client.post(reverse("post_create"), {
            "title": "New Post Title",
            "body": "Post body"
        })
        print(f"It returned this code: {response.status_code}")
        print(f"It redirected to this page: {response.url}")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.url)

    def test_create_post_authenticated_user(self):

        response = self.client.post(reverse("post_create"), {
            "title": "New Post Title",
            "body": "Post body"
        })