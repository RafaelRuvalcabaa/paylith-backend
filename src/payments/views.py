from django.shortcuts import render
from django.http import JsonResponse
import json 
from django.views.decorators.csrf import csrf_exempt

from .services import process_payment
from .exceptions import PaymentError

@csrf_exempt
def create_payment(request):

    if request.method != "POST":
        return JsonResponse({"error": "method not allowed"}, status=405)

    try:
        data = json.loads(request.body)

        payment = process_payment(data)

        return JsonResponse({
            "id": str(payment.id),
            "status": payment.status
        }, status=201)

    except PaymentError as e:
        return JsonResponse({"error": str(e)}, status=400)

    except Exception:
        return JsonResponse({"error": "internal error"}, status=500)