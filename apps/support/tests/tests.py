from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.support.models import ContactMessage, FAQ

User = get_user_model()


class FAQAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="user@example.com",
            phone="09123456789",
            password="StrongPass123!",
        )
        self.staff = User.objects.create_user(
            email="staff@example.com",
            phone="09123456780",
            password="StrongPass123!",
            is_staff=True,
        )
        self.active = FAQ.objects.create(
            question="Active?", answer="Yes", display_order=1
        )
        self.inactive = FAQ.objects.create(
            question="Hidden?", answer="No", is_active=False, display_order=2
        )
        self.list_url = reverse("faq-list")

    def test_public_sees_only_active_faqs(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        ids = [item["id"] for item in response.data["results"]]
        self.assertEqual(ids, [self.active.pk])

    def test_staff_sees_all_faqs(self):
        self.client.force_authenticate(self.staff)
        response = self.client.get(self.list_url)
        ids = [item["id"] for item in response.data["results"]]
        self.assertIn(self.inactive.pk, ids)

    def test_regular_user_cannot_create_faq(self):
        self.client.force_authenticate(self.user)
        response = self.client.post(
            self.list_url, {"question": "Q", "answer": "A"}
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_staff_can_create_faq(self):
        self.client.force_authenticate(self.staff)
        response = self.client.post(
            self.list_url,
            {"question": "New?", "answer": "New answer"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class ContactMessageAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="user@example.com",
            phone="09123456789",
            password="StrongPass123!",
        )
        self.staff = User.objects.create_user(
            email="staff@example.com",
            phone="09123456780",
            password="StrongPass123!",
            is_staff=True,
        )
        self.list_url = reverse("contactmessage-list")
        self.payload = {
            "name": "Visitor",
            "email": "visitor@example.com",
            "subject": "Question",
            "message": "How can I help?",
        }

    def create_message(self):
        return ContactMessage.objects.create(**self.payload)

    def test_anonymous_user_can_submit_message(self):
        response = self.client.post(self.list_url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        message = ContactMessage.objects.get()
        self.assertIsNone(message.user)
        self.assertFalse(message.is_read)

    def test_guest_cannot_submit_invalid_message(self):
        response = self.client.post(
            self.list_url,
            {"name": "Visitor", "email": "not-an-email"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertFalse(ContactMessage.objects.exists())

    def test_authenticated_user_is_attached_to_message(self):
        self.client.force_authenticate(self.user)
        response = self.client.post(
            self.list_url,
            {
                **self.payload,
                "user": self.staff.pk,
                "is_read": True,
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        message = ContactMessage.objects.get()
        self.assertEqual(message.user, self.user)
        self.assertFalse(message.is_read)
        self.assertNotIn("user", response.data)
        self.assertFalse(response.data["is_read"])

    def test_only_staff_can_list_messages(self):
        message = self.create_message()
        detail_url = reverse("contactmessage-detail", args=[message.pk])
        mark_read_url = reverse(
            "contactmessage-mark-as-read", args=[message.pk]
        )

        protected_requests = (
            ("get", self.list_url, None),
            ("get", detail_url, None),
            ("put", detail_url, self.payload),
            ("patch", detail_url, {"subject": "Changed"}),
            ("delete", detail_url, None),
            ("post", mark_read_url, {}),
        )
        for method, url, data in protected_requests:
            with self.subTest(user="anonymous", method=method, url=url):
                response = getattr(self.client, method)(url, data=data)
                self.assertIn(
                    response.status_code,
                    {status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN},
                )

        self.client.force_authenticate(self.user)
        for method, url, data in protected_requests:
            with self.subTest(user="non-admin", method=method, url=url):
                response = getattr(self.client, method)(url, data=data)
                self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_list_retrieve_and_mark_message_as_read(self):
        message = self.create_message()
        message.user = self.user
        message.save(update_fields=["user"])
        self.client.force_authenticate(self.staff)

        list_response = self.client.get(self.list_url)
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            list_response.data["results"][0]["user"], self.user.pk
        )

        detail_url = reverse("contactmessage-detail", args=[message.pk])
        detail_response = self.client.get(detail_url)
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.data["user"], self.user.pk)
        self.assertFalse(detail_response.data["is_read"])

        mark_read_url = reverse(
            "contactmessage-mark-as-read", args=[message.pk]
        )
        mark_response = self.client.post(mark_read_url, {}, format="json")
        self.assertEqual(mark_response.status_code, status.HTTP_200_OK)
        self.assertTrue(mark_response.data["is_read"])
        message.refresh_from_db()
        self.assertTrue(message.is_read)

    def test_admin_can_update_and_delete_messages(self):
        message = self.create_message()
        self.client.force_authenticate(self.staff)
        detail_url = reverse("contactmessage-detail", args=[message.pk])

        update_response = self.client.patch(
            detail_url, {"subject": "Updated"}, format="json"
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.data["subject"], "Updated")

        delete_response = self.client.delete(detail_url)
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(ContactMessage.objects.filter(pk=message.pk).exists())
