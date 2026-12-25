
# ==========================================
# CLINICA VIDA+
# MODULO DE GERENCIAMENTO DE PACIENTES
# ==========================================

from banco import (
    cadastrar_paciente as salvar_paciente,
    listar_pacientes,
    buscar_paciente,
    telefone_cadastrado
)


def cadastrar_paciente():

    print("\n===== CADASTRO DE PACIENTE =====")

    nome = input("Nome do paciente: ").strip()

    if not nome or not any(letra.isalpha() for letra in nome):
        print("Informe um nome valido!")
        return

    try:
        idade = int(input("Idade: "))
        if idade < 0 or idade > 120:
            print("Idade invalida!")
            return
    except ValueError:
        print("Digite uma idade valida!")
        return

    telefone = input("Telefone: ").strip()

    if not telefone:
        print("Telefone obrigatorio!")
        return

    if telefone_cadastrado(telefone):
        print("Telefone ja cadastrado!")
        return

    try:
        salvar_paciente(nome, idade, telefone)
        print("Paciente cadastrado com sucesso!")
    except Exception as erro:
        print("Erro ao cadastrar paciente:", erro)


def listar_pacientes_menu():

    print("\n===== LISTA DE PACIENTES =====")

    pacientes = listar_pacientes()

    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    for paciente in pacientes:
        print("\n-------------------------")
        print("ID:", paciente[0])
        print("Nome:", paciente[1])
        print("Idade:", paciente[2])
        print("Telefone:", paciente[3])


def buscar_paciente_menu():

    print("\n===== BUSCAR PACIENTE =====")

    nome = input("Digite o nome do paciente: ").strip()

    if not nome:
        print("Digite um nome!")
        return

    pacientes = buscar_paciente(nome)

    if not pacientes:
        print("Paciente nao encontrado.")
        return

    for paciente in pacientes:
        print("\n-------------------------")
        print("ID:", paciente[0])
        print("Nome:", paciente[1])
        print("Idade:", paciente[2])
        print("Telefone:", paciente[3])
