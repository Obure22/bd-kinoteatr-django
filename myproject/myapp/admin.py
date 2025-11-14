from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Country)
admin.site.register(Company)
admin.site.register(Film)
admin.site.register(Hall)
admin.site.register(Session)
admin.site.register(TicketType)
admin.site.register(Ticket)