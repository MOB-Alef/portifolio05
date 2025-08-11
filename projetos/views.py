from django.shortcuts import render
from datetime import datetime

def home(request):
    contexto = {
        'ano_atual': datetime.now().year,
    }
    return render(request, 'projetos/home.html', contexto)
