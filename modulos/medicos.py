
# ==========================================
# CLINICA VIDA+
# MODULO DE GERENCIAMENTO DE MEDICOS
# ==========================================

from banco import (
    cadastrar_medico,
    listar_medicos
)


# ==========================================
# CADASTRAR MEDICO
# ==========================================

def cadastrar_medico_menu():

    print("\n===== CADASTRO DE MEDICO =====")

    nome = input("Nome do medico: ").strip()

    if not nome:
        print("Nome obrigatorio!")
        return

    especialidade = input("Especialidade: ").strip()

    if not especialidade:
        print("Especialidade obrigatoria!")
        return

    crm = input("CRM: ").strip()

    if not crm:
        print("CRM obrigatorio!")
        return

    telefone = input("Telefone: ").strip()

    if not telefone:
        print("Telefone obrigatorio!")
        return

    try:
        cadastrar_medico(nome, especialidade, crm, telefone)
        print("\nMedico cadastrado com sucesso!")

    except Exception as erro:
        print("Nao foi possivel cadastrar:", erro)


# ==========================================
# LISTAR MEDICOS
# ==========================================

def listar_medicos_menu():

    print("\n===== LISTA DE MEDICOS =====")

    medicos = listar_medicos()

    if not medicos:
        print("Nenhum medico cadastrado.")
        return

    for medico in medicos:

        print("\n-------------------------")
        print("ID:", medico[0])
        print("Nome:", medico[1])
        print("Especialidade:", medico[2])
        print("CRM:", medico[3])
        print("Telefone:", medico[4])
