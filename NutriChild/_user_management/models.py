from django.db import models
from django.contrib.auth.models import AbstractUser


class Register(AbstractUser):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    role = models.CharField(
        max_length=20,
        choices=[
            ("admin", "Admin"),
            ("staff", "Staff"),
            ("sponsor", "Sponsor"),
            ("none", "None"),
        ],
        default="none",
    )



class Child(models.Model):
    full_name = models.CharField(max_length=200)
    gender = models.CharField(max_length=100)
    age = models.DecimalField(max_digits=6,decimal_places=2)
    orphanages = models.DateField()



class Nutrition(models.Model):
    meal_name = models.CharField(max_length=100)
    meal_date = models.DateField()
    meal_time = models.TimeField()
    food_items = models.TextField()
    nutritional_info = models.TextField()
    age_group = models.CharField(max_length=100)
    dietary_type = models.CharField(max_length=100)
    portion_size = models.DecimalField(max_digits=6, decimal_places=2)
    meal_status = models.CharField(max_length=100)
    feedback_notes = models.TextField()

# Meal_ID (Primary Key)

# Meal_Name (e.g., Breakfast, Lunch, Snack)

# Meal_Date (date served/planned)

# Meal_Time (time of day)

# Food_Items (list of foods included)

# Nutritional_Info (calories, protein, carbs, fats, vitamins, minerals)

# Age_Group/Category (e.g., 5–7 yrs, 8–10 yrs)

# Dietary_Type (vegetarian, vegan, gluten-free, etc.)

# Portion_Size (grams/ml per serving)

# Meal_Status (planned, served, canceled)

# Feedback/Notes (staff or parent comments)

class Sponsor(models.Model):
    full_name = models.CharField(max_length=200)
    organization_name = models.CharField(max_length=200)
    contact_info = models.TextField()
    sponsorship_type = models.CharField(max_length=100)
    child_id = models.IntegerField()
    orphanage_id = models.IntegerField()
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    contribution_frequency = models.CharField(max_length=100)
    contribution_amount = models.DecimalField(max_digits=100, decimal_places=2, null=True, blank=True, default=0.00)
    payment_method = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    notes = models.TextField()
# Sponsor_ID (Primary Key)

# Full_Name / Organization_Name

# Contact_Info (email, phone, address)

# Sponsorship_Type (child sponsorship, orphanage sponsorship, education, healthcare, etc.)

# Child_ID / Orphanage_ID (foreign key to link sponsorship target)

# Start_Date (when sponsorship began)

# End_Date (optional, if sponsorship has a fixed duration)

# Contribution_Frequency (monthly, quarterly, yearly)

# Contribution_Amount (per cycle)

# Payment_Method (bank transfer, online payment, cheque, etc.)

# Status (active, inactive, pending)

# Notes (special instructions, preferences, or messages)

class Donation(models.Model):
    donor_id = models.IntegerField()
    full_name = models.CharField(max_length=200)
    contact_info = models.TextField()
    donation_date = models.DateField()
    donation_amount = models.DecimalField(max_digits=10, decimal_places=2)
    donation_type = models.CharField(max_length=100)
    payment_method = models.CharField(max_length=100)
    purpose = models.CharField(max_length=200)
    receipt_number = models.CharField(max_length=100)
    acknowledgment_status = models.CharField(max_length=100)
    notes = models.TextField()

# Donor_ID (Primary Key)

# Full_Name / Organization_Name

# Contact_Info (email, phone, address)

# Donation_Date

# Donation_Amount

# Donation_Type (cash, food, clothes, medical supplies, etc.)

# Payment_Method (bank transfer, online payment, cheque, in-kind)

# Purpose (general support, festival donation, emergency relief, etc.)

# Receipt_Number (for tracking and acknowledgment)

# Acknowledgment_Status (thank-you sent, pending)

# Notes (any donor message or conditions)







