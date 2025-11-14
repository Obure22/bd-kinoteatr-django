# Create your models here.

from django.db import models


class Country(models.Model):
    Country_ID = models.AutoField(primary_key=True, verbose_name="ID страны")
    Country_name = models.CharField(max_length=100, verbose_name="Название страны",unique=True)

    def __str__(self):
        return str(self.Country_name)


class Company(models.Model):
    Company_ID = models.AutoField(primary_key=True, verbose_name="ID кинокомпании")
    Company_name = models.CharField(max_length=150, unique=True, verbose_name="Название кинокомпании")

    def __str__(self):
        return str(self.Company_name)

class Film(models.Model):
    Film_ID = models.AutoField(primary_key=True, verbose_name="ID")
    Film_name = models.CharField(max_length=200, unique=True, verbose_name="Название фильма")
    duration = models.PositiveIntegerField(verbose_name="Продолжительность (мин)")
    release_start = models.DateField(verbose_name="Дата начала проката")
    release_end = models.DateField(verbose_name="Дата окончания проката")
    country = models.ForeignKey(Country, on_delete=models.CASCADE, verbose_name="Страна",to_field='Country_ID')
    license_number = models.CharField(max_length=50, verbose_name="Номер прокатного удостоверения")
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name="Кинокомпания",to_field='Company_ID')

    def __str__(self):
        return str(self.Film_name)

class Hall(models.Model):
    Hall_number = models.AutoField(primary_key=True, verbose_name="Номер зала")
    Hall_name = models.CharField(max_length=100, verbose_name="Название зала")
    rows = models.PositiveIntegerField(verbose_name="Количество рядов")
    seats_per_row = models.PositiveIntegerField(verbose_name="Мест в ряду")
    format = models.CharField(max_length=3, choices=[('2D', '2D'), ('3D', '3D')], verbose_name="Формат показа")

    def __str__(self):
        return str(self.Hall_number)

class Session(models.Model):
    Session_ID = models.AutoField(primary_key=True, verbose_name="ID")
    Hall_number = models.ForeignKey(Hall, on_delete=models.CASCADE, verbose_name="Номер зала",to_field='Hall_number')
    datetime = models.DateTimeField(verbose_name="Дата и время")
    film = models.ForeignKey(Film, on_delete=models.CASCADE, verbose_name="Фильм",to_field='Film_ID')

    class Meta:
        unique_together = ('Hall_number', 'datetime',)

    def __str__(self):
        return str(self.Session_ID)

class TicketType(models.Model):
    ID_TicketType = models.AutoField(primary_key=True, verbose_name="ID типа билета")
    name = models.CharField(max_length=100, unique=True, verbose_name="Название типа билета")
    discount = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Скидка (в процентах)")

    def __str__(self):
        return str(self.name)

class Ticket(models.Model):
    row = models.PositiveIntegerField(verbose_name="Ряд")
    seat = models.PositiveIntegerField(verbose_name="Место")
    session_ID = models.ForeignKey(Session, on_delete=models.CASCADE, verbose_name="ID сеанса", to_field='Session_ID')
    base_price = models.DecimalField(max_digits=7, decimal_places=2, verbose_name="Стоимость")
    number = models.CharField(max_length=20, verbose_name="Номер билета")
    series = models.CharField(max_length=20, verbose_name="Серия билета")
    final_price = models.DecimalField(max_digits=7, decimal_places=2, verbose_name="Цена продажи")
    type = models.ForeignKey(TicketType, on_delete=models.CASCADE, verbose_name="Тип билета", to_field='ID_TicketType')

    class Meta:
        unique_together = ('row', 'seat','session_ID')

    def __str__(self):
        return f'Билет {self.series}-{self.number} на {self.session_ID} ({self.row}/{self.seat})'
