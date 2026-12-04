# EduPortal — Gestão de Notas

## 1. Apresentação

O **EduPortal — Gestão de Notas** é um sistema de gerenciamento escolar desenvolvido em Python, utilizando o framework Flask e o banco de dados SQLite.

O sistema permite cadastrar estudantes, registrar notas, calcular médias e acompanhar a situação acadêmica. Também oferece recursos para consultar, editar e excluir alunos cadastrados.

O projeto foi desenvolvido como atividade da Unidade Curricular Programação de Aplicativos.

## 2. Objetivo do Projeto

O objetivo do EduPortal é facilitar o gerenciamento de informações acadêmicas dos estudantes, oferecendo uma interface simples para registrar dados pessoais e notas escolares.

O sistema automatiza o cálculo das médias e classifica os estudantes de acordo com seu desempenho.

## 3. Funcionalidades

O sistema possui as seguintes funcionalidades:

- **Cadastro de alunos:** permite cadastrar três estudantes por formulário.
- **Registro de informações:** solicita nome, idade e três notas de cada estudante.
- **Cálculo automático:** calcula a média das três notas de cada aluno.
- **Classificação acadêmica:** informa se o estudante foi aprovado, ficou em recuperação ou foi reprovado.
- **Consulta de alunos:** apresenta os estudantes armazenados no banco de dados.
- **Edição de alunos:** permite atualizar as informações e as notas de um estudante.
- **Exclusão de alunos:** permite remover estudantes cadastrados.
- **Persistência de dados:** utiliza SQLite para armazenar as informações, mantendo os registros após o encerramento do sistema.
- **Validação de dados:** verifica se os campos foram preenchidos corretamente e se os valores respeitam os limites estabelecidos.

## 4. Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal do sistema |
| Flask | Desenvolvimento da aplicação web |
| SQLite | Banco de dados |
| HTML | Estrutura das páginas |
| CSS | Estilização da interface |
| Jinja2 | Integração entre Python e HTML |

Também são utilizadas as bibliotecas nativas `sqlite3` e `pathlib` do Python.

## 5. Regras Acadêmicas

O sistema utiliza as seguintes regras:

**Idade dos estudantes:**
- Idade mínima: 14 anos.
- Idade máxima: 18 anos.

**Notas:**
- Nota mínima: 0.
- Nota máxima: 10.
- Cada estudante possui três notas.

**Classificação da média:**

| Média | Situação |
|---|---|
| 7,0 ou superior | Aprovado |
| 5,0 até 6,99 | Recuperação |
| Inferior a 5,0 | Reprovado |

A média é calculada pela soma das três notas dividida por três, com arredondamento para duas casas decimais.

## 6. Organização do Projeto

A estrutura principal dos arquivos está organizada da seguinte maneira:

```text
SA-ProgramacaoAPPS-Diogo/
│
├── banco_de_dados/
│   ├── crud.sql
│   ├── estrutura.sql
│   └── sistema.db
│
├── codigo/
│   ├── templates/
│   │   ├── editar.html
│   │   └── index.html
│   │
│   └── app.py
│
├── documentos/
│   └── SA_INTEGRAL.md
│
├── interface/
│
├── .gitignore
├── Comentários.md
└── README.md
```

**Descrição dos principais arquivos:**

- `codigo/app.py`: contém a aplicação Flask, as rotas, as validações, os cálculos e as operações com o banco de dados.
- `codigo/templates/index.html`: apresenta o formulário de cadastro, os resultados e a tabela de alunos cadastrados.
- `codigo/templates/editar.html`: apresenta o formulário de edição dos estudantes.
- `banco_de_dados/estrutura.sql`: contém o comando SQL responsável pela criação da tabela de alunos.
- `banco_de_dados/sistema.db`: banco de dados SQLite criado automaticamente durante a inicialização do sistema.
- `.gitignore`: define quais arquivos locais e temporários não devem ser enviados ao Git.

## 7. Requisitos para Instalação

Para executar o projeto, é necessário possuir:

- Python 3 instalado.
- Pip para instalação de bibliotecas.
- Flask.
- Um editor de código, como o Visual Studio Code (opcional).

O SQLite e o módulo `sqlite3` já fazem parte da instalação padrão do Python.

## 8. Como Instalar e Executar

### Passo 1 — Baixar o projeto

Clone o repositório pelo terminal:

```bash
git clone https://github.com/diogovictorpeschelferreira-tech/SA-Programa-oAPPS-Diogo.git
```

Entre na pasta do projeto:

```bash
cd SA-Programa-oAPPS-Diogo
```

### Passo 2 — Criar um ambiente virtual

```bash
python -m venv venv
```

### Passo 3 — Ativar o ambiente virtual

No Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Passo 4 — Instalar o Flask

```bash
python -m pip install Flask
```

### Passo 5 — Executar o sistema

Na pasta principal do projeto, execute:

```bash
python codigo/app.py
```

### Passo 6 — Acessar o sistema

Após iniciar a aplicação, abra o navegador e acesse:

```text
http://127.0.0.1:5000
```

O EduPortal estará disponível para utilização local.

## 9. Banco de Dados

O projeto utiliza SQLite para armazenar as informações dos estudantes.

A tabela principal possui o nome `alunos` e contém os seguintes campos:

| Campo | Tipo | Descrição |
|---|---|---|
| id | INTEGER | Identificador único |
| nome | TEXT | Nome do estudante |
| idade | INTEGER | Idade do estudante |
| nota1 | REAL | Primeira nota |
| nota2 | REAL | Segunda nota |
| nota3 | REAL | Terceira nota |

O banco é inicializado automaticamente pela função `inicializar_banco()`, localizada no arquivo `app.py`.

Essa função executa o arquivo `estrutura.sql` para garantir a criação da tabela necessária.

As operações de cadastro, consulta, atualização e exclusão são realizadas diretamente pelo Python utilizando comandos SQL.

## 10. Desenvolvedor

**Desenvolvedor:** Diogo Victor

**Projeto:** EduPortal — Gestão de Notas

**Unidade Curricular:** Programação de Aplicativos

**Atividade:** Prova B5 — Revisão por Pares

---

*EduPortal — Organização e gerenciamento de informações acadêmicas.*