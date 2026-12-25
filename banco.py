import sqlite3

# FUNCAO PARA CONECTAR AO BANCO
def conectar():

    conexao = sqlite3.connect("clinica_vida.db")

    return conexao

# FUNCAO PARA CRIAR AS TABELAS
def criar_tabelas():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            telefone TEXT NOT NULL

        )
    """)

    conexao.commit()

    conexao.close()

    print("Banco de dados preparado com sucesso!")

#FUNÇÃO PARA CONTAR PACIENTES
def contar_pacientes():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT COUNT(*) FROM pacientes")

    total = cursor.fetchone()[0]

    conexao.close()

    return total
    
# FUNCAO PARA CADASTRAR PACIENTES NO BANCO

def cadastrar_paciente(nome, idade, telefone):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO pacientes (nome, idade, telefone)
        VALUES (?, ?, ?)
    """, (nome, idade, telefone))

    conexao.commit()

    conexao.close()

    print("Paciente cadastrado com sucesso!")


# FUNCAO PARA LISTAR PACIENTES
def listar_pacientes():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM pacientes")

    pacientes = cursor.fetchall()

    conexao.close()

    return pacientes


# FUNCAO PARA BUSCAR PACIENTES

def buscar_paciente(nome):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM pacientes
        WHERE nome LIKE ?
    """, (f"%{nome}%",))

    pacientes = cursor.fetchall()

    conexao.close()

    return pacientes

# FUNCAO PARA ATUALIZAR IDADE

def atualizar_idade():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE pacientes
        SET idade = 79
        WHERE id = 2
    """)

    conexao.commit()

    conexao.close()

    print("Idade atualizada com sucesso!")

# FUNÇÃO CALCULAR IDADE MÉDIA
def calcular_idade_media():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT AVG(idade) FROM pacientes")

    idade_media = cursor.fetchone()[0]

    conexao.close()

    return idade_media

# FUNÇÃO IDENTIFICAR PACIENTE MAIS NOVO
def identificar_paciente_mais_novo():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("SELECT MIN(idade) FROM pacientes")

    idade_minima = cursor.fetchone()[0]

    conexao.close()

    return idade_minima

# FUNÇÃO PARA LISTAR PACIENTE POR IDADE
def listar_paciente_por_idade():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute(
    "SELECT id, nome, idade, telefone FROM pacientes ORDER BY idade ASC"
)

    pacientes = cursor.fetchall()

    conexao.close()

    return pacientes

# ==========================================
# FUNCAO PARA EXCLUIR PACIENTE
# ==========================================

def excluir_paciente(id_paciente):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM pacientes WHERE id = ?",
        (id_paciente,)
    )

    conexao.commit()

    if cursor.rowcount > 0:
        print("Paciente excluido com sucesso!")
    else:
        print("Paciente nao encontrado!")

    conexao.close()

# ==========================================
# FUNCAO PARA ATUALIZAR PACIENTE
# ==========================================

def atualizar_paciente(id_paciente, nome, idade, telefone):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE pacientes
        SET nome = ?, idade = ?, telefone = ?
        WHERE id = ?
    """, (nome, idade, telefone, id_paciente))

    conexao.commit()

    if cursor.rowcount > 0:
        print("\nPaciente atualizado com sucesso!")
    else:
        print("\nPaciente nao encontrado!")

    conexao.close()

# ==========================================
# VERIFICAR SE O TELEFONE JA ESTA CADASTRADO
# ==========================================

def telefone_cadastrado(telefone):

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id FROM pacientes
        WHERE telefone = ?
    """, (telefone,))

    resultado = cursor.fetchone()

    conexao.close()

    return resultado is not None


# ==========================================
# FUNCAO PARA LISTAR MEDICOS
# ==========================================

def listar_medicos():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, especialidade, crm, telefone
        FROM medicos
        ORDER BY nome
    """)

    medicos = cursor.fetchall()

    conexao.close()

    return medicos


# ==========================================
# FUNCAO PARA LISTAR AGENDAMENTOS
# ==========================================

def listar_agendamentos():

    conexao = conectar()

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT
            a.id,
            p.nome,
            m.nome,
            m.especialidade,
            a.data,
            a.horario,
            a.status

        FROM agendamentos a

        INNER JOIN pacientes p
        ON a.paciente_id = p.id

        INNER JOIN medicos m
        ON a.medico_id = m.id

        ORDER BY a.data, a.horario
    """)

    agendamentos = cursor.fetchall()

    conexao.close()

    return agendamentos


# ==========================================
# CADASTRAR MEDICO
# ==========================================

def cadastrar_medico(nome, especialidade, crm, telefone):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute(
            "SELECT id FROM medicos WHERE crm = ?",
            (crm,)
        )

        if cursor.fetchone():
            return False, "Este CRM já está cadastrado."

        cursor.execute("""
            INSERT INTO medicos
            (nome, especialidade, crm, telefone)
            VALUES (?, ?, ?, ?)
        """, (nome, especialidade, crm, telefone))

        conexao.commit()
        return True, "Médico cadastrado com sucesso!"

    except sqlite3.IntegrityError:
        conexao.rollback()
        return False, "Não foi possível cadastrar. Verifique os dados."

    finally:
        conexao.close()


# ==========================================
# CADASTRAR CONSULTA
# ==========================================

def cadastrar_agendamento(paciente_id, medico_id, data, horario):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        # Verificar se o médico já tem consulta nesse horário
        cursor.execute("""
            SELECT id FROM agendamentos
            WHERE medico_id = ?
            AND data = ?
            AND horario = ?
            AND status = 'Agendada'
        """, (medico_id, data, horario))

        if cursor.fetchone():
            return False, "Este médico já possui consulta nesse horário."

        # Verificar se o paciente já tem consulta nesse horário
        cursor.execute("""
            SELECT id FROM agendamentos
            WHERE paciente_id = ?
            AND data = ?
            AND horario = ?
            AND status = 'Agendada'
        """, (paciente_id, data, horario))

        if cursor.fetchone():
            return False, "Este paciente já possui consulta nesse horário."

        cursor.execute("""
            INSERT INTO agendamentos
            (paciente_id, medico_id, data, horario, status)
            VALUES (?, ?, ?, ?, 'Agendada')
        """, (paciente_id, medico_id, data, horario))

        conexao.commit()
        return True, "Consulta agendada com sucesso!"

    except sqlite3.IntegrityError:
        conexao.rollback()
        return False, "Erro ao salvar a consulta. Confira os dados."

    finally:
        conexao.close()


# ==========================================
# CANCELAR CONSULTA
# ==========================================

def cancelar_agendamento(id_consulta):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE agendamentos
        SET status = 'Cancelada'
        WHERE id = ?
        AND status = 'Agendada'
    """, (id_consulta,))

    conexao.commit()

    sucesso = cursor.rowcount > 0

    conexao.close()

    return sucesso


# ==========================================
# CADASTRAR ATENDIMENTO
# ==========================================

def cadastrar_atendimento(
    paciente_id,
    medico_id,
    data_atendimento,
    queixa_principal,
    diagnostico,
    evolucao,
    prescricao
):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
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
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            paciente_id,
            medico_id,
            data_atendimento,
            queixa_principal,
            diagnostico,
            evolucao,
            prescricao
        ))

        conexao.commit()
        return True, "Atendimento registrado com sucesso!"

    except sqlite3.Error as erro:
        conexao.rollback()
        return False, str(erro)

    finally:
        conexao.close()


# ==========================================
# LISTAR ATENDIMENTOS
# ==========================================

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

        INNER JOIN pacientes p
        ON a.paciente_id = p.id

        INNER JOIN medicos m
        ON a.medico_id = m.id

        ORDER BY a.data_atendimento DESC
    """)

    atendimentos = cursor.fetchall()

    conexao.close()

    return atendimentos

# EXECUCAO DO PROGRAMA

if __name__ == "__main__":

    criar_tabelas()

    atualizar_idade()

    listar_pacientes()

    print("\nPACIENTES DO MAIS NOVO AO MAIS VELHO:")

    pacientes = listar_paciente_por_idade()

    for paciente in pacientes:

        print("--------------------------")
        print("ID:", paciente[0])
        print("Nome:", paciente[1])
        print("Idade:", paciente[2])
        print("Telefone:", paciente[3])


# CADASTRAR EXAME
def cadastrar_exame(paciente_id, medico_id, nome_exame, data_exame, resultado=""):

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO exames
        (paciente_id, medico_id, nome_exame, data_exame, resultado)
        VALUES (?, ?, ?, ?, ?)
    """, (paciente_id, medico_id, nome_exame, data_exame, resultado))

    conexao.commit()
    conexao.close()


# LISTAR EXAMES
def listar_exames():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT
            exames.id,
            pacientes.nome,
            medicos.nome,
            exames.nome_exame,
            exames.data_exame,
            exames.resultado
        FROM exames
        INNER JOIN pacientes
            ON exames.paciente_id = pacientes.id
        LEFT JOIN medicos
            ON exames.medico_id = medicos.id
        ORDER BY exames.id DESC
    """)

    exames = cursor.fetchall()
    conexao.close()

    return exames


        
        

    

    


