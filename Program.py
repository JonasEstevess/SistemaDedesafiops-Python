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

# Função principal do sistema
def main():
    print("Seja Bem-Vindo!")
    carregarArquivos()  # Garante que os arquivos existam antes de iniciar
    while True:
        option = auth()  # Exibe menu inicial (login/cadastro)
        redirect(option)  # Redireciona conforme a escolha
    

# Criação e validação dos arquivos iniciais
def carregarArquivos():
    # Cria o arquivo de usuários e adiciona o admin padrão, se não existir
    if not os.path.exists(ARQUIVOUSER):
        with open(ARQUIVOUSER, "w", encoding="utf-8") as f:
            json.dump([ADMIN_SEED], f, indent=4, ensure_ascii=False)
    else:
        # Garante que o arquivo de usuários esteja em formato correto
        try:
            with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
                users = json.load(f)
            if not isinstance(users, list) or len(users) == 0:
                raise ValueError
        except (json.JSONDecodeError, ValueError):
            with open(ARQUIVOUSER, "w", encoding="utf-8") as f:
                json.dump([ADMIN_SEED], f, indent=4, ensure_ascii=False)

    # Cria o arquivo de perguntas se ele não existir
    if not os.path.exists(ARQUIVOPERGUNTAS):
        with open(ARQUIVOPERGUNTAS, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4, ensure_ascii=False)


# Menu inicial - autenticação
def auth():
    print("\n--- MENU INICIAL ---")
    print("1 - Cadastrar")
    print("2 - Logar")
    print("3 - Sair")
    while True:
        try:
            res = int(input("Digite aqui: "))
            if res in [1, 2, 3]:
                return res
            else:
                print("Opção inválida.")
        except ValueError:
            print("Digite um número válido.")


# Redireciona para a função correta
def redirect(option):
    if option == 1:
        cadastrarUser()
    elif option == 2:
        logarUser()
    elif option == 3:
        sys.exit()


# Cadastro de novo usuário
def cadastrarUser():
    print("\n--- CADASTRO ---")
    nome = input("Nome: ").strip()
    email = input("Email: ").strip().lower()
    senha = input("Senha: ").strip()

    # Validação básica de e-mail
    if "@" not in email or "." not in email:
        print("Email inválido.")
        return

    # Carrega usuários existentes
    with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
        users = json.load(f)

    # Impede cadastro duplicado
    for u in users:
        if u["email"] == email:
            print("Email já cadastrado.")
            return

    # Estrutura do novo usuário comum
    novoUser = {
        "nome": nome,
        "email": email,
        "password": senha,
        "state": "user",
        "pontos": 0,
        "respondeuHoje": False
    }

    users.append(novoUser)
    with open(ARQUIVOUSER, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

    print("Usuário cadastrado com sucesso.")


# Login de usuário
def logarUser():
    print("\n--- LOGIN ---")
    email = input("Email: ").strip().lower()
    senha = input("Senha: ").strip()

    with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
        users = json.load(f)

    # Verifica se o e-mail e senha batem
    for u in users:
        if u["email"] == email and u["password"] == senha:
            print(f"\nBem-vindo, {u['nome']} ({u['state']})")
            # Direciona conforme o tipo de conta
            if u["state"] == "admin":
                menuAdmin(u)
            else:
                menuUser(u)
            return
    print("Email ou senha incorretos.")


# Menu do usuário comum
def menuUser(user):
    while True:
        print(f"\n--- MENU USER ({user['nome']}) ---")
        print("1 - Responder perguntas do dia")
        print("2 - Ver pontuação")
        print("3 - Alterar email/senha")
        print("4 - Ranking de usuários")
        print("5 - Voltar")

        try:
            opc = int(input("Opção: "))
            if opc == 1:
                responderPerguntas(user)
            elif opc == 2:
                print(f"Sua pontuação: {user['pontos']}")
            elif opc == 3:
                alterarUser(user)
            elif opc == 4:
                ranking()
            elif opc == 5:
                return
            else:
                print("Opção inválida.")
        except ValueError:
            print("Digite um número válido.")


# Menu do administrador
def menuAdmin(user):
    while True:
        print(f"\n--- MENU ADMIN ({user['nome']}) ---")
        print("1 - Adicionar pergunta")
        print("2 - Deletar pergunta")
        print("3 - Ver perguntas")
        print("4 - Adicionar admin")
        print("5 - Resetar dia (limpar perguntas)")
        print("6 - Voltar")

        try:
            opc = int(input("Opção: "))
            if opc == 1:
                adicionarPergunta()
            elif opc == 2:
                deletarPergunta()
            elif opc == 3:
                verPerguntas()
            elif opc == 4:
                adicionarAdmin()
            elif opc == 5:
                resetarDia()
            elif opc == 6:
                return
            else:
                print("Opção inválida.")
        except ValueError:
            print("Digite um número válido.")


# --- Funções do administrador ---

# Adiciona uma nova pergunta ao questionário
def adicionarPergunta():
    print("\n--- ADICIONAR PERGUNTA ---")
    texto = input("Pergunta: ")
    alternativas = {}
    for letra in ["a", "b", "c", "d"]:
        alternativas[letra] = input(f"Alternativa {letra}: ")
    correta = input("Alternativa correta (a/b/c/d): ").lower()
    explicacao = input("Explanação da resposta: ")

    with open(ARQUIVOPERGUNTAS, "r", encoding="utf-8") as f:
        perguntas = json.load(f)

    perguntas.append({
        "pergunta": texto,
        "alternativas": alternativas,
        "correta": correta,
        "explicacao": explicacao
    })

    with open(ARQUIVOPERGUNTAS, "w", encoding="utf-8") as f:
        json.dump(perguntas, f, indent=4, ensure_ascii=False)

    print("Pergunta adicionada com sucesso.")


# Remove uma pergunta do questionário
def deletarPergunta():
    with open(ARQUIVOPERGUNTAS, "r", encoding="utf-8") as f:
        perguntas = json.load(f)

    if not perguntas:
        print("Nenhuma pergunta cadastrada.")
        return

    # Lista perguntas numeradas
    for i, p in enumerate(perguntas):
        print(f"{i+1} - {p['pergunta']}")

    try:
        escolha = int(input("Número da pergunta a deletar: ")) - 1
        if 0 <= escolha < len(perguntas):
            del perguntas[escolha]
            with open(ARQUIVOPERGUNTAS, "w", encoding="utf-8") as f:
                json.dump(perguntas, f, indent=4, ensure_ascii=False)
            print("Pergunta deletada.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")


# Exibe todas as perguntas cadastradas
def verPerguntas():
    with open(ARQUIVOPERGUNTAS, "r", encoding="utf-8") as f:
        perguntas = json.load(f)

    if not perguntas:
        print("Nenhuma pergunta encontrada.")
        return

    for i, p in enumerate(perguntas, start=1):
        print(f"\n{i}. {p['pergunta']}")
        for k, v in p["alternativas"].items():
            print(f"   {k}) {v}")
        print(f"   Resposta correta: {p['correta']}")
        print(f"   Explicação: {p['explicacao']}")


# Adiciona outro administrador
def adicionarAdmin():
    print("\n--- ADICIONAR ADMIN ---")
    nome = input("Nome: ").strip()
    email = input("Email: ").strip().lower()
    senha = input("Senha: ").strip()

    if "@" not in email or "." not in email:
        print("Email inválido.")
        return

    with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
        users = json.load(f)

    # Impede duplicação de administradores
    for u in users:
        if u["email"] == email:
            print("Email já cadastrado.")
            return

    novoAdmin = {
        "nome": nome,
        "email": email,
        "password": senha,
        "state": "admin",
        "pontos": 0,
        "respondeuHoje": False
    }

    users.append(novoAdmin)
    with open(ARQUIVOUSER, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

    print("Admin adicionado com sucesso.")


# Apaga todas as perguntas do dia
def resetarDia():
    with open(ARQUIVOPERGUNTAS, "w", encoding="utf-8") as f:
        json.dump([], f, indent=4, ensure_ascii=False)
    print("Dia resetado: perguntas apagadas.")


# --- Funções do usuário comum ---

# Usuário responde as perguntas do dia
def responderPerguntas(user):
    with open(ARQUIVOPERGUNTAS, "r", encoding="utf-8") as f:
        perguntas = json.load(f)

    if not perguntas:
        print("Não há perguntas disponíveis hoje.")
        return

    if user["respondeuHoje"]:
        print("Você já respondeu hoje.")
        return

    acertos = 0
    for p in perguntas:
        print(f"\n{p['pergunta']}")
        for k, v in p["alternativas"].items():
            print(f" {k}) {v}")
        resposta = input("Sua resposta: ").lower()
        if resposta == p["correta"]:
            print("Correto!")
            acertos += 1
        else:
            print(f"Errado! {p['explicacao']}")

    # Cada acerto vale 10 pontos
    user["pontos"] += acertos * 10
    user["respondeuHoje"] = True

    # Atualiza o arquivo de usuários com nova pontuação
    with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
        users = json.load(f)
    for u in users:
        if u["email"] == user["email"]:
            u.update(user)
    with open(ARQUIVOUSER, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

    print(f"\nVocê acertou {acertos} pergunta(s). Total de pontos: {user['pontos']}.")


# Permite alterar email ou senha
def alterarUser(user):
    print("\n--- ALTERAR DADOS ---")
    novo_email = input("Novo email (ou Enter para manter): ").strip().lower()
    nova_senha = input("Nova senha (ou Enter para manter): ").strip()

    if novo_email:
        if "@" not in novo_email or "." not in novo_email:
            print("Email inválido.")
            return
        with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
            users = json.load(f)
        for u in users:
            if u["email"] == novo_email and u["email"] != user["email"]:
                print("Email já em uso.")
            return
        user["email"] = novo_email

    if nova_senha:
        user["password"] = nova_senha

    # Atualiza dados no arquivo
    with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
        users = json.load(f)
    for u in users:
        if u["email"] == user["email"]:
            u.update(user)
    with open(ARQUIVOUSER, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

    print("Dados atualizados com sucesso.")


# Exibe o ranking dos usuários
def ranking():
    with open(ARQUIVOUSER, "r", encoding="utf-8") as f:
        users = json.load(f)

    # Ordena por pontuação (maior primeiro)
    ranking = sorted(
        [u for u in users if u["state"] == "user"],
        key=lambda x: x["pontos"],
        reverse=True
    )

    print("\n--- RANKING ---")
    for i, u in enumerate(ranking, start=1):
        print(f"{i}. {u['nome']} - {u['pontos']} pontos")


# Execução principal
if __name__ == "__main__":
    main()
