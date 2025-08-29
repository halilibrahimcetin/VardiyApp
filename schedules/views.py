from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Schedule

def index(request):
    return render(request, "index.html")


def vardiya(request):
    return render(request, "vardiya.html")


def formlar(request):
    return HttpResponse("Formlar sayfası yakında!")

def arizalar(request):
    return HttpResponse("Arızalar sayfası yakında!")

def arabalar(request):
    return HttpResponse("Arabalar sayfası yakında!")

@csrf_exempt
def save_schedule(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            year = data.get("year")
            month = data.get("month")
            table_data = data.get("data", [])

            # Aynı yıl/ay varsa güncelle
            obj, created = Schedule.objects.update_or_create(
                year=year, month=month,
                defaults={"data": table_data}
            )
            return JsonResponse({"status": "ok", "id": obj.id})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)

    return JsonResponse({"status": "error", "message": "Invalid request"}, status=400)


def load_schedule(request):
    year = request.GET.get("year")
    month = request.GET.get("month")
    if not year or not month:
        return JsonResponse({"status": "error", "message": "Eksik parametre"}, status=400)

    try:
        obj = Schedule.objects.filter(year=year, month=month).last()
        if not obj:
            return JsonResponse({"status": "error", "message": "Kayıt bulunamadı"}, status=404)
        return JsonResponse(obj.data, safe=False)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=400)
