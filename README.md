# 🏥 Clínica Vida+ — Sistema de Gestão Clínica

Sistema desktop de gestão de clínica médica desenvolvido em Python, utilizando SQLite para armazenamento de dados e Tkinter para interface gráfica.

## 📌 Sobre o projeto

O Clínica Vida+ é um projeto acadêmico desenvolvido durante o curso de Análise e Desenvolvimento de Sistemas, com o objetivo de facilitar o gerenciamento das atividades de uma clínica médica.

## ⚙️ Funcionalidades

- Cadastro e consulta de pacientes.
- Cadastro e consulta de médicos.
- Agendamento de consultas.
- Verificação de disponibilidade médica.
- Prevenção de conflitos de horários.
- Cancelamento de consultas.
- Registro de atendimentos.
- Cadastro e consulta de exames.
- Relatórios mensais.

## 🛠️ Tecnologias utilizadas

- Python
- SQLite
- Tkinter
- Git
- GitHub

## 📂 Estrutura do projeto

```text
clinica-vida/
├── app.py
├── main.py
├── banco.py
├── .gitignore
└── modulos/
    ├── pacientes.py
    ├── medicos.py
    ├── agendamentos.py
    ├── atendimentos.py
    └── relatorios.py
```

As funcionalidades de exames estão implementadas em `app.py` e `banco.py`.

## ▶️ Como executar

1. Instale o Python.
2. Clone o repositório:

```bash
git clone https://github.com/fabiolsweber13/clinica-vida.git
```

3. Entre na pasta:

```bash
cd clinica-vida
```

4. Execute:

```bash
python app.py
```

O banco SQLite é preparado pelo próprio sistema.

## 🔒 Segurança e privacidade

O projeto considera os princípios da Lei Geral de Proteção de Dados (LGPD — Lei nº 13.709/2018).

Esta versão utiliza armazenamento local e não deve armazenar dados reais de pacientes sem medidas adicionais de segurança, controle de acesso e proteção das informações.

## 🎓 Finalidade

Projeto acadêmico para aplicação prática de conhecimentos de programação, banco de dados, interfaces gráficas e desenvolvimento de sistemas.

## 👨‍💻 Autor

**Fábio Weber**

Estudante de Análise e Desenvolvimento de Sistemas.

GitHub: https://github.com/fabiolsweber13

---

**Clínica Vida+ — Tecnologia a serviço da gestão em saúde.**