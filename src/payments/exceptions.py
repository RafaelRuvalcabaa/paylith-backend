class PaymentError(Exception):
    pass 
class ValidationError(PaymentError):
    pass
class IdempotencyError(PaymentError):
    pass