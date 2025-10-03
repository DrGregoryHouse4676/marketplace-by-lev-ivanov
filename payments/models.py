from django.db import models


class Payment(models.Model):
    class Status(models.TextChoices):
        REQUIRES_ACTION = "requires_action", "Requires action"
        SUCCEEDED = "succeeded", "Succeeded"
        FAILED = "failed", "Failed"
        REFUNDED = "refunded", "Refunded"

    provider = models.CharField(max_length=50)
    provider_charge_id = models.CharField(max_length=100, unique=True)
    order = models.OneToOneField(
        "orders.Order",
        on_delete=models.CASCADE,
        related_name="payment_record",
    )
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3, default="USD")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.REQUIRES_ACTION,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Payment"
        verbose_name_plural = "Payments"
        indexes = [
            models.Index(fields=["status"]),
            models.Index(fields=["provider"]),
        ]

    def __str__(self) -> str:
        return f"Payment {self.provider} {self.provider_charge_id}"
