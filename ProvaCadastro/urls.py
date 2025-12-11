"""
URL configuration for ProvaCadastro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# from django.contrib import admin
from django.urls import path
# Importa a função 'path', usada para criar rotas/URLs no Django.

from . import views
# Importa o arquivo 'views.py' da mesma pasta, onde estão as funções que serão chamadas pelas URLs.


urlpatterns = [
    # Lista onde todas as rotas do aplicativo são definidas.

    path("", views.login_view),
    # Rota principal ("/"). Quando o usuário acessa o site sem nada depois da barra,
    # ele é enviado para a função 'login_view'. Não possui nome.

    path("registrar/", views.registrar, name="registrar"),
    # Rota "/registrar/". Chama a função 'registrar' que provavelmente cria um novo usuário.
    # 'name="registrar"' permite chamar essa rota pelo nome no Django.

    path("login/", views.login_view, name="login"),
    # Rota "/login/". Também chama a função 'login_view'.
    # Tem nome "login" para ser usada em redirecionamentos e templates.

    path("usuarios/", views.listar_usuarios, name="usuarios"),
    # Rota "/usuarios/". Chama a função que lista todos os usuários cadastrados.
    # Nome "usuarios" para facilitar chamadas no template.

    path("listar/", views.listar_usuarios, name="listar_usuario"),
    # Outra rota que leva para a mesma função 'listar_usuarios'.
    # Serve como caminho alternativo, mas com nome diferente: "listar_usuario".

    path("editar/<int:id>/", views.editar_usuario, name="editar_usuario"),
    # Rota dinâmica para editar um usuário específico.
    # "<int:id>" captura um número colocado na URL e envia para a função como parâmetro 'id'.
    # Ex: "/editar/5/" vai editar o usuário com id 5.

    path("excluir/<int:id>/", views.excluir_usuario, name="excluir_usuario"),
    # Rota dinâmica para excluir um usuário específico.
    # Também recebe o 'id' pela URL. Ex: "/excluir/3/" exclui o usuário 3.

]
# Fim da lista de URLs.
