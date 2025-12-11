from django.shortcuts import render, redirect, get_object_or_404
# render → exibe um template HTML.
# redirect → redireciona o usuário para outra rota.
# get_object_or_404 → busca um objeto no banco; se não achar, mostra erro 404.

from .models import Usuario
# Importa o modelo Usuario para acessar dados do banco.

from .forms import UsuarioForm
# Importa o formulário baseado no modelo Usuario.


def registrar(request):
    # Função responsável por cadastrar novos usuários.

    if request.method == "POST":
        # Se o formulário foi enviado (método POST):

        form = UsuarioForm(request.POST)
        # Cria o formulário preenchido com os dados enviados.

        if form.is_valid():
            # Verifica se os dados enviados são válidos segundo o Django.

            form.save()
            # Salva o novo usuário no banco de dados.

            return redirect("login")
            # Após cadastrar, redireciona para a página de login.

    else:
        # Se o usuário apenas abriu a página (GET):

        form = UsuarioForm()
        # Cria um formulário vazio para exibição.

    return render(request, "registrar.html", {"form": form})
    # Exibe o template registrar.html com o formulário.


def login_view(request):
    # Função responsável por fazer o login do usuário.

    erro = None
    # Variável que guardará mensagens de erro (senha incorreta, email inexistente).

    if request.method == "POST":
        # Se o usuário clicou no botão de enviar:

        email = request.POST.get("email")
        senha = request.POST.get("senha")
        # Pega os valores enviados no formulário HTML.

        try:
            usuario = Usuario.objects.get(email=email)
            # Procura no banco um usuário com o email informado.

            if usuario.senha == senha:
                # Verifica se a senha enviada é igual à senha salva.
                # Obs: aqui a senha NÃO está criptografada.

                return render(request, "bemvindo.html", {"usuario": usuario})
                # Se tudo estiver correto, exibe a página de boas-vindas.

            else:
                erro = "Senha incorreta."
                # Caso a senha esteja errada.

        except Usuario.DoesNotExist:
            erro = "Email não encontrado."
            # Se nenhum usuário existir com aquele email.

    return render(request, "login.html", {"erro": erro})
    # Exibe o formulário de login, com erro caso exista.


def listar_usuarios(request):
    # Função que lista todos os usuários cadastrados.

    usuarios = Usuario.objects.all()
    # Busca todos os registros da tabela Usuario.

    return render(request, "listar.html", {"usuarios": usuarios})
    # Mostra a lista no template listar.html.


def editar_usuario(request, id):
    # Função que permite editar um usuário existente.

    usuario = get_object_or_404(Usuario, id=id)
    # Busca o usuário pelo ID. Se não achar, exibe página 404.

    if request.method == "POST":
        # Se o formulário de edição foi enviado:

        form = UsuarioForm(request.POST, instance=usuario)
        # Preenche o formulário com os dados enviados e associa ao usuário existente.

        if form.is_valid():
            # Se os dados forem válidos:

            form.save()
            # Atualiza o usuário no banco.

            return redirect("listar_usuario")
            # Redireciona para a página de lista de usuários.

    else:
        # Se é apenas a abertura da página (GET):

        form = UsuarioForm(instance=usuario)
        # Cria o formulário já preenchido com os dados atuais do usuário.

    return render(request, "editar.html", {"form": form, "usuario": usuario})
    # Exibe o formulário de edição no HTML.


def excluir_usuario(request, id):
    # Função para deletar um usuário.

    usuario = get_object_or_404(Usuario, id=id)
    # Busca o usuário pelo ID.

    usuario.delete()
    # Exclui o usuário do banco de dados.

    return redirect("listar_usuario")
    # Após excluir, volta para a lista de usuários.
