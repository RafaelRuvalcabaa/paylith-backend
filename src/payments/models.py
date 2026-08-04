from django.db import models
import uuid 

# Create your models here.
class Payment(models.Model):

    id = models.UUIDFields(primary_key = True, default=uuid.uuid4, editable=false)

    idempotencya_key = models.CharField(max_length=255, unique=True)

    amount = models.DecimalField(max_digits= 10, decimal_places = 2)

    currency = models.CharField(max_length=10)

    customer_id = models.CharField(max_length=10)

    ip_address = models.GenericIPAddressField1

    device_id = models.CharField(max_length=255)

    status = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add = True)

    processed_at = models.DateTimeField(null= True, blank=True)

    