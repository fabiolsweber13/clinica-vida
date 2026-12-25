
import sqlite3
from datetime import datetime


def gerar_relatorio_mensal(mes, ano):

    conexao = sqlite3.connect("clinica_vida.db")
    cursor = conexao.cursor()

    try:
        inicio = f"{ano}-{mes:02d}-01"

        if mes == 12:
            fim = f"{ano + 1}-01-01"
        else:
            fim = f"{ano}-{mes + 1:02d}-01"

        cursor.execute("SELECT COUNT(*) FROM pacientes")
        total_pacientes = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM medicos")
        total_medicos = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM agendamentos
            WHERE data >= ? AND data < ?
        """, (inicio, fim))
        total_consultas = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM atendimentos
            WHERE data_atendimento >= ?
            AND data_atendimento < ?
        """, (inicio, fim))
        total_atendimentos = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM exames
            WHERE data_exame >= ?
            AND data_exame < ?
        """, (inicio, fim))
        total_exames = cursor.fetchone()[0]

        return {
            "pacientes": total_pacientes,
            "medicos": total_medicos,
            "consultas": total_consultas,
            "atendimentos": total_atendimentos,
            "exames": total_exames
        }

    finally:
        conexao.close()
