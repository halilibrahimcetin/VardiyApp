from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('schedules.urls')),   # <-- schedules app’in URL’lerini buraya bağla
]
