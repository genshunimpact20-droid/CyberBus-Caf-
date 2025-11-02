# bus_app/admin.py

from django.contrib import admin
from .models import CoffeeOrder, GamingStation

# Адмін-панель для Замовлень Кави 
@admin.register(CoffeeOrder)
class CoffeeOrderAdmin(admin.ModelAdmin):
    list_display = ('item', 'time_ordered', 'is_completed')
    list_filter = ('is_completed',)
    list_editable = ('is_completed',) 
    search_fields = ('item',)

# Адмін-панель для Комп'ютерів 
@admin.register(GamingStation)
class GamingStationAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'session_ends')
    list_filter = ('status',)
    list_editable = ('status', 'session_ends') 
    search_fields = ('name',)