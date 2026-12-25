# ==========================================
# CLINICA VIDA+
# SISTEMA DE GERENCIAMENTO DE PACIENTES
# FABIO LUIZ DOS SANTOS WEBER
# ==========================================

from banco import (
    criar_tabelas,
    contar_pacientes,
    cadastrar_paciente as salvar_paciente,
    listar_pacientes as listar_do_banco,
    buscar_paciente,
    excluir_paciente as excluir_do_banco,
    atualizar_paciente
)

criar_tabelas()

# ==========================================
# FUNCAO PARA CADASTRAR PACIENTES
# ==========================================

def cadastrar_paciente():

    print("\n===== CADASTRO DE PACIENTE =====")

    nome = input("Digite o nome do paciente: ").strip()

    if nome == "":
        print("Erro: o nome nao pode ficar vazio!")
        return

    try:
        idade = int(input("Digite a idade: "))

        if idade < 0 or idade > 120:
            print("Erro: informe uma idade valida!")
            return

    except ValueError:
        print("Erro: a idade deve ser um numero inteiro!")
        return

    telefone = input("Digite o telefone: ").strip()

    if telefone == "":
        print("Erro: o telefone nao pode ficar vazio!")
        return

    salvar_paciente(nome, idade, telefone)

# ==========================================
# FUNCAO PARA LISTAR PACIENTES
# ==========================================

def listar_pacientes():

    print("\n===== LISTA DE PACIENTES =====")

    listar_do_banco()

# ==========================================
# FUNCAO PARA BUSCAR PACIENTES
# ==========================================

def buscar_paciente_menu():

    print("\n===== BUSCAR PACIENTE =====")

    nome = input("Digite o nome para pesquisar: ").strip()

    if nome == "":
        print("Digite um nome para pesquisar.")
        return

    pacientes = buscar_paciente(nome)

    if not pacientes:
        print("Nenhum paciente encontrado.")
        return

    for paciente in pacientes:

        print("\n================================")
        print(f"ID: {paciente[0]}")
        print(f"Nome: {paciente[1]}")
        print(f"Idade: {paciente[2]}")
        print(f"Telefone: {paciente[3]}")
        print("================================")

# ==========================================
# FUNCAO PARA MOSTRAR ESTATISTICAS
# ==========================================

def mostrar_estatisticas():

    print("\n===== ESTATISTICAS DOS PACIENTES =====")

    total = contar_pacientes()

    if total == 0:
        print("Nenhum paciente cadastrado.")
        return

    pacientes = buscar_paciente("%")

    idades = [paciente[2] for paciente in pacientes]

    media = sum(idades) / len(idades)

    mais_novo = min(pacientes, key=lambda paciente: paciente[2])

    mais_velho = max(pacientes, key=lambda paciente: paciente[2])

    print(f"\nTotal de pacientes: {total}")

    print(f"Media de idade: {media:.1f} anos")

    print("\nPaciente mais novo:")
    print(f"Nome: {mais_novo[1]}")
    print(f"Idade: {mais_novo[2]} anos")

    print("\nPaciente mais velho:")
    print(f"Nome: {mais_velho[1]}")
    print(f"Idade: {mais_velho[2]} anos")

# ==========================================
# FUNCAO PARA EXCLUIR PACIENTES
# ==========================================

def excluir_paciente_menu():

    print("\n===== EXCLUIR PACIENTE =====")

    try:
        id_paciente = int(input("Digite o ID do paciente: "))

        if id_paciente <= 0:
            print("Erro: informe um ID valido!")
            return

    except ValueError:
        print("Erro: digite um ID valido!")
        return

    confirmacao = input(
        "Tem certeza que deseja excluir? (S/N): "
    ).strip().upper()

    if confirmacao == "S":

        excluir_do_banco(id_paciente)

    else:

        print("Exclusao cancelada!")

# ==========================================
# FUNCAO PARA ATUALIZAR CADASTRO
# ==========================================

def atualizar_paciente_menu():

    print("\n===== ATUALIZAR PACIENTE =====")

    try:
        id_paciente = int(input("Digite o ID do paciente: "))

        if id_paciente <= 0:
            print("ID invalido!")
            return

    except ValueError:
        print("Digite um ID valido!")
        return

    pacientes = buscar_paciente("%")

    paciente_encontrado = None

    for paciente in pacientes:

        if paciente[0] == id_paciente:
            paciente_encontrado = paciente
            break

    if paciente_encontrado is None:
        print("Paciente nao encontrado!")
        return

    print("\nDados atuais:")
    print("Nome:", paciente_encontrado[1])
    print("Idade:", paciente_encontrado[2])
    print("Telefone:", paciente_encontrado[3])

    nome = input("\nNovo nome: ").strip()

    if nome == "":
        print("Nome nao pode ficar vazio!")
        return

    try:
        idade = int(input("Nova idade: "))

        if idade < 0 or idade > 120:
            print("Idade invalida!")
            return

    except ValueError:
        print("Digite uma idade valida!")
        return

    telefone = input("Novo telefone: ").strip()

    if telefone == "":
        print("Telefone nao pode ficar vazio!")
        return

    atualizar_paciente(id_paciente, nome, idade, telefone)

# ==========================================
# MENU PRINCIPAL
# ==========================================

while True:

    print("\n================================")
    print("          CLINICA VIDA+")
    print("================================")
    print("1 - Cadastrar paciente")
    print("2 - Listar pacientes")
    print("3 - Buscar paciente")
    print("4 - Mostrar estatisticas")
    print("5 - Contar pacientes")
    print("6 - Excluir paciente")
    print("7 - Atualizar paciente")
    print("8 - Sair")
    print("================================")

    opcao = input("Escolha uma opcao: ").strip()

    if opcao == "1":

        cadastrar_paciente()

    elif opcao == "2":

        listar_pacientes()

    elif opcao == "3":

        buscar_paciente_menu()

    elif opcao == "4":

        mostrar_estatisticas()

    elif opcao == "5":

        total = contar_pacientes()
        print(f"\nTotal de pacientes cadastrados: {total}")

    elif opcao == "6":

        excluir_paciente_menu()

    elif opcao == "7":

        atualizar_paciente_menu()

    elif opcao == "8":

        print("\nSistema encerrado. Obrigado!")
        break

    else:

        print("\nOpcao invalida! Escolha de 1 a 8.")


