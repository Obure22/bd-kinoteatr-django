from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='Home'),
    path('Country/', views.Country1, name='Country'),
    path('Company/', views.Company1, name='Company'),
    path('Film/', views.Film1, name='Film'),
    path('Hall/', views.Hall1, name='Hall'),
    path('Session/', views.Session1, name='Session'),
    path('TicketType/', views.TicketType1, name='TicketType'),
    path('Ticket/', views.Ticket1, name='Ticket'),

    path('Report/', views.Report1, name='Report'),
    path('AllTicketsInfo/', views.AllTicketsInfo1, name='AllTicketsInfo'),
    path('ticket/<int:ticket_id>/', views.TicketDetail1, name='TicketDetail'),
]