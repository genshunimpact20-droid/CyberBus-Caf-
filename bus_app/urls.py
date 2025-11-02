# bus_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Клієнтські сторінки
    path('', views.index, name='index'), 
    path('coffee/', views.coffee_menu, name='coffee'),
    path('coffee/order/<str:item_code>/', views.create_coffee_order, name='create_coffee_order'), 
    path('hall/', views.gaming_hall, name='gaming_hall'),
    path('hall/book/<int:station_id>/', views.book_gaming_station, name='book_gaming_station'), # Для бронювання
    path('ticket/', views.ticket_purchase, name='ticket'),

    # Панелі для персоналу
    path('staff/barista/', views.barista_panel, name='barista_panel'),
    path('staff/barista/complete/<int:order_id>/', views.complete_order, name='complete_order'),
    path('staff/gaming/', views.gaming_admin_panel, name='gaming_admin_panel'),
    path('staff/gaming/update/<int:station_id>/', views.update_gaming_station, name='update_gaming_station'),
]