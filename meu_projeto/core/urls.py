"""
Projeto: Atividade 8 - Hello World Django
Autor: Altamir Martins
"""
from django.urls import path

from .views import exibir_hello_world

urlpatterns = [
    path('', exibir_hello_world, name='exibir_hello_world'),
]
