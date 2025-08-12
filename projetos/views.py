from django.shortcuts import render
from datetime import datetime

def home(request):
    contexto = {
        'ano_atual': datetime.now().year,
    }
    return render(request, 'projetos/home.html', contexto)
def lista_projetos(request):
    projetos = [
        {"titulo": "Projeto 1", "descricao": "Descrição do projeto 1..."},
        {"titulo": "Projeto 2", "descricao": "Descrição do projeto 2..."},
        {"titulo": "Projeto 3", "descricao": "Descrição do projeto 3..."},
        {"titulo": "Projeto 4", "descricao": "Descrição do projeto 4..."},
    ]
    return render(request, 'projetos.html', {"projetos": projetos})