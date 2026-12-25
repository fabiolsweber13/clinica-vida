
from banco import conectar, listar_pacientes, listar_medicos


def registrar_atendimento():
    print("\n=== REGISTRAR ATENDIMENTO ===")

    listar_pacientes()
    paciente_id = int(input("ID do paciente: "))

    listar_medicos()
    medico_id = int(input("ID do médico: "))

    queixa = input("Queixa principal: ").strip()

    if not queixa:
        print("A queixa principal é obrigatória.")
        return

    diagnostico = input("Diagnóstico: ").strip()
    evolucao = input("Evolução clínica: ").strip()
    prescricao = input("Prescrição: ").strip()

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO atendimentos (
            paciente_id,
            medico_id,
            data_atendimento,
            queixa_principal,
            diagnostico,
            evolucao,
            prescricao
        )
        VALUES (?, ?, date('now'), ?, ?, ?, ?)
    """, (
        paciente_id,
        medico_id,
        queixa,
        diagnostico,
        evolucao,
        prescricao
    ))

    conexao.commit()
    conexao.close()

    print("\nAtendimento registrado com sucesso!")


def listar_atendimentos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT
            a.id,
            p.nome,
            m.nome,
            a.data_atendimento,
            a.queixa_principal,
            a.diagnostico,
            a.evolucao,
            a.prescricao
        FROM atendimentos a
        JOIN pacientes p ON p.id = a.paciente_id
        JOIN medicos m ON m.id = a.medico_id
        ORDER BY a.id DESC
    """)

    atendimentos = cursor.fetchall()
    conexao.close()

    print("\n=== HISTÓRICO DE ATENDIMENTOS ===")

    if not atendimentos:
        print("Nenhum atendimento registrado.")
        return

    for atendimento in atendimentos:
        print("\nID:", atendimento[0])
        print("Paciente:", atendimento[1])
        print("Médico:", atendimento[2])
        print("Data:", atendimento[3])
        print("Queixa:", atendimento[4])
        print("Diagnóstico:", atendimento[5])
        print("Evolução:", atendimento[6])
        print("Prescrição:", atendimento[7])
