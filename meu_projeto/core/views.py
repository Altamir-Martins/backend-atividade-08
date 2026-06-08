"""
Projeto: Atividade 8 - Hello World Django
Autor: Altamir Martins
"""
from django.http import HttpResponse


def exibir_hello_world(requisicao_http):
    return HttpResponse('Hello World!')
