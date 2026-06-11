from django.shortcuts import render
from datetime import date

def home(request):
    return render(request, 'website/home.html', contexto_base())


def carta1(request):
    return render(request, 'website/carta1.html', contexto_base())

def carta2(request):
    return render(request, 'website/carta2.html', contexto_base())

def carta3(request):
    return render(request, 'website/carta3.html', contexto_base())

def carta4(request):
    return render(request, 'website/carta4.html', contexto_base())

def carta5(request):
    return render(request, 'website/carta5.html', contexto_base())

def carta6(request):
    return render(request, 'website/carta6.html', contexto_base())

def libro(request):
    return render(request, 'website/libro.html', contexto_base())

def dias_proyecto():

    inicio = date(2026, 6, 10)

    hoy = date.today()

    return (hoy - inicio).days

def contexto_base():

    dias = dias_proyecto()

    if dias == 0:

        mensaje = "🌙 Hoy comenzó esta historia."

    elif dias == 1:

        mensaje = "🌙 Este lugar comenzó hace 1 día."

    else:

        mensaje = f"🌙 Este lugar comenzó hace {dias} días."

    return {
        'dias': dias,
        'mensaje_proyecto': mensaje
    }