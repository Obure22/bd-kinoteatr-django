# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django import forms
from django.db.models import Sum, Count
from django.db.models.functions import TruncDate, TruncYear,ExtractYear


def home(request):
    return render(request, 'myapp/home.html')

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = '__all__'


def Country1(request):
    countries = Country.objects.all()
    form = CountryForm()

    if request.method == 'POST':
        if 'add' in request.POST:
            form = CountryForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('Country')


        elif 'edit' in request.POST:
            country = get_object_or_404(Country, pk=request.POST.get('Country_ID'))
            form = CountryForm(request.POST, instance=country)
            if form.is_valid():
                form.save()
                return redirect('Country')

        elif 'delete' in request.POST:
            country = get_object_or_404(Country, pk=request.POST.get('Country_ID'))
            country.delete()
            return redirect('Country')

    return render(request, 'myapp/country.html', {'countries': countries, 'form': form})

class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = '__all__'


def Company1(request):
    companies = Company.objects.all()
    form = CompanyForm()

    if request.method == 'POST':
        if 'add' in request.POST:
            form = CompanyForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('Company')

        elif 'edit' in request.POST:
            company = get_object_or_404(Company, pk=request.POST.get('Company_ID'))
            form = CompanyForm(request.POST, instance=company)
            if form.is_valid():
                form.save()
                return redirect('Company')

        elif 'delete' in request.POST:
            company = get_object_or_404(Company, pk=request.POST.get('Company_ID'))
            company.delete()
            return redirect('Company')

    return render(request, 'myapp/company.html', {'companies': companies, 'form': form})

class FilmForm(forms.ModelForm):

    class Meta:
        model = Film
        fields = '__all__'
        widgets = {
            'country': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
            'company': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
        }


def Film1(request):
    films = Film.objects.all()
    form = FilmForm()
    countries = Country.objects.all()
    companies = Company.objects.all()

    if request.method == 'POST':
        if 'add' in request.POST:
            form = FilmForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('Film')


        elif 'edit' in request.POST:
            film = get_object_or_404(Film, pk=request.POST.get('Film_ID'))
            form = FilmForm(request.POST, instance=film)
            if form.is_valid():
                form.save()
                return redirect('Film')

        elif 'delete' in request.POST:
            film = get_object_or_404(Film, pk=request.POST.get('Film_ID'))
            film.delete()
            return redirect('Film')

    return render(request, 'myapp/film.html', {'films': films, 'form': form, 'countries': countries, 'companies': companies})

class HallForm(forms.ModelForm):
    class Meta:
        model = Hall
        fields = '__all__'
        widgets = {
            'format': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
        }


def Hall1(request):
    halls = Hall.objects.all()
    form = HallForm()

    if request.method == 'POST':
        if 'add' in request.POST:
            form = HallForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('Hall')

        elif 'edit' in request.POST:
            hall = get_object_or_404(Hall, pk=request.POST.get('Hall_number'))
            form = HallForm(request.POST, instance=hall)
            if form.is_valid():
                form.save()
                return redirect('Hall')

        elif 'delete' in request.POST:
            hall = get_object_or_404(Hall, pk=request.POST.get('Hall_number'))
            hall.delete()
            return redirect('Hall')

    return render(request, 'myapp/hall.html', {'halls': halls, 'form': form})

class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = '__all__'
        widgets = {
            'Hall_number': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
            'film': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
        }


def Session1(request):
    sessions = Session.objects.all()
    form = SessionForm()
    halls = Hall.objects.all()
    films = Film.objects.all()

    if request.method == 'POST':
        if 'add' in request.POST:
            form = SessionForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('Session')

        elif 'edit' in request.POST:
            session = get_object_or_404(Session, pk=request.POST.get('Session_ID'))
            form = SessionForm(request.POST, instance=session)
            if form.is_valid():
                form.save()
                return redirect('Session')

        elif 'delete' in request.POST:
            session = get_object_or_404(Session, pk=request.POST.get('Session_ID'))
            session.delete()
            return redirect('Session')

    return render(request, 'myapp/session.html', {'sessions': sessions.order_by('Session_ID'), 'form': form, 'halls': halls, 'films': films})

class TicketTypeForm(forms.ModelForm):
    class Meta:
        model = TicketType
        fields = '__all__'


def TicketType1(request):
    tickettypes = TicketType.objects.all()
    form = TicketTypeForm()

    if request.method == 'POST':
        post_changed = request.POST.copy()

        if 'discount' in post_changed:
            post_changed['discount'] = post_changed['discount'].replace(',', '.')

        if 'add' in post_changed:
            form = TicketTypeForm(post_changed)
            if form.is_valid():
                form.save()
                return redirect('TicketType')

        elif 'edit' in post_changed:
            tickettype = get_object_or_404(TicketType, pk=post_changed.get('ID_TicketType'))
            form = TicketTypeForm(post_changed, instance=tickettype)
            if form.is_valid():
                form.save()
                return redirect('TicketType')

        elif 'delete' in post_changed:
            tickettype = get_object_or_404(TicketType, pk=post_changed.get('ID_TicketType'))
            tickettype.delete()
            return redirect('TicketType')

    return render(request, 'myapp/tickettype.html', {'tickettypes': tickettypes, 'form': form})

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = '__all__'
        widgets = {
            'final_price': forms.HiddenInput(),
            'session_ID': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
            'type': forms.Select(attrs={'class': 'select2', 'style': 'min-width: 150px;'}),
        }

def Ticket1(request):
    tickets = Ticket.objects.all()
    form = TicketForm()
    tickettypes = TicketType.objects.all()
    sessions = Session.objects.all()

    if request.method == 'POST':
        post_changed = request.POST.copy()

        post_changed['base_price'] = post_changed['base_price'].replace(',', '.')

        from decimal import Decimal, ROUND_HALF_UP

        ticket_type_id = post_changed.get('type')

        ticket_type = TicketType.objects.get(pk=ticket_type_id)
        base_price = Decimal(post_changed.get('base_price'))
        discount = Decimal(ticket_type.discount)
        final_price = (base_price * (1 - discount / 100)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP )
        post_changed['final_price'] = str(final_price)
        post_changed['final_price'] = post_changed['final_price'].replace(',', '.')

        if 'add' in post_changed:
            form = TicketForm(post_changed)
            if form.is_valid():
                form.save()
                return redirect('Ticket')

        elif 'edit' in post_changed:
            ticket = get_object_or_404(Ticket, pk=post_changed.get('id'))
            form = TicketForm(post_changed, instance=ticket)
            if form.is_valid():
                form.save()
                return redirect('Ticket')

        elif 'delete' in post_changed:
            ticket = get_object_or_404(Ticket, pk=post_changed.get('id'))
            ticket.delete()
            return redirect('Ticket')

    return render(request, 'myapp/ticket.html', {'tickets': tickets, 'form': form , 'tickettypes': tickettypes , 'sessions': sessions})

def Report1(request):
    report_data = (
        Ticket.objects
        .annotate(session_date=ExtractYear('session_ID__datetime'))
        .values(
            'session_date',
            'session_ID__film__Film_name',
            'session_ID__film__country__Country_name'
        )
        .annotate(
            total_tickets=Count('id'),
            total_sales=Sum('final_price')
        )
        .order_by('session_date')
    )

    return render(request, 'myapp/report.html', {'report_data': report_data})

def AllTicketsInfo1(request):
    ticketsinfo = Ticket.objects.all()
    return render(request, 'myapp/allticketsinfo.html', { 'ticketsinfo' : ticketsinfo })

def TicketDetail1(request, ticket_id):
    ticket = get_object_or_404(Ticket, pk=ticket_id)

    if request.method == 'GET':
        if 'download' in request.GET:
            from django.utils.timezone import localtime
            local_dt = localtime(ticket.session_ID.datetime)
            content = (
                f"ID билета: {ticket.id}\n"
                f"Ряд: {ticket.row}\n"
                f"Место: {ticket.seat}\n"
                f"Номер билета: {ticket.number}\n"
                f"Серия билета: {ticket.series}\n"
                f"Базовая цена: {ticket.base_price}\n"
                f"Итоговая цена: {ticket.final_price}\n"
                f"ID сеанса: {ticket.session_ID}\n"
                f"Тип билета: {ticket.type}\n"
                f"Время сеанса: {local_dt.strftime('%d.%m.%Y %H:%M')}\n"
                f"Название фильма: {ticket.session_ID.film.Film_name}\n"
                f"Номер зала: {ticket.session_ID.Hall_number.Hall_number}\n"
            )
            response = HttpResponse(content, content_type='text/plain')
            response['Content-Disposition'] = f'attachment; filename=bilet_{ticket.id}.txt'
            return response

    return render(request, 'myapp/ticketinfo.html', {'ticket': ticket})