from django.contrib import admin

from .models import Order, OrderItem, SellerPayout, Shipment


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ("product", "product_title_snapshot", "price_snapshot", "quantity", "line_total")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "buyer",
        "seller",
        "status",
        "total",
        "currency",
        "placed_at",
    )
    list_filter = ("status", "currency", "placed_at")
    search_fields = ("buyer__username", "seller__display_name")
    inlines = [OrderItemInline]
    list_select_related = ("buyer", "seller", "payment_record")


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ("order", "carrier", "tracking_number", "status", "shipped_at", "delivered_at")
    list_filter = ("status",)
    search_fields = ("order__buyer__username", "tracking_number")


@admin.register(SellerPayout)
class SellerPayoutAdmin(admin.ModelAdmin):
    list_display = ("order", "seller", "amount", "currency", "status", "paid_at")
    list_filter = ("status", "currency")
    search_fields = ("seller__display_name", "order__buyer__username")
