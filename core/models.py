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


class ServiceRequest(models.Model):
    CATEGORY_CHOICES = (
        ('gas', 'Gas Leakage / Stove Repair'),
        ('electrical', 'Electrical Short Circuit / Wiring'),
        ('ac_fridge', 'AC / Refrigerator Breakdown'),
        ('plumbing', 'Plumbing / Water Pump'),
    )
    URGENCY_CHOICES = (
        ('high', 'High (Immediate Emergency)'),
        ('medium', 'Medium (Within Today)'),
    )
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    )
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posted_requests')
    assigned_technician = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_jobs')
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    description = models.TextField()
    location = models.CharField(max_length=255)
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default='high')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    agreed_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"


class ChatMessage(models.Model):
    service_request = models.ForeignKey(ServiceRequest, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    body = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"From {self.sender.username} to {self.receiver.username}"


class Review(models.Model):
    service_request = models.OneToOneField(ServiceRequest, on_delete=models.CASCADE, related_name='review')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_reviews')
    technician = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_reviews')
    rating_score = models.PositiveIntegerField(default=5)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.rating_score} Stars for {self.technician.username}"