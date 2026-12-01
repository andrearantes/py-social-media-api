from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase


class PostsApiTests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="ana",
            email="ana@example.com",
            password="test-password",
        )
        self.client.force_authenticate(user=self.user)

    def test_list_posts_returns_200(self):
        response = self.client.get(reverse("post-list-create"))
        self.assertEqual(response.status_code, 200)
