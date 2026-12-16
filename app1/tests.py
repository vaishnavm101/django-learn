from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from app1.models import Post
# Create your tests here.


# class MyTestCases(TestCase):
#     def test_first_test_case(self):
#         self.assertEqual(50, 51)
#         self.assertEqual(7 > 5, 13 < 20)



# class DemoTest(TestCase):
#     def test_first_testcase(self):
#         self.assertEqual(100, 100)
#         self.assertEqual(10 > 5, 5 > 2)


# class PostsTests(TestCase):
    # def setUp(self):
    #     self.user = 
    
    # def test_create_post_non_loggedin_user(self):
    #     response = self.client.post(reverse("post_create"), {
    #         "title": "New Post Title",
    #         "body": "Post body"
    #     })
    #     print(f"It returned this code: {response.status_code}")
    #     print(f"It redirected to this page: {response.url}")
    #     self.assertEqual(response.status_code, 302)
    #     self.assertIn("/login", response.url)

    # def test_create_post_authenticated_user(self):

    #     response = self.client.post(reverse("post_create"), {
    #         "title": "New Post Title",
    #         "body": "Post body"
    #     })




class PostsTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testinguser",
            password="TestingPassword@345"
        )
        self.other_user = User.objects.create_user(
            username="otheruser",
            password="OtherUserPassword@849"
        )
        self.post = Post.objects.create(
            title = "Testing Post Original title",
            body = "Testing Post Original body...",
            author = self.user
        )


    def test_create_post_by_non_loggedin_user(self):
        response = self.client.post(reverse("post_create"), {
            "title": "Testing post title",
            "body": "Testing post body..."
        })
        # print(f"The status code was: {response.status_code}")
        self.assertEqual(response.status_code, 302)
        # print(f"We got redirected to this page: {response.url}")
        self.assertIn("/login", response.url)

    
    def test_create_post_loggedin_user(self):
        self.client.login(username="testinguser", password="TestingPassword@345")
        response = self.client.post(reverse("post_create"), {
            "title": "New Post from testing",
            "body": "New post body...."
        })
        self.assertRedirects(response, reverse("all_posts"))
        self.assertEqual(Post.objects.count(), 2)
        self.assertEqual(Post.objects.last().author, self.user)

    def test_update_post_by_author(self):
        self.client.login(username="testinguser", password="TestingPassword@345")
        response = self.client.post(reverse("post_update", args=[self.post.id]), {
            "title": "Updated Title for testing post",
            "body": "Updated body for testing post"
        })
        self.assertRedirects(response, reverse("all_posts"))
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated Title for testing post")
    
    def test_update_post_by_non_author(self):
        self.client.login(username="otheruser", password="OtherUserPassword@849")
        response = self.client.post(reverse("post_update", args=[self.post.id]),{
            "title": "New Title by other user",
            "body": "New body by other user"
        })
        self.assertEqual(response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Testing Post Original title")


class AuthenticationTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="bolanle",
            password="Testing@1234"
        )

    def test_login_success(self):
        response = self.client.post(reverse("login"), {
            "username": "bolanle",
            "password": "Testing@1234"
        })
        self.assertRedirects(response, reverse("home_view"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_login_invalid_credentails(self):
        response = self.client.post(reverse("login"), {
            "username": "bolanle",
            "password": "Testing@9032"
        })
        # print(response.text)
        self.assertIn("Invalid username/password", response.text)

