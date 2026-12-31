from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.catalog.models import Product, ProductVariant
from apps.orders.models import Order

User = get_user_model()


class CoreFlowSmokeTests(APITestCase):
    def test_register_login_browse_add_to_cart_and_create_order(self):
        email = "smoke@example.com"
        password = "StrongPass123!"
        registration_response = self.client.post(
            reverse("user-list"),
            {
                "email": email,
                "phone": "09120000031",
                "password": password,
                "password1": password,
            },
            format="json",
        )
        self.assertEqual(
            registration_response.status_code, status.HTTP_201_CREATED
        )

        login_response = self.client.post(
            reverse("token_obtain_pair"),
            {"email": email, "password": password},
            format="json",
        )
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {login_response.data['access']}"
        )

        product = Product.objects.create(name="Smoke drill", slug="smoke-drill")
        variant = ProductVariant.objects.create(
            product=product,
            sku="SMOKE-DRILL-1",
            price=Decimal("40.00"),
            stock=4,
        )
        catalog_response = self.client.get(reverse("product-list"))
        self.assertEqual(catalog_response.status_code, status.HTTP_200_OK)
        self.assertIn(
            product.pk, [item["id"] for item in catalog_response.data["results"]]
        )

        cart_response = self.client.post(
            reverse("cart-item-list"),
            {"product": product.pk, "variant": variant.pk, "quantity": 2},
            format="json",
        )
        self.assertEqual(cart_response.status_code, status.HTTP_201_CREATED)

        address_response = self.client.post(
            reverse("address-list"),
            {
                "province": "Tehran",
                "city": "Tehran",
                "address": "Smoke test address",
                "postal_code": "1234567890",
            },
            format="json",
        )
        self.assertEqual(address_response.status_code, status.HTTP_201_CREATED)

        order_response = self.client.post(
            reverse("order-list"),
            {"address": address_response.data["id"]},
            format="json",
        )
        self.assertEqual(order_response.status_code, status.HTTP_201_CREATED)
        order = Order.objects.get(pk=order_response.data["order_id"])
        self.assertEqual(order.user, User.objects.get(email=email))
        self.assertEqual(order.total_price, Decimal("80.00"))
        self.assertEqual(order.items.count(), 1)
