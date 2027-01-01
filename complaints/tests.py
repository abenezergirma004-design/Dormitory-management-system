from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Complaint


class ComplaintPageTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="student1", password="pass12345")
        self.other = User.objects.create_user(username="student2", password="pass12345")
        self.url = reverse("complaints:list")

    def test_logged_out_user_is_redirected(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)

    def test_user_can_submit_complaint(self):
        self.client.force_login(self.user)
        self.client.post(self.url, {"title": "Broken light", "description": "Room light is out"})
        complaint = Complaint.objects.get()
        self.assertEqual(complaint.submitted_by, self.user)
        self.assertEqual(complaint.status, Complaint.Status.PENDING)

    def test_user_sees_only_own_complaints(self):
        Complaint.objects.create(submitted_by=self.other, title="Noisy neighbour", description="At night")
        self.client.force_login(self.user)
        response = self.client.get(self.url)
        self.assertNotContains(response, "Noisy neighbour")
