# Sobre o projeto:
# Este projeto foi desenvolvido para ajudar programadores em formação a manterem uma rotina de estudos constante e prática.
# O sistema oferece perguntas e desafios diários, que são renovados todos os dias para estimular o aprendizado contínuo.
# Há também um sistema de pontuação e ranking para incentivar uma competição saudável entre os usuários.

# Importação de bibliotecas
import json
import sys
import os

# Arquivos que armazenam dados
ARQUIVOUSER = "users.json"
ARQUIVOPERGUNTAS = "perguntas.json"

# Usuário administrador padrão
ADMIN_SEED = {
    "nome": "Administrador",
    "email": "admin@admin",
    "password": "123",
    "state": "admin",
    "pontos": 0,
    "respondeuHoje": False
}