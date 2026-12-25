
# ==========================================
# CLINICA VIDA+
# INTERFACE DESKTOP
# ==========================================

import tkinter as tk
from tkinter import ttk, messagebox
from modulos.relatorios import gerar_relatorio_mensal


from banco import (
    criar_tabelas,
    listar_pacientes,
    cadastrar_paciente,
    telefone_cadastrado,
    listar_medicos,
    cadastrar_medico,
    listar_agendamentos,
    cadastrar_agendamento,
    cancelar_agendamento,
    cadastrar_atendimento,
    listar_atendimentos,
    contar_pacientes,
    cadastrar_exame,
    listar_exames
)

# CORES DO SISTEMA
AZUL = "#173B65"
AZUL_CLARO = "#EEEAF8"
BRANCO = "#FFFFFF"
CINZA = "#F3F4F7"


class ClinicaVida:

    def __init__(self, janela):

        self.janela = janela

        self.janela.title("Clínica Vida+ | Sistema de Gestão")
        self.janela.geometry("1100x700")
        self.janela.minsize(900, 600)
        self.janela.configure(bg=CINZA)

        criar_tabelas()

        self.criar_layout()
        self.mostrar_inicio()

# ======================================
# ESTRUTURA PRINCIPAL
# ======================================

    def criar_layout(self):

        self.menu = tk.Frame(
            self.janela,
            bg=AZUL,
            width=220
        )
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        titulo = tk.Label(
            self.menu,
            text="CLÍNICA VIDA+",
            bg=AZUL,
            fg=BRANCO,
            font=("Arial", 19, "bold")
        )
        titulo.pack(pady=35)

        self.criar_botao("Início", self.mostrar_inicio)
        self.criar_botao("Pacientes", self.mostrar_pacientes)
        self.criar_botao("Médicos", self.mostrar_medicos)
        self.criar_botao("Consultas", self.mostrar_consultas)
        self.criar_botao("Atendimentos", self.mostrar_atendimentos)
        self.criar_botao("Exames", self.mostrar_exames)	
        self.criar_botao("Relatórios", self.mostrar_relatorios)
        
        rodape = tk.Label(
            self.menu,
            text="Sistema de Gestão\nVersão 1.0",
            bg=AZUL,
            fg=BRANCO,
            font=("Arial", 9)
        )
        rodape.pack(side="bottom", pady=25)

        self.conteudo = tk.Frame(
            self.janela,
            bg=CINZA
        )
        self.conteudo.pack(
            side="right",
            fill="both",
            expand=True
        )

    def criar_botao(self, texto, comando):

        botao = tk.Button(
            self.menu,
            text=texto,
            command=comando,
            bg=AZUL,
            fg=BRANCO,
            activebackground="#315D89",
            activeforeground=BRANCO,
            relief="flat",
            anchor="w",
            padx=25,
            pady=14,
            font=("Arial", 11, "bold"),
            cursor="hand2"
        )

        botao.pack(fill="x", padx=8, pady=3)

    def limpar_conteudo(self):

        for widget in self.conteudo.winfo_children():
            widget.destroy()

    def criar_titulo(self, texto):

        tk.Label(
            self.conteudo,
            text=texto,
            bg=CINZA,
            fg=AZUL,
            font=("Arial", 22, "bold")
        ).pack(anchor="w", padx=30, pady=25)

# ======================================
# TELA INICIAL
# ======================================

    def mostrar_inicio(self):

        self.limpar_conteudo()
        self.criar_titulo("Painel Principal")

        total = contar_pacientes()

        consultas = listar_agendamentos()
        ativas = sum(
            1 for consulta in consultas
            if consulta[6] == "Agendada"
        )

        medicos = listar_medicos()

        painel = tk.Frame(
            self.conteudo,
            bg=CINZA
        )
        painel.pack(fill="x", padx=20)

        indicadores = [
            ("Pacientes cadastrados", total),
            ("Médicos cadastrados", len(medicos)),
            ("Consultas agendadas", ativas)
        ]

        for texto, valor in indicadores:

            card = tk.Frame(
                painel,
                bg=BRANCO,
                padx=25,
                pady=25
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=10
            )

            tk.Label(
                card,
                text=texto,
                bg=BRANCO,
                fg="#555555",
                font=("Arial", 11)
            ).pack()

            tk.Label(
                card,
                text=str(valor),
                bg=BRANCO,
                fg=AZUL,
                font=("Arial", 26, "bold")
            ).pack(pady=10)

        tk.Label(
            self.conteudo,
            text="Bem-vindo ao sistema de gerenciamento Clínica Vida+",
            bg=CINZA,
            fg="#444444",
            font=("Arial", 13)
        ).pack(anchor="w", padx=30, pady=35)

# ======================================
# TELA DE PACIENTES
# ======================================

    def mostrar_pacientes(self):

        self.limpar_conteudo()
        self.criar_titulo("Gerenciamento de Pacientes")

        formulario = tk.Frame(
            self.conteudo,
            bg=BRANCO,
            padx=20,
            pady=15
        )
        formulario.pack(fill="x", padx=25)

        self.nome = tk.StringVar()
        self.idade = tk.StringVar()
        self.telefone = tk.StringVar()

        campos = [
            ("Nome do paciente", self.nome),
            ("Idade", self.idade),
            ("Telefone", self.telefone)
        ]

        for texto, variavel in campos:

            linha = tk.Frame(formulario, bg=BRANCO)
            linha.pack(fill="x", pady=6)

            tk.Label(
                linha,
                text=texto,
                bg=BRANCO,
                width=20,
                anchor="w",
                font=("Arial", 10)
            ).pack(side="left")

            tk.Entry(
                linha,
                textvariable=variavel,
                font=("Arial", 11),
                width=35
            ).pack(side="left")

        tk.Button(
            formulario,
            text="Cadastrar paciente",
            command=self.salvar_paciente,
            bg=AZUL,
            fg=BRANCO,
            padx=15,
            pady=8,
            relief="flat",
            cursor="hand2"
        ).pack(anchor="w", pady=12)

        tk.Label(
            self.conteudo,
            text="Pacientes cadastrados",
            bg=CINZA,
            fg=AZUL,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25, pady=15)

        area = tk.Frame(self.conteudo, bg=CINZA)
        area.pack(fill="both", expand=True, padx=25, pady=5)

        colunas = ("ID", "Nome", "Idade", "Telefone")

        self.tabela = ttk.Treeview(
            area,
            columns=colunas,
            show="headings"
        )

        for coluna in colunas:
            self.tabela.heading(coluna, text=coluna)
            self.tabela.column(coluna, width=130)

        self.tabela.pack(fill="both", expand=True)

        self.atualizar_tabela_pacientes()

    def atualizar_tabela_pacientes(self):

        for item in self.tabela.get_children():
            self.tabela.delete(item)

        pacientes = listar_pacientes()

        for paciente in pacientes:
            self.tabela.insert(
                "",
                "end",
                values=paciente
            )

    def salvar_paciente(self):

        nome = self.nome.get().strip()
        idade_texto = self.idade.get().strip()
        telefone = self.telefone.get().strip()

        if not nome or not any(letra.isalpha() for letra in nome):
            messagebox.showwarning(
                "Atenção",
                "Informe um nome válido."
            )
            return

        try:
            idade = int(idade_texto)

            if idade < 0 or idade > 120:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Atenção",
                "Informe uma idade entre 0 e 120."
            )
            return

        if not telefone:
            messagebox.showwarning(
                "Atenção",
                "Informe o telefone."
            )
            return

        if telefone_cadastrado(telefone):
            messagebox.showwarning(
                "Atenção",
                "Este telefone já está cadastrado."
            )
            return

        try:
            cadastrar_paciente(nome, idade, telefone)

            messagebox.showinfo(
                "Sucesso",
                "Paciente cadastrado com sucesso!"
            )

            self.nome.set("")
            self.idade.set("")
            self.telefone.set("")

            self.atualizar_tabela_pacientes()

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível cadastrar:\n{erro}"
            )

    
# ======================================
# TELA DE MEDICOS
# ======================================

    def mostrar_medicos(self):

        self.limpar_conteudo()
        self.criar_titulo("Gerenciamento de Médicos")

        formulario = tk.Frame(
            self.conteudo,
            bg=BRANCO,
            padx=20,
            pady=15
        )
        formulario.pack(fill="x", padx=25)

        self.medico_nome = tk.StringVar()
        self.medico_especialidade = tk.StringVar()
        self.medico_crm = tk.StringVar()
        self.medico_telefone = tk.StringVar()

        campos = [
            ("Nome", self.medico_nome),
            ("Especialidade", self.medico_especialidade),
            ("CRM", self.medico_crm),
            ("Telefone", self.medico_telefone)
        ]

        for texto, variavel in campos:

            linha = tk.Frame(formulario, bg=BRANCO)
            linha.pack(fill="x", pady=5)

            tk.Label(
                linha,
                text=texto,
                bg=BRANCO,
                width=18,
                anchor="w"
            ).pack(side="left")

            tk.Entry(
                linha,
                textvariable=variavel,
                width=35
            ).pack(side="left")

        tk.Button(
            formulario,
            text="Cadastrar médico",
            command=self.salvar_medico,
            bg=AZUL,
            fg=BRANCO,
            padx=15,
            pady=8,
            relief="flat"
        ).pack(anchor="w", pady=12)

        tk.Label(
            self.conteudo,
            text="Médicos cadastrados",
            bg=CINZA,
            fg=AZUL,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25, pady=15)

        self.tabela_medicos = ttk.Treeview(
            self.conteudo,
            columns=("ID", "Nome", "Especialidade", "CRM", "Telefone"),
            show="headings"
        )

        for coluna in (
            "ID", "Nome", "Especialidade", "CRM", "Telefone"
        ):
            self.tabela_medicos.heading(coluna, text=coluna)
            self.tabela_medicos.column(coluna, width=120)

        self.tabela_medicos.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.atualizar_tabela_medicos()

    def atualizar_tabela_medicos(self):

        for item in self.tabela_medicos.get_children():
            self.tabela_medicos.delete(item)

        for medico in listar_medicos():
            self.tabela_medicos.insert(
                "",
                "end",
                values=medico
            )

    def salvar_medico(self):
    
        nome = self.medico_nome.get().strip()
        especialidade = self.medico_especialidade.get().strip()
        crm = self.medico_crm.get().strip()
        telefone = self.medico_telefone.get().strip()
    
        if not nome or not especialidade or not crm or not telefone:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return
    
        try:
            resultado = cadastrar_medico(
                nome,
                especialidade,
                crm,
                telefone
            )
    
            if isinstance(resultado, tuple):
                sucesso, mensagem = resultado
            else:
                sucesso = resultado is not False
                mensagem = "Médico cadastrado com sucesso!" if sucesso else "Não foi possível cadastrar o médico."
    
            if sucesso:
    
                messagebox.showinfo("Sucesso", mensagem)
    
                self.medico_nome.set("")
                self.medico_especialidade.set("")
                self.medico_crm.set("")
                self.medico_telefone.set("")
    
                self.atualizar_tabela_medicos()
    
            else:
                messagebox.showwarning("Atenção", mensagem)
    
        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível cadastrar o médico:\n{erro}"
            )
    
        
    # ======================================
# TELA DE CONSULTAS
# ======================================

    def mostrar_consultas(self):

        self.limpar_conteudo()
        self.criar_titulo("Gerenciamento de Consultas")

        formulario = tk.Frame(
            self.conteudo,
            bg=BRANCO,
            padx=20,
            pady=15
        )
        formulario.pack(fill="x", padx=25)

        pacientes = listar_pacientes()
        medicos = listar_medicos()

        self.pacientes_opcoes = {
            f"{p[0]} - {p[1]}": p[0]
            for p in pacientes
        }

        self.medicos_opcoes = {
            f"{m[0]} - {m[1]} ({m[2]})": m[0]
            for m in medicos
        }

        self.consulta_paciente = tk.StringVar()
        self.consulta_medico = tk.StringVar()
        self.consulta_data = tk.StringVar()
        self.consulta_horario = tk.StringVar()

        # SELECIONAR PACIENTE
        tk.Label(
            formulario,
            text="Paciente:",
            bg=BRANCO,
            width=18,
            anchor="w"
        ).pack(anchor="w")

        ttk.Combobox(
            formulario,
            textvariable=self.consulta_paciente,
            values=list(self.pacientes_opcoes.keys()),
            state="readonly",
            width=45
        ).pack(anchor="w", pady=5)

        # SELECIONAR MEDICO
        tk.Label(
            formulario,
            text="Médico:",
            bg=BRANCO,
            width=18,
            anchor="w"
        ).pack(anchor="w")

        ttk.Combobox(
            formulario,
            textvariable=self.consulta_medico,
            values=list(self.medicos_opcoes.keys()),
            state="readonly",
            width=45
        ).pack(anchor="w", pady=5)

        # DATA
        tk.Label(
            formulario,
            text="Data (AAAA-MM-DD):",
            bg=BRANCO
        ).pack(anchor="w")

        tk.Entry(
            formulario,
            textvariable=self.consulta_data,
            width=25
        ).pack(anchor="w", pady=5)

        # HORARIO
        tk.Label(
            formulario,
            text="Horário (HH:MM):",
            bg=BRANCO
        ).pack(anchor="w")

        tk.Entry(
            formulario,
            textvariable=self.consulta_horario,
            width=25
        ).pack(anchor="w", pady=5)

        tk.Button(
            formulario,
            text="Agendar consulta",
            command=self.salvar_consulta,
            bg=AZUL,
            fg=BRANCO,
            padx=15,
            pady=8,
            relief="flat"
        ).pack(anchor="w", pady=12)

        tk.Label(
            self.conteudo,
            text="Consultas cadastradas",
            bg=CINZA,
            fg=AZUL,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25, pady=15)

        self.tabela_consultas = ttk.Treeview(
            self.conteudo,
            columns=(
                "ID", "Paciente", "Médico",
                "Especialidade", "Data", "Horário", "Status"
            ),
            show="headings"
        )

        for coluna in (
            "ID", "Paciente", "Médico",
            "Especialidade", "Data", "Horário", "Status"
        ):
            self.tabela_consultas.heading(
                coluna,
                text=coluna
            )
            self.tabela_consultas.column(
                coluna,
                width=105
            )

        self.tabela_consultas.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.atualizar_tabela_consultas()
        tk.Button(
            self.conteudo,
            text="Cancelar consulta selecionada",
            command=self.cancelar_consulta,
            bg="#B83232",
            fg="white",
            padx=15,
            pady=8,
            relief="flat",
            cursor="hand2"
        ).pack(anchor="w", padx=25, pady=10)

    def atualizar_tabela_consultas(self):

        for item in self.tabela_consultas.get_children():
            self.tabela_consultas.delete(item)

        for consulta in listar_agendamentos():
            self.tabela_consultas.insert(
                "",
                "end",
                values=consulta
            )

    def salvar_consulta(self):

        paciente = self.consulta_paciente.get()
        medico = self.consulta_medico.get()
        data = self.consulta_data.get().strip()
        horario = self.consulta_horario.get().strip()

        if not paciente or not medico or not data or not horario:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos da consulta."
            )
            return

        from datetime import datetime

        try:
            data_validada = datetime.strptime(data, "%Y-%m-%d")
            datetime.strptime(horario, "%H:%M")

            if data_validada.date() < datetime.today().date():
                messagebox.showwarning(
                    "Atenção",
                    "Não é possível agendar consultas em datas passadas."
                )
                return

        except ValueError:
            messagebox.showwarning(
                "Atenção",
                "Confira a data e o horário.\n"
                "Use AAAA-MM-DD e HH:MM."
            )
            return

        paciente_id = self.pacientes_opcoes[paciente]
        medico_id = self.medicos_opcoes[medico]

        try:
            sucesso, mensagem = cadastrar_agendamento(
                paciente_id,
                medico_id,
                data,
                horario
            )

            if sucesso:
                messagebox.showinfo("Sucesso", mensagem)

                self.consulta_paciente.set("")
                self.consulta_medico.set("")
                self.consulta_data.set("")
                self.consulta_horario.set("")

                self.atualizar_tabela_consultas()

            else:
                messagebox.showwarning("Atenção", mensagem)

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível agendar:\n{erro}"
            )

# ======================================
# CANCELAR CONSULTA PELA INTERFACE
# ======================================

    def cancelar_consulta(self):

        selecionado = self.tabela_consultas.selection()

        if not selecionado:
            messagebox.showwarning(
                "Atenção",
                "Selecione uma consulta na tabela."
            )
            return

        valores = self.tabela_consultas.item(
            selecionado[0],
            "values"
        )

        id_consulta = valores[0]
        status = valores[6]

        if status != "Agendada":
            messagebox.showwarning(
                "Atenção",
                "Esta consulta já foi cancelada."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar cancelamento",
            "Deseja realmente cancelar esta consulta?"
        )

        if confirmar:

            sucesso = cancelar_agendamento(id_consulta)

            if sucesso:

                messagebox.showinfo(
                    "Sucesso",
                    "Consulta cancelada com sucesso!"
                )

                self.atualizar_tabela_consultas()

            else:
                messagebox.showerror(
                    "Erro",
                    "Não foi possível cancelar a consulta."
                )


    # ======================================
    # TELA DE ATENDIMENTOS
    # ======================================

    def mostrar_atendimentos(self):

        self.limpar_conteudo()
        self.criar_titulo("Gerenciamento de Atendimentos")

        formulario = tk.Frame(
            self.conteudo,
            bg=BRANCO,
            padx=20,
            pady=15
        )
        formulario.pack(fill="x", padx=25, pady=5)

        tk.Label(
            formulario,
            text="Paciente:",
            bg=BRANCO
        ).pack(anchor="w")

        pacientes = listar_pacientes()

        self.lista_pacientes = {
            f"{p[0]} - {p[1]}": p[0]
            for p in pacientes
        }

        self.combo_paciente_atendimento = ttk.Combobox(
            formulario,
            values=list(self.lista_pacientes.keys()),
            state="readonly",
            width=45
        )
        self.combo_paciente_atendimento.pack(anchor="w", pady=5)

        tk.Label(
            formulario,
            text="Médico:",
            bg=BRANCO
        ).pack(anchor="w")

        medicos = listar_medicos()

        self.lista_medicos = {
            f"{m[0]} - {m[1]}": m[0]
            for m in medicos
        }

        self.combo_medico_atendimento = ttk.Combobox(
            formulario,
            values=list(self.lista_medicos.keys()),
            state="readonly",
            width=45
        )
        self.combo_medico_atendimento.pack(anchor="w", pady=5)

        tk.Label(
            formulario,
            text="Data do atendimento (AAAA-MM-DD):",
            bg=BRANCO
        ).pack(anchor="w")

        from datetime import date

        self.data_atendimento = tk.StringVar(
            value=date.today().isoformat()
        )

        tk.Entry(
            formulario,
            textvariable=self.data_atendimento,
            width=30
        ).pack(anchor="w", pady=5)

        campos = [
            ("Queixa principal", "queixa_atendimento"),
            ("Diagnóstico", "diagnostico_atendimento"),
            ("Evolução clínica", "evolucao_atendimento"),
            ("Prescrição", "prescricao_atendimento")
        ]

        for titulo, atributo in campos:

            tk.Label(
                formulario,
                text=titulo + ":",
                bg=BRANCO
            ).pack(anchor="w")

            campo = tk.Entry(
                formulario,
                width=65
            )
            campo.pack(anchor="w", pady=4)

            setattr(self, atributo, campo)

        tk.Button(
            formulario,
            text="Salvar atendimento",
            command=self.salvar_atendimento,
            bg=AZUL,
            fg=BRANCO,
            padx=15,
            pady=8,
            relief="flat",
            cursor="hand2"
        ).pack(anchor="w", pady=12)

        tk.Label(
            self.conteudo,
            text="Atendimentos registrados",
            bg=CINZA,
            fg=AZUL,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25, pady=10)

        area = tk.Frame(self.conteudo, bg=CINZA)
        area.pack(fill="both", expand=True, padx=25, pady=5)

        colunas = (
            "ID", "Paciente", "Médico", "Data",
            "Queixa", "Diagnóstico", "Evolução", "Prescrição"
        )

        self.tabela_atendimentos = ttk.Treeview(
            area,
            columns=colunas,
            show="headings"
        )

        for coluna in colunas:
            self.tabela_atendimentos.heading(
                coluna,
                text=coluna
            )
            self.tabela_atendimentos.column(
                coluna,
                width=120
            )

        self.tabela_atendimentos.pack(
            fill="both",
            expand=True
        )

        self.atualizar_tabela_atendimentos()

    # ======================================
    # SALVAR ATENDIMENTO
    # ======================================

    def salvar_atendimento(self):

        paciente = self.combo_paciente_atendimento.get()
        medico = self.combo_medico_atendimento.get()

        if not paciente or not medico:
            messagebox.showwarning(
                "Atenção",
                "Selecione o paciente e o médico."
            )
            return

        queixa = self.queixa_atendimento.get().strip()

        if not queixa:
            messagebox.showwarning(
                "Atenção",
                "Informe a queixa principal."
            )
            return

        data = self.data_atendimento.get().strip()

        from datetime import date

        try:
            data_validada = date.fromisoformat(data)

            if data_validada > date.today():
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Atenção",
                "Informe uma data válida que não seja futura."
            )
            return

        resultado = cadastrar_atendimento(
            self.lista_pacientes[paciente],
            self.lista_medicos[medico],
            data,
            queixa,
            self.diagnostico_atendimento.get().strip(),
            self.evolucao_atendimento.get().strip(),
            self.prescricao_atendimento.get().strip()
        )

        sucesso, mensagem = resultado

        if sucesso:

            messagebox.showinfo("Sucesso", mensagem)

            self.queixa_atendimento.delete(0, tk.END)
            self.diagnostico_atendimento.delete(0, tk.END)
            self.evolucao_atendimento.delete(0, tk.END)
            self.prescricao_atendimento.delete(0, tk.END)

            self.atualizar_tabela_atendimentos()

        else:
            messagebox.showerror("Erro", mensagem)

# ======================================
# ATUALIZAR TABELA DE ATENDIMENTOS
# ======================================

    def atualizar_tabela_atendimentos(self):

        for item in self.tabela_atendimentos.get_children():
            self.tabela_atendimentos.delete(item)

        atendimentos = listar_atendimentos()

        for atendimento in atendimentos:
            self.tabela_atendimentos.insert(
                "",
                "end",
                values=atendimento
            )


# ======================================
# TELA DE EXAMES
# ======================================

    def mostrar_exames(self):

        self.limpar_conteudo()
        self.criar_titulo("Gerenciamento de Exames")

        formulario = tk.Frame(
            self.conteudo,
            bg=BRANCO,
            padx=20,
            pady=15
        )
        formulario.pack(fill="x", padx=25, pady=5)

        pacientes = listar_pacientes()
        medicos = listar_medicos()

        self.exames_pacientes = {
            f"{p[0]} - {p[1]}": p[0]
            for p in pacientes
        }

        self.exames_medicos = {
            f"{m[0]} - {m[1]}": m[0]
            for m in medicos
        }

        self.exame_paciente = ttk.Combobox(
            formulario,
            values=list(self.exames_pacientes.keys()),
            state="readonly",
            width=45
        )

        tk.Label(
            formulario,
            text="Paciente:",
            bg=BRANCO
        ).pack(anchor="w")

        self.exame_paciente.pack(anchor="w", pady=5)

        tk.Label(
            formulario,
            text="Médico responsável:",
            bg=BRANCO
        ).pack(anchor="w")

        self.exame_medico = ttk.Combobox(
            formulario,
            values=list(self.exames_medicos.keys()),
            state="readonly",
            width=45
        )
        self.exame_medico.pack(anchor="w", pady=5)

        tk.Label(
            formulario,
            text="Nome do exame:",
            bg=BRANCO
        ).pack(anchor="w")

        self.nome_exame = tk.Entry(
            formulario,
            width=48
        )
        self.nome_exame.pack(anchor="w", pady=5)

        from datetime import date

        self.data_exame = tk.StringVar(
            value=date.today().isoformat()
        )

        tk.Label(
            formulario,
            text="Data do exame (AAAA-MM-DD):",
            bg=BRANCO
        ).pack(anchor="w")

        tk.Entry(
            formulario,
            textvariable=self.data_exame,
            width=25
        ).pack(anchor="w", pady=5)

        tk.Label(
            formulario,
            text="Resultado:",
            bg=BRANCO
        ).pack(anchor="w")

        self.resultado_exame = tk.Entry(
            formulario,
            width=70
        )
        self.resultado_exame.pack(anchor="w", pady=5)

        tk.Button(
            formulario,
            text="Cadastrar exame",
            command=self.salvar_exame,
            bg=AZUL,
            fg=BRANCO,
            padx=15,
            pady=8,
            relief="flat"
        ).pack(anchor="w", pady=12)

        tk.Label(
            self.conteudo,
            text="Exames cadastrados",
            bg=CINZA,
            fg=AZUL,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=25, pady=10)

        colunas = (
            "ID", "Paciente", "Médico",
            "Exame", "Data", "Resultado"
        )

        self.tabela_exames = ttk.Treeview(
            self.conteudo,
            columns=colunas,
            show="headings"
        )

        for coluna in colunas:
            self.tabela_exames.heading(
                coluna,
                text=coluna
            )
            self.tabela_exames.column(
                coluna,
                width=120
            )

        self.tabela_exames.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.atualizar_tabela_exames()

    # ======================================
    # SALVAR EXAME
    # ======================================

    def salvar_exame(self):
    
        paciente = self.exame_paciente.get()
        medico = self.exame_medico.get()
        nome = self.nome_exame.get().strip()
        data = self.data_exame.get().strip()
        resultado = self.resultado_exame.get().strip()
    
        if not paciente or not medico or not nome or not data:
            messagebox.showwarning(
                "Atenção",
                "Preencha os campos obrigatórios."
            )
            return
    
        from datetime import date
    
        try:
            data_validada = date.fromisoformat(data)
    
            if data_validada > date.today():
                raise ValueError
    
        except ValueError:
            messagebox.showwarning(
                "Atenção",
                "Informe uma data válida que não seja futura."
            )
            return
    
        try:
            cadastrar_exame(
                self.exames_pacientes[paciente],
                self.exames_medicos[medico],
                nome,
                data,
                resultado
            )
    
            messagebox.showinfo(
                "Sucesso",
                "Exame cadastrado com sucesso!"
            )
    
            self.nome_exame.delete(0, tk.END)
            self.resultado_exame.delete(0, tk.END)
    
            self.atualizar_tabela_exames()
    
        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível cadastrar o exame:\n{erro}"
            )
    
    
    # ======================================
    # ATUALIZAR TABELA DE EXAMES
    # ======================================
    
    def atualizar_tabela_exames(self):
    
        for item in self.tabela_exames.get_children():
            self.tabela_exames.delete(item)
    
        try:
            exames = listar_exames()
    
            for exame in exames:
                self.tabela_exames.insert(
                    "",
                    "end",
                    values=exame
                )
    
        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível carregar os exames:\n{erro}"
            )
            
    
        # ======================================
        # TELA DE RELATÓRIOS
        # ======================================
    
    def mostrar_relatorios(self):

        self.limpar_conteudo()
        self.criar_titulo("Relatórios Mensais")

        tk.Label(
            self.conteudo,
            text="Selecione o mês e o ano:",
            bg=CINZA,
            font=("Arial", 12)
        ).pack(anchor="w", padx=30, pady=10)

        area = tk.Frame(self.conteudo, bg=CINZA)
        area.pack(anchor="w", padx=30)

        tk.Label(
            area,
            text="Mês:",
            bg=CINZA,
            font=("Arial", 11)
        ).grid(row=0, column=0, padx=5)

        self.mes_relatorio = ttk.Combobox(
            area,
            values=[
                "Janeiro", "Fevereiro", "Março",
                "Abril", "Maio", "Junho",
                "Julho", "Agosto", "Setembro",
                "Outubro", "Novembro", "Dezembro"
            ],
            state="readonly",
            width=15
        )
        self.mes_relatorio.current(11)
        self.mes_relatorio.grid(row=0, column=1, padx=5)

        tk.Label(
            area,
            text="Ano:",
            bg=CINZA,
            font=("Arial", 11)
        ).grid(row=0, column=2, padx=5)

        self.ano_relatorio = tk.Entry(area, width=10)
        from datetime import date

        self.ano_relatorio.insert(0, str(date.today().year))
        self.ano_relatorio.grid(row=0, column=3, padx=5)

        tk.Button(
            area,
            text="Gerar Relatório",
            bg=AZUL,
            fg=BRANCO,
            command=self.gerar_relatorio_tela
        ).grid(row=0, column=4, padx=15)

        self.resultado_relatorio = tk.Frame(
            self.conteudo,
            bg=BRANCO
        )
        self.resultado_relatorio.pack(
            fill="x",
            padx=30,
            pady=30
        )

    def gerar_relatorio_tela(self):

        try:
            mes = self.mes_relatorio.current() + 1
            ano = int(self.ano_relatorio.get())

            if mes < 1:
                messagebox.showwarning(
                    "Atenção",
                    "Selecione um mês."
                )
                return

            if ano < 2000 or ano > 2100:
                messagebox.showwarning(
                    "Atenção",
                    "Informe um ano válido."
                )
                return

            dados = gerar_relatorio_mensal(mes, ano)

            for widget in self.resultado_relatorio.winfo_children():
                widget.destroy()

            tk.Label(
                self.resultado_relatorio,
                text=f"Relatório de {self.mes_relatorio.get()} de {ano}",
                bg=BRANCO,
                fg=AZUL,
                font=("Arial", 16, "bold")
            ).pack(anchor="w", padx=20, pady=15)

            nomes = {
                "pacientes": "Total de pacientes cadastrados",
                "medicos": "Total de médicos cadastrados",
                "consultas": "Consultas registradas no mês",
                "atendimentos": "Atendimentos no mês",
                "exames": "Exames no mês"
            }

            for chave, descricao in nomes.items():

                tk.Label(
                    self.resultado_relatorio,
                    text=f"{descricao}: {dados[chave]}",
                    bg=BRANCO,
                    font=("Arial", 12)
                ).pack(anchor="w", padx=20, pady=5)

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Informe um ano válido."
            )

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                f"Não foi possível gerar o relatório: {erro}"
            )


# ==========================================
# INICIAR APLICATIVO
# ==========================================

if __name__ == "__main__":

    janela = tk.Tk()

    sistema = ClinicaVida(janela)

    janela.mainloop()
