# BusCafeProject/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('bus_app.urls')), # Підключаємо наш bus_app
]