from django.db import models
# Importa o módulo de modelos do Django.
# Ele fornece todas as classes necessárias para criar tabelas no banco de dados.

import hashlib
# Importa a biblioteca hashlib.
# Geralmente usada para criptografar/hash de senhas, mas aqui não está sendo usada no código atual.


class Usuario(models.Model):
    # Define uma classe de modelo chamada "Usuario".
    # Cada atributo dentro da classe será uma coluna da tabela no banco de dados.

    nome = models.CharField(max_length=150)
    # Campo de texto (string) com limite máximo de 150 caracteres.
    # Armazena o nome do usuário.

    email = models.EmailField(unique=True)
    # Campo específico para e-mails, com validação automática.
    # unique=True significa que dois usuários não podem ter o mesmo e-mail no banco.

    senha = models.CharField(max_length=255)
    # Campo de texto para armazenar a senha do usuário.
    # max_length=255 é usado normalmente para guardar senhas criptografadas (hash).

    def __str__(self):
        # Método que define o que será exibido quando o objeto for mostrado como texto.
        # Exemplo: no Django Admin, listas, logs etc.

        return self.nome
        # Retorna o nome do usuário ao representar o objeto como string.

