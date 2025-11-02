# bus_app/models.py

from django.db import models
from django.utils import timezone 

# --- 1. Модель для Кав'ярні (Замовлення) ---
class CoffeeOrder(models.Model):
    ITEM_CHOICES = [
        ('ESP', 'Еспресо (45 грн)'),
        ('CAP', 'Капучино (60 грн)'),
        ('LAT', 'Лате (65 грн)'),
    ]
    
    item = models.CharField(
        max_length=3,
        choices=ITEM_CHOICES,
        verbose_name="Напій/Товар"
    )
    time_ordered = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Час замовлення"
    )
    is_completed = models.BooleanField(
        default=False, 
        verbose_name="Виконано"
    )
    
    class Meta:
        verbose_name = "Замовлення Кави"
        verbose_name_plural = "Замовлення Кави"
        ordering = ['-time_ordered']
        
    def __str__(self):
        return f"{self.get_item_display()} ({'Готово' if self.is_completed else 'В очікуванні'})"


# --- 2. Модель для Геймерської Зони (Комп'ютери) ---
class GamingStation(models.Model):
    STATUS_CHOICES = [
        ('FREE', 'Вільний'),
        ('BUSY', 'Зайнятий'),
        ('MNT', 'На обслуговуванні'),
    ]
    
    name = models.CharField(
        max_length=50, 
        unique=True, 
        verbose_name="Назва/Номер Комп'ютера"
    )
    status = models.CharField(
        max_length=4,
        choices=STATUS_CHOICES,
        default='FREE',
        verbose_name="Статус"
    )
    session_ends = models.DateTimeField(
        null=True, 
        blank=True, 
        verbose_name="Кінець сесії"
    )
    
    class Meta:
        verbose_name = "Комп'ютер"
        verbose_name_plural = "Комп'ютери"

    def __str__(self):
        return f"Комп'ютер {self.name} ({self.get_status_display()})"