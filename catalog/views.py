from django.http import JsonResponse
from .data import INGREDIENTS

def health(request):
    return JsonResponse({"status": "ok"})

def ingredients_list(request):
    return JsonResponse({"ingredients": INGREDIENTS})

