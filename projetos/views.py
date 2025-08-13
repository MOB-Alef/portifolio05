from django.shortcuts import render, get_object_or_404, redirect
from datetime import datetime
from .models import Projeto, Comentario
from .forms import ComentarioForm, ProjetoForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home(request):
    contexto = {'ano_atual': datetime.now().year}
    return render(request, 'projetos/home.html', contexto)

def lista_projetos(request):
    projetos = Projeto.objects.all()
    return render(request, 'projetos/lista_projetos.html', {'projetos': projetos})

def detalhe(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk)
    comentarios = projeto.comentarios.all().order_by('-criado_em')

    form = None
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = ComentarioForm(request.POST)
            if form.is_valid():
                comentario = form.save(commit=False)
                comentario.autor = request.user
                comentario.projeto = projeto
                comentario.save()
                return redirect('detalhe', pk=pk)
        else:
            form = ComentarioForm()

    return render(request, 'projetos/detalhe.html', {
        'projeto': projeto,
        'comentarios': comentarios,
        'form': form
    })

@login_required
def novo_projeto(request):
    if request.method == 'POST':
        form = ProjetoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_projetos')
    else:
        form = ProjetoForm()
    return render(request, 'projetos/novo_projeto.html', {'form': form})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # loga o usuário automaticamente
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'projetos/signup.html', {'form': form})