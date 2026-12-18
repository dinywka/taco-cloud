from django.http import JsonResponse
from .data import INGREDIENTS
import json
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST


def health(request):
    return JsonResponse({"status": "ok"})

def ingredients_list(request):
    return JsonResponse({"ingredients": INGREDIENTS})

@csrf_exempt
@require_POST
def taco_create(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    if not isinstance(payload, dict):  # payload не словарь
        return JsonResponse({"error": "Wrong data type"}, status=400)

    name = payload.get("name")
    if not name:  # name нет или он пустой
        return JsonResponse({"error": "name is required"}, status=400)

    return JsonResponse({"name": name}, status=201)