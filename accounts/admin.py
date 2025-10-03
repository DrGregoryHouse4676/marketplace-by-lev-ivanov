from django.contrib import admin

from .models import Address, SellerProfile, UserProfile


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ("user", "line1", "city", "country", "type", "is_default")
    list_filter = ("type", "country", "is_default")
    search_fields = ("line1", "city", "region", "postal_code", "user__username")


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "default_shipping_address")
    search_fields = ("user__username", "user__email", "phone")


@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "user", "status")
    list_filter = ("status",)
    search_fields = ("display_name", "user__username", "user__email")
