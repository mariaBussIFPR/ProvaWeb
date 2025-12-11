#!/usr/bin/env python
# Linha usada para indicar ao sistema operacional que este arquivo deve ser executado com Python.
# É comum em scripts executáveis no Linux/macOS.

"""Django's command-line utility for administrative tasks."""
# Comentário explicando que este arquivo é a ferramenta de linha de comando do Django.
# Ele permite rodar comandos como: runserver, migrate, createsuperuser etc.

import os
# Importa o módulo 'os', que permite interagir com configurações e variáveis do sistema.

import sys
# Importa o módulo 'sys', que dá acesso a argumentos e funções do interpretador Python.


def main():
    """Run administrative tasks."""
    # Função principal que inicializa os comandos do Django.

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ProvaCadastro.settings')
    # Define a variável de ambiente DJANGO_SETTINGS_MODULE.
    # Ela informa ao Django qual arquivo de configurações usar (settings.py do projeto ProvaCadastro).

    try:
        from django.core.management import execute_from_command_line
        # Importa a função que permite executar comandos do Django via terminal.
        # Exemplo: python manage.py runserver → internamente usa essa função.

    except ImportError as exc:
        # Se der erro ao importar, significa que o Django não está instalado corretamente.

        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
        # Mensagem de erro explicando o motivo mais provável:
        # Django não instalado ou ambiente virtual não ativado.

    execute_from_command_line(sys.argv)
    # Executa o comando digitado no terminal.
    # sys.argv contém o comando escrito, exemplo:
    # ["manage.py", "runserver"]


if __name__ == '__main__':
    # Verifica se o arquivo está sendo executado diretamente
    # (e não importado por outro arquivo).

    main()
    # Chama a função principal para rodar os comandos.

