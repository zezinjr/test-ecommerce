from django.contrib.auth.models import User

from rest_framework.test import APITestCase

from core.models import Cart


class CartApiTest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="edu",
            password="123456"
        )

    def test_create_cart(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.post(
            "/api/carts/",
            {
                "user": self.user.id
            }
        )

        self.assertEqual(
            response.status_code,
            201
        )

        self.assertTrue(
            Cart.objects.exists()
        )