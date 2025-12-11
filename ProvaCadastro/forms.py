from django import forms
# Importa o módulo de formulários do Django, usado para criar formulários de entrada de dados.

from .models import Usuario
# Importa o modelo 'Usuario' do arquivo models.py da mesma aplicação.
# Esse modelo será usado para criar o formulário baseado no banco de dados.


class UsuarioForm(forms.ModelForm):
    # Cria um formulário baseado no modelo (ModelForm),
    # ou seja, os campos são criados automaticamente com base no modelo Usuario.

    senha = forms.CharField(widget=forms.PasswordInput)
    # Cria manualmente o campo "senha" no formulário.
    # widget=forms.PasswordInput faz com que o campo apareça como **** no HTML (campo de senha).

    class Meta:
        # Classe interna usada para configurar o ModelForm.

        model = Usuario
        # Indica qual modelo o formulário vai representar: o modelo Usuario.

        fields = ['nome', 'email', 'senha']
        # Lista os campos do modelo que irão aparecer no formulário.
        # Somente nome, email e senha serão exibidos para o usuário preencher.

