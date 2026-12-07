from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('customer', 'Customer'),
        ('technician', 'Technician'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class TechnicianProfile(models.Model):
    SPECIALTY_CHOICES = (
        ('gas', 'Gas Pipeline & Stove'),
        ('electrical', 'Electrical & Wiring'),
        ('ac_fridge', 'AC & Refrigerator'),
        ('plumbing', 'Plumbing & Water Pump'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='tech_profile')
    specialty = models.CharField(max_length=30, choices=SPECIALTY_CHOICES)
    experience_years = models.PositiveIntegerField(default=1)
    bio = models.TextField(blank=True)
    nid_document = models.ImageField(upload_to='nid_docs/', blank=True, null=True)
    profile_photo = models.ImageField(upload_to='tech_photos/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    avg_rating = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} - {self.get_specialty_display()}"