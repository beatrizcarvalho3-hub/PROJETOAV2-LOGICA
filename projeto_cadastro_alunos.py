

alunos = [
    {"matricula": "1001", "nome": "Ana Souza", "turma": "1A", "media": 8.5},
    {"matricula": "1002", "nome": "Bruno Lima", "turma": "1A", "media": 7.0},
    {"matricula": "1003", "nome": "Carla Santos", "turma": "1B", "media": 9.2}
]


def exibir_menu():
    """Mostra as opções disponíveis no sistema."""
    print("\n========== SISTEMA DE CADASTRO DE ALUNOS ==========")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Remover aluno")
    print("5 - Sair")
    print("===================================================")


def cadastrar(lista):
    """Recebe os dados e adiciona um novo aluno à lista."""
    print("\n--- CADASTRAR ALUNO ---")

    matricula = input("Digite a matrícula: ").strip()

    if matricula == "":
        print("A matrícula não pode ficar vazia.")
        return

   
    for aluno in lista:
        if aluno["matricula"] == matricula:
            print("Já existe um aluno com essa matrícula.")
            return

    nome = input("Digite o nome: ").strip()
    if nome == "":
        print("O nome não pode ficar vazio.")
        return

    turma = input("Digite a turma: ").strip()
    if turma == "":
        print("A turma não pode ficar vazia.")
        return

    # Valida a média para aceitar somente números entre 0 e 10.
    try:
        media = float(input("Digite a média (0 a 10): ").replace(",", "."))
        if media < 0 or media > 10:
            print("A média deve estar entre 0 e 10.")
            return
    except ValueError:
        print("Valor inválido. Digite a média usando números.")
        return

    novo_aluno = {
        "matricula": matricula,
        "nome": nome,
        "turma": turma,
        "media": media
    }

    lista.append(novo_aluno)
    print("Aluno cadastrado com sucesso!")


def listar(lista):
    """Exibe todos os alunos de maneira organizada."""
    print("\n--- LISTA DE ALUNOS ---")

    if len(lista) == 0:
        print("Não há alunos cadastrados.")
        return

    for aluno in lista:
        print("-----------------------------------")
        print("Matrícula:", aluno["matricula"])
        print("Nome:", aluno["nome"])
        print("Turma:", aluno["turma"])
        print("Média:", aluno["media"])
    print("-----------------------------------")


def buscar(lista):
    """Realiza uma busca sequencial por matrícula ou nome."""
    print("\n--- BUSCAR ALUNO ---")
    termo = input("Digite a matrícula ou o nome do aluno: ").strip().lower()

    if termo == "":
        print("Digite algo para realizar a busca.")
        return

    encontrado = False
    comparacoes = 0

    for aluno in lista:
        comparacoes += 1

        if aluno["matricula"].lower() == termo or aluno["nome"].lower() == termo:
            print("\nAluno encontrado!")
            print("Matrícula:", aluno["matricula"])
            print("Nome:", aluno["nome"])
            print("Turma:", aluno["turma"])
            print("Média:", aluno["media"])
            encontrado = True
            break

    if encontrado == False:
        print("Aluno não encontrado.")

    print("Comparações realizadas:", comparacoes)


def remover(lista):
    """Localiza um aluno pela matrícula e remove seu registro."""
    print("\n--- REMOVER ALUNO ---")

    if len(lista) == 0:
        print("Não há alunos para remover.")
        return

    matricula = input("Digite a matrícula do aluno que deseja remover: ").strip()

   
    indice = -1

    for i in range(len(lista)):
        if lista[i]["matricula"] == matricula:
            indice = i
            break

    if indice != -1:
        aluno_removido = lista.pop(indice)
        print("Aluno removido:", aluno_removido["nome"])
    else:
        print("Não existe aluno com essa matrícula.")



while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar(alunos)
    elif opcao == "2":
        listar(alunos)
    elif opcao == "3":
        buscar(alunos)
    elif opcao == "4":
        remover(alunos)
    elif opcao == "5":
        print("Sistema encerrado. Até mais!")
        break
    else:
        print("Opção inválida. Escolha uma opção de 1 a 5.")
