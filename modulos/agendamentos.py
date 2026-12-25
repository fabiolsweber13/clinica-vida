# ==========================================
# CLINICA VIDA+
# MODULO DE AGENDAMENTOS
# ==========================================

from datetime import datetime

from banco import (
    cadastrar_agendamento,
    verificar_disponibilidade_medico,
    listar_agendamentos,
    cancelar_agendamento,
    listar_pacientes,
    listar_medicos
)


# ==========================================
# AGENDAR CONSULTA
# ==========================================

def agendar_consulta_menu():

    print("\n===== AGENDAMENTO DE CONSULTA =====")

    pacientes = listar_pacientes()

    if not pacientes:
        print("Nao existem pacientes cadastrados.")
        return

    print("\nPACIENTES DISPONIVEIS:")

    for paciente in pacientes:
        print(f"ID: {paciente[0]} - Nome: {paciente[1]}")

    medicos = listar_medicos()

    if not medicos:
        print("Nao existem medicos cadastrados.")
        return

    print("\nMEDICOS DISPONIVEIS:")

    for medico in medicos:
        print(f"ID: {medico[0]} - Nome: {medico[1]}")

    try:
        paciente_id = int(input("\nDigite o ID do paciente: "))

        if not any(p[0] == paciente_id for p in pacientes):
            print("Paciente nao encontrado!")
            return

        medico_id = int(input("Digite o ID do medico: "))

        if not any(m[0] == medico_id for m in medicos):
            print("Medico nao encontrado!")
            return

        data = input("Data da consulta (AAAA-MM-DD): ").strip()

        try:
            datetime.strptime(data, "%Y-%m-%d")
        except ValueError:
            print("Data invalida! Use AAAA-MM-DD.")
            return

        horario = input("Horario da consulta (HH:MM): ").strip()

        try:
            datetime.strptime(horario, "%H:%M")
        except ValueError:
            print("Horario invalido! Use HH:MM.")
            return

        disponivel = verificar_disponibilidade_medico(
            medico_id, data, horario, paciente_id
        )

        if not disponivel:
            print("\nMedico ou paciente ja possui consulta nesse horario!")
            return

        cadastrar_agendamento(
            paciente_id,
            medico_id,
            data,
            horario
        )

        print("\nConsulta agendada com sucesso!")

    except ValueError as erro:
        print("Erro:", erro)

    except Exception as erro:
        print("Nao foi possivel agendar:", erro)


# ==========================================
# CANCELAR CONSULTA
# ==========================================

def cancelar_consulta_menu():

    print("\n===== CANCELAMENTO DE CONSULTA =====")

    agendamentos = listar_agendamentos()

    if not agendamentos:
        print("Nenhuma consulta cadastrada.")
        return

    consultas_ativas = [
        consulta for consulta in agendamentos
        if consulta[6] == "Agendada"
    ]

    if not consultas_ativas:
        print("Nao existem consultas agendadas.")
        return

    print("\nCONSULTAS AGENDADAS:")

    for consulta in consultas_ativas:

        print("\n-------------------------")
        print("ID:", consulta[0])
        print("Paciente:", consulta[1])
        print("Medico:", consulta[2])
        print("Especialidade:", consulta[3])
        print("Data:", consulta[4])
        print("Horario:", consulta[5])
        print("Status:", consulta[6])

    try:
        id_consulta = int(input("\nDigite o ID da consulta: "))

        confirmacao = input(
            "Confirma o cancelamento? (S/N): "
        ).strip().upper()

        if confirmacao != "S":
            print("Cancelamento nao realizado.")
            return

        resultado = cancelar_agendamento(id_consulta)

        if resultado:
            print("\nConsulta cancelada com sucesso!")
        else:
            print("\nConsulta nao encontrada ou ja cancelada.")

    except ValueError:
        print("Digite um ID numerico valido.")


# ==========================================
# HISTORICO DE CONSULTAS
# ==========================================

def listar_historico_consultas():

    print("\n===== HISTORICO DE CONSULTAS =====")

    agendamentos = listar_agendamentos()

    if not agendamentos:
        print("Nenhuma consulta cadastrada.")
        return

    for consulta in agendamentos:

        print("\n-------------------------")
        print("ID:", consulta[0])
        print("Paciente:", consulta[1])
        print("Medico:", consulta[2])
        print("Especialidade:", consulta[3])
        print("Data:", consulta[4])
        print("Horario:", consulta[5])
        print("Status:", consulta[6])

    print("\n===== FIM DO HISTORICO =====")


# ==========================================
# VERIFICAR DISPONIBILIDADE
# ==========================================

def verificar_disponibilidade_medicos():

    print("\n===== VERIFICAR DISPONIBILIDADE =====")

    medicos = listar_medicos()
    pacientes = listar_pacientes()

    if not medicos:
        print("Nenhum medico cadastrado.")
        return

    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    print("\nMEDICOS CADASTRADOS:")

    for medico in medicos:
        print(f"ID: {medico[0]} - Nome: {medico[1]}")

    print("\nPACIENTES CADASTRADOS:")

    for paciente in pacientes:
        print(f"ID: {paciente[0]} - Nome: {paciente[1]}")

    try:
        medico_id = int(input("\nDigite o ID do medico: "))

        if not any(m[0] == medico_id for m in medicos):
            print("Medico nao encontrado!")
            return

        paciente_id = int(input("Digite o ID do paciente: "))

        if not any(p[0] == paciente_id for p in pacientes):
            print("Paciente nao encontrado!")
            return

        data = input("Data (AAAA-MM-DD): ").strip()
        datetime.strptime(data, "%Y-%m-%d")

        horario = input("Horario (HH:MM): ").strip()
        datetime.strptime(horario, "%H:%M")

        resultado = verificar_disponibilidade_medico(
            medico_id, data, horario, paciente_id
        )

        if resultado:
            print("\nMedico e paciente disponiveis nesse horario!")
        else:
            print("\nMedico ou paciente ja possui consulta nesse horario!")

    except ValueError:
        print("Informe IDs, data e horario validos!")

    except Exception as erro:
        print("Nao foi possivel verificar:", erro)
