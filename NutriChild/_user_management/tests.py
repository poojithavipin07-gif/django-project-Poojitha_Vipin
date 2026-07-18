from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Child, Donation, Nutrition, Sponsor


class LoginTests(TestCase):
    def test_login_redirects_to_dashboard_for_valid_credentials(self):
        user = get_user_model().objects.create_user(
            username="loginuser",
            password="secret123",
            role="admin",
        )

        response = self.client.post(
            reverse("log_in"),
            {"username": user.username, "password": "secret123"},
        )

        self.assertRedirects(response, reverse("dashboard"))


class DashboardTests(TestCase):
    def test_dashboard_shows_database_counts(self):
        Child.objects.create(full_name="Alice", gender="Female", age=Decimal("7"), orphanages="2024-01-01")
        Nutrition.objects.create(
            meal_name="Lunch",
            meal_date="2024-01-01",
            meal_time="12:00:00",
            food_items="Rice",
            nutritional_info="Balanced",
            age_group="5-7",
            dietary_type="Vegetarian",
            portion_size=Decimal("200"),
            meal_status="served",
            feedback_notes="Good",
        )
        Donation.objects.create(
            donor_id=1,
            full_name="Donor One",
            contact_info="donor@example.com",
            donation_date="2024-01-01",
            donation_amount=Decimal("100"),
            donation_type="Cash",
            payment_method="Bank Transfer",
            purpose="General Support",
            receipt_number="R001",
            acknowledgment_status="sent",
            notes="Thanks",
        )
        Sponsor.objects.create(
            full_name="Sponsor One",
            organization_name="Org",
            contact_info="sponsor@example.com",
            sponsorship_type="Child",
            child_id=1,
            orphanage_id=1,
            start_date="2024-01-01",
            end_date="2024-12-31",
            contribution_frequency="Monthly",
            contribution_amount=Decimal("50"),
            payment_method="Bank Transfer",
            status="active",
            notes="Regular",
        )

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.context["child_count"], 1)
        self.assertEqual(response.context["nutrition_count"], 1)
        self.assertEqual(response.context["donation_count"], 1)
        self.assertEqual(response.context["health_count"], 1)


class RoleBasedAccessTests(TestCase):
    def setUp(self):
        self.admin = get_user_model().objects.create_user(
            username="adminuser",
            password="secret123",
            role="admin",
        )
        self.staff = get_user_model().objects.create_user(
            username="staffuser",
            password="secret123",
            role="staff",
        )
        self.sponsor = get_user_model().objects.create_user(
            username="sponsoruser",
            password="secret123",
            role="sponsor",
        )
        self.none = get_user_model().objects.create_user(
            username="noneuser",
            password="secret123",
            role="none",
        )

    def test_admin_and_staff_can_access_child_form(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse("child_form"))
        self.assertEqual(response.status_code, 200)

        self.client.force_login(self.staff)
        response = self.client.get(reverse("child_form"))
        self.assertEqual(response.status_code, 200)

    def test_sponsor_and_none_cannot_access_child_form(self):
        self.client.force_login(self.sponsor)
        response = self.client.get(reverse("child_form"))
        self.assertEqual(response.status_code, 302)

        self.client.force_login(self.none)
        response = self.client.get(reverse("child_form"))
        self.assertEqual(response.status_code, 302)

    def test_sponsor_can_access_sponsor_form_but_none_cannot(self):
        self.client.force_login(self.sponsor)
        response = self.client.get(reverse("spon_form"))
        self.assertEqual(response.status_code, 200)

        self.client.force_login(self.none)
        response = self.client.get(reverse("spon_form"))
        self.assertEqual(response.status_code, 302)
