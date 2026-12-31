from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.accounts.models import Address
from apps.catalog.models import Product, ProductVariant
from apps.orders.models import Order, OrderItem, Payment

User = get_user_model()


class OrderModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="orders@example.com",
            password="StrongPass123!",
            phone="09120000021",
        )
        self.address = Address.objects.create(
            user=self.user,
            province="Tehran",
            city="Tehran",
            address="Test address",
            postal_code="1234567890",
        )
        self.product = Product.objects.create(name="Drill", slug="model-drill")
        self.variant = ProductVariant.objects.create(
            product=self.product,
            sku="MODEL-DRILL-1",
            price=Decimal("25.00"),
        )
        self.order = Order.objects.create(
            user=self.user,
            address=self.address,
            subtotal=Decimal("50.00"),
            total_price=Decimal("50.00"),
        )

    def test_order_defaults_and_user_address_relationships(self):
        self.assertEqual(self.order.status, Order.Status.PENDING)
        self.assertEqual(self.order.payment_status, Order.PaymentStatus.PENDING)
        self.assertEqual(self.order.user, self.user)
        self.assertEqual(self.order.address, self.address)

    def test_order_item_keeps_product_name_and_price_snapshots(self):
        item = OrderItem.objects.create(
            order=self.order,
            product=self.product,
            variant=self.variant,
            product_name=self.product.name,
            unit_price=Decimal("25.00"),
            quantity=2,
            total_price=Decimal("50.00"),
        )

        self.product.name = "Renamed drill"
        self.product.save(update_fields=["name"])
        self.variant.price = Decimal("30.00")
        self.variant.save(update_fields=["price"])
        item.refresh_from_db()

        self.assertEqual(item.order, self.order)
        self.assertEqual(item.product, self.product)
        self.assertEqual(item.variant, self.variant)
        self.assertEqual(item.product_name, "Drill")
        self.assertEqual(item.unit_price, Decimal("25.00"))

    def test_payment_defaults_choices_and_order_relationship(self):
        payment = Payment.objects.create(
            order=self.order,
            method=Payment.Method.ONLINE,
            amount=Decimal("50.00"),
        )

        self.assertEqual(payment.status, Payment.Status.PENDING)
        self.assertEqual(payment.order, self.order)
        self.assertEqual(self.order.payments.get(), payment)
        self.assertIn((Payment.Status.SUCCESS, "Success"), Payment.Status.choices)
        self.assertIn((Payment.Status.FAILED, "Failed"), Payment.Status.choices)

        payment.status = "unknown"
        with self.assertRaises(ValidationError):
            payment.full_clean()

    def test_order_item_rejects_non_positive_quantity(self):
        item = OrderItem(
            order=self.order,
            product=self.product,
            variant=self.variant,
            product_name=self.product.name,
            unit_price=Decimal("25.00"),
            quantity=0,
            total_price=Decimal("0.00"),
        )

        with self.assertRaises(ValidationError):
            item.full_clean()
