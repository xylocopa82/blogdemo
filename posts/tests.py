from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from .models import Post


class PostSecurityTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="author", password="safe-password-123")
        self.reader = User.objects.create_user(username="reader", password="safe-password-123")
        self.post = Post.objects.create(title="A post", content="Content", author=self.author)
        self.like_url = reverse("like-post", args=[self.post.pk])

    def test_like_requires_authentication_and_post(self):
        self.assertEqual(self.client.get(self.like_url).status_code, 302)

        self.client.force_login(self.reader)
        self.assertEqual(self.client.get(self.like_url).status_code, 405)

    def test_like_requires_csrf_token_and_toggles_like(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.reader)
        client.get(reverse("blog-home"))
        csrf_token = client.cookies["csrftoken"].value

        self.assertEqual(client.post(self.like_url).status_code, 403)
        response = client.post(
            self.like_url,
            HTTP_ACCEPT="application/json",
            HTTP_X_CSRFTOKEN=csrf_token,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"liked": True, "total_likes": 1})
        self.assertTrue(self.post.likes.filter(pk=self.reader.pk).exists())

    def test_only_the_author_can_edit_or_delete_a_post(self):
        self.client.force_login(self.reader)
        self.assertEqual(self.client.get(reverse("post-update", args=[self.post.pk])).status_code, 403)
        self.assertEqual(self.client.get(reverse("post-delete", args=[self.post.pk])).status_code, 403)
