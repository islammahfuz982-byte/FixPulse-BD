from django.contrib import admin
from .models import UserProfile, TechnicianProfile, ServiceRequest, ChatMessage, Review


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'role', 'created_at')
    list_filter = ('role',)
    search_fields = ('user__username', 'phone')


@admin.register(TechnicianProfile)
class TechnicianProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialty', 'experience_years', 'is_verified', 'avg_rating')
    list_filter = ('specialty', 'is_verified')
    list_editable = ('is_verified',)
    search_fields = ('user__username', 'user__first_name')


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('title', 'customer', 'category', 'urgency', 'status', 'assigned_technician', 'created_at')
    list_filter = ('category', 'urgency', 'status')
    search_fields = ('title', 'location', 'customer__username')


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('service_request', 'sender', 'receiver', 'sent_at', 'is_read')
    list_filter = ('is_read',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('service_request', 'reviewer', 'technician', 'rating_score', 'created_at')
    list_filter = ('rating_score',)