# bus_app/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse 
from django.utils import timezone
from .models import CoffeeOrder, GamingStation
import datetime
import random

# --- 1. КЛІЄНТСЬКІ СТОРІНКИ ---

def index(request):
    """Головна сторінка з вибором послуг."""
    return render(request, 'bus_app/index.html')

def coffee_menu(request):
    """Сторінка меню кав'ярні."""
    menu_items = CoffeeOrder.ITEM_CHOICES 
    # Отримуємо повідомлення про успіх, якщо воно було передане при перенаправленні
    success_message = request.GET.get('message')
    
    context = {
        'menu_items': menu_items,
        'success_message': success_message
    }
    return render(request, 'bus_app/coffee_menu.html', context)

def create_coffee_order(request, item_code):
    """Створює нове замовлення кави."""
    valid_item_codes = [code for code, display in CoffeeOrder.ITEM_CHOICES]
    if item_code not in valid_item_codes:
        return HttpResponse("Помилка: Неправильний код напою.", status=400)
    
    # Створення об'єкта замовлення
    CoffeeOrder.objects.create(item=item_code, is_completed=False)
    
    # Перенаправляємо назад на меню з повідомленням про успіх
    return redirect(f"{reverse('coffee')}?message=Ваше замовлення прийнято!")

def gaming_hall(request):
    """Сторінка геймерської зони: відображає лише вільні комп'ютери."""
    # Отримуємо лише вільні комп'ютери
    free_stations = GamingStation.objects.filter(status='FREE').order_by('name')
    
    context = {
        'free_stations': free_stations,
        'message': request.GET.get('message') # Для повідомлень про бронювання
    }
    return render(request, 'bus_app/gaming_hall.html', context)

def book_gaming_station(request, station_id):
    """Бронює вибраний комп'ютер на 1 годину."""
    station = get_object_or_404(GamingStation, pk=station_id)
    
    if request.method == 'POST':
        if station.status == 'FREE':
            # Встановлюємо статус "Зайнятий" і час закінчення через 1 годину
            station.status = 'BUSY'
            station.session_ends = timezone.now() + datetime.timedelta(hours=1)
            station.save()
            
            message = f"Комп'ютер {station.name} заброньовано до {station.session_ends.strftime('%H:%M')}!"
            return redirect(f"{reverse('gaming_hall')}?message={message}")
        
    message = f"Помилка: Комп'ютер {station.name} зараз недоступний."
    return redirect(f"{reverse('gaming_hall')}?message={message}")


def ticket_purchase(request):
    """Сторінка оплати проїзду (з генерацією чека)."""
    return render(request, 'bus_app/ticket_purchase.html')

# --- 2. ПАНЕЛІ ПЕРСОНАЛУ ---

def barista_panel(request):
    """Панель для баристи: відображає активні (невиконані) замовлення."""
    pending_orders = CoffeeOrder.objects.filter(is_completed=False).order_by('time_ordered')
    
    context = {
        'pending_orders': pending_orders,
    }
    return render(request, 'bus_app/barista_panel.html', context)

def complete_order(request, order_id):
    """Позначає замовлення як виконане."""
    if request.method == 'POST':
        order = get_object_or_404(CoffeeOrder, pk=order_id)
        order.is_completed = True
        order.save()
        return redirect('barista_panel')
    return redirect('barista_panel')

def gaming_admin_panel(request):
    """Панель адміністратора геймерського залу."""
    all_stations = GamingStation.objects.all().order_by('name')
    status_choices = GamingStation.STATUS_CHOICES 
    
    context = {
        'all_stations': all_stations,
        'status_choices': status_choices,
    }
    return render(request, 'bus_app/gaming_admin_panel.html', context)

def update_gaming_station(request, station_id):
    """Обробляє POST-запит для зміни статусу або часу сесії, включаючи кастомне додавання часу."""
    station = get_object_or_404(GamingStation, pk=station_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        action = request.POST.get('action')
        
        minutes_to_add_str = request.POST.get('custom_extend_minutes')
        minutes_to_add = 0

        # --- 1. Обробка очищення сесії ---
        if action == 'clear_session':
            station.status = 'FREE'
            station.session_ends = None
        
        # --- 2. Обробка додавання часу ---
        else:
            # Визначаємо кількість хвилин для додавання
            if action == 'extend_time': # Кнопка +1 Година
                minutes_to_add = 60
            elif minutes_to_add_str: # Кастомне введення
                try:
                    minutes_to_add = int(minutes_to_add_str)
                except ValueError:
                    minutes_to_add = 0
            
            if minutes_to_add > 0:
                # Якщо сесія вже є і вона ще не закінчилася, продовжуємо від часу закінчення
                if station.session_ends and station.session_ends > timezone.now():
                    station.session_ends += datetime.timedelta(minutes=minutes_to_add)
                # Інакше (сесія закінчилася, або комп'ютер вільний), починаємо від поточного моменту
                else:
                    station.session_ends = timezone.now() + datetime.timedelta(minutes=minutes_to_add)
                    
                # Якщо комп'ютер був вільний і ми додали час, робимо його зайнятим
                if station.status == 'FREE':
                    station.status = 'BUSY'
        
        # --- 3. Обробка зміни статусу (якщо було обрано лише статус) ---
        if new_status:
             station.status = new_status
            
        station.save()
        
    return redirect('gaming_admin_panel')