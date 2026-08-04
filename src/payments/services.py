from .exceptions import ValidationError, IdempotencyError
from .models import Payment 

def process_payment(data):

    # Validation 
    if not data.get('amount'):
        raise ValidationError("Amount is required")

    if not data.get('currency'): 
        raise ValidationError("Currency is required")

    if not data.get('idempotency_key'):
        raise ValidationError("Idempotency_key is required")

    # Idempotency 
    existing_payment = Payment.objects.filter(
        idempotency_key=data.get("idempotency_key")
    ).first()

    if existing_payment:
        raise IdempotencyError("Duplicate request")

    # Save Payment
    payment = Payment.objects.create(
        idempotency_key=data.get("idempotency_key"),
        amount=data.get("amount"),
        currency=data.get("currency"),
        customer_id=data.get("customer_id"),
        ip_address=data.get("ip_address"),
        device_id=data.get("device_id"),
        status="RECEIVED"
    )
    
    return payment