from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('projetos/', views.lista_projetos, name='lista_projetos'),
    path('projetos/novo/', views.novo_projeto, name='novo_projeto'),
    path('projetos/<int:pk>/', views.detalhe, name='detalhe'),
    path('signup/', views.signup, name='signup'),
]
