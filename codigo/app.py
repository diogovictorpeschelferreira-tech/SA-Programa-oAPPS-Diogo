
import sqlite3
import logging
import math
import os

from contextlib import contextmanager
from pathlib import Path

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_wtf.csrf import CSRFProtect


# ==========================================
# CONFIGURAÇÕES DA APLICAÇÃO
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

app = Flask(__name__, template_folder="templates")

app.config["SECRET_KEY"] = os.environ.get(
    "EDUPORTAL_SECRET_KEY",
    "chave-temporaria-apenas-para-desenvolvimento"
)

# Proteção CSRF
csrf = CSRFProtect(app)

# Registro de erros
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ==========================================
# CAMINHOS DO PROJETO E BANCO DE DADOS
# ==========================================

DB_DIR = BASE_DIR / "banco_de_dados"
DB_PATH = DB_DIR / "sistema.db"
SQL_PATH = DB_DIR / "estrutura.sql"


# ==========================================
# REGRAS DO SISTEMA
# ==========================================

NUM_ALUNOS = 3
NUM_NOTAS = 3

IDADE_MIN = 14
IDADE_MAX = 18

NOTA_MIN = 0
NOTA_MAX = 10


# ==========================================
# CONEXÃO COM O BANCO DE DADOS
# ==========================================

@contextmanager
def banco():
    """Abre, controla e fecha a conexão com SQLite."""

    conexao = sqlite3.connect(str(DB_PATH))
    conexao.row_factory = sqlite3.Row

    try:
        with conexao:
            yield conexao

    except sqlite3.Error:
        conexao.rollback()
        raise

    finally:
        conexao.close()


# ==========================================
# INICIALIZAÇÃO DO BANCO
# ==========================================

def inicializar_banco():

    DB_DIR.mkdir(parents=True, exist_ok=True)

    if not SQL_PATH.exists():
        raise FileNotFoundError(
            f"Arquivo SQL não encontrado: {SQL_PATH}"
        )

    sql = SQL_PATH.read_text(encoding="utf-8")

    with banco() as conexao:
        conexao.executescript(sql)

    logger.info("Banco de dados inicializado com sucesso.")


# ==========================================
# LEITURA E VALIDAÇÃO DOS NÚMEROS
# ==========================================

def ler_numero(campo, tipo, rotulo):

    valor = (
        request.form.get(campo) or ""
    ).strip().replace(",", ".")

    if not valor:
        raise ValueError(f"Preencha {rotulo}.")

    try:
        numero = tipo(valor)

    except (ValueError, TypeError, OverflowError):
        raise ValueError(
            f"Valor inválido em {rotulo}: '{valor}'."
        )

    if isinstance(numero, float) and not math.isfinite(numero):
        raise ValueError(
            f"O valor de {rotulo} precisa ser válido."
        )

    return numero


# ==========================================
# LEITURA E VALIDAÇÃO DOS ALUNOS
# ==========================================

def ler_aluno(
    campo_nome,
    campo_idade,
    campos_notas,
    rotulo="do aluno"
):

    nome = (
        request.form.get(campo_nome) or ""
    ).strip()

    if not nome:
        raise ValueError(
            f"Informe o nome {rotulo}."
        )

    idade = ler_numero(
        campo_idade,
        int,
        f"a idade de {nome}"
    )

    if not (IDADE_MIN <= idade <= IDADE_MAX):
        raise ValueError(
            f"O aluno {nome} deve ter entre "
            f"{IDADE_MIN} e {IDADE_MAX} anos."
        )

    notas = []

    for n, campo in enumerate(campos_notas, start=1):

        nota = ler_numero(
            campo,
            float,
            f"a nota {n} de {nome}"
        )

        if not (NOTA_MIN <= nota <= NOTA_MAX):
            raise ValueError(
                f"As notas do aluno {nome} devem estar "
                f"entre {NOTA_MIN} e {NOTA_MAX}."
            )

        notas.append(nota)

    return nome, idade, notas


# ==========================================
# CÁLCULO DA MÉDIA
# ==========================================

def calcular_media(notas):

    return round(sum(notas) / len(notas), 2)


# ==========================================
# CLASSIFICAÇÃO DO ALUNO
# ==========================================

def classificar(media):

    if media >= 7:
        return "FOI APROVADO", "aprovado"

    if media >= 5:
        return "FICOU EM RECUPERAÇÃO", "recuperacao"

    return "FOI REPROVADO", "reprovado"


# ==========================================
# PREPARAÇÃO DOS DADOS DOS ALUNOS
# ==========================================

def preparar_aluno(aluno):

    aluno = dict(aluno)

    notas = [
        aluno["nota1"],
        aluno["nota2"],
        aluno["nota3"]
    ]

    media = calcular_media(notas)

    situacao, status_class = classificar(media)

    aluno["media"] = media
    aluno["situacao"] = situacao
    aluno["status_class"] = status_class

    return aluno


# ==========================================
# CONSULTAR TODOS OS ALUNOS
# ==========================================

def carregar_alunos():

    with banco() as conexao:

        alunos = conexao.execute("""
            SELECT *
            FROM alunos
            ORDER BY id
        """).fetchall()

    return [
        preparar_aluno(aluno)
        for aluno in alunos
    ]


# ==========================================
# CONSULTAR UM ALUNO
# ==========================================

def buscar_aluno(id):

    with banco() as conexao:

        aluno = conexao.execute("""
            SELECT *
            FROM alunos
            WHERE id = ?
        """, (id,)).fetchone()

    if aluno is None:
        return None

    return preparar_aluno(aluno)


# ==========================================
# EDITAR ALUNO
# ==========================================

@app.route("/editar/<int:id>")
def editar(id):

    try:
        aluno = buscar_aluno(id)

        if aluno is None:
            return "Aluno não encontrado.", 404

        return render_template(
            "editar.html",
            aluno=aluno
        )

    except sqlite3.Error:
        logger.exception("Erro ao consultar aluno.")
        return "Erro ao consultar o banco de dados.", 500


# ==========================================
# ATUALIZAR ALUNO
# ==========================================

@app.route("/atualizar/<int:id>", methods=["POST"])
def atualizar(id):

    try:

        nome, idade, notas = ler_aluno(
            "nome",
            "idade",
            [
                f"nota{n}"
                for n in range(1, NUM_NOTAS + 1)
            ]
        )

        with banco() as conexao:

            cursor = conexao.execute("""
                UPDATE alunos
                SET nome = ?,
                    idade = ?,
                    nota1 = ?,
                    nota2 = ?,
                    nota3 = ?
                WHERE id = ?
            """, (
                nome,
                idade,
                notas[0],
                notas[1],
                notas[2],
                id
            ))

            if cursor.rowcount == 0:
                return "Aluno não encontrado.", 404

        flash("Aluno atualizado com sucesso!", "success")

        return redirect(url_for("index"))

    except ValueError as e:

        flash(str(e), "error")

        return redirect(url_for("editar", id=id))

    except sqlite3.Error:

        logger.exception("Erro ao atualizar aluno.")

        flash("Não foi possível atualizar o aluno.", "error")

        return redirect(url_for("editar", id=id))


# ==========================================
# EXCLUIR ALUNO
# ==========================================

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):

    try:

        with banco() as conexao:

            cursor = conexao.execute("""
                DELETE FROM alunos
                WHERE id = ?
            """, (id,))

            if cursor.rowcount == 0:
                return "Aluno não encontrado.", 404

        flash("Aluno excluído com sucesso!", "success")

        return redirect(url_for("index"))

    except sqlite3.Error:

        logger.exception("Erro ao excluir aluno.")

        flash("Não foi possível excluir o aluno.", "error")

        return redirect(url_for("index"))


# ==========================================
# PÁGINA PRINCIPAL E CADASTRO
# ==========================================

@app.route("/", methods=["GET", "POST"])
def index():

    resultado = None
    erro = None

    if request.method == "POST":

        try:

            alunos = []

            # Lê e valida os três alunos
            for i in range(1, NUM_ALUNOS + 1):

                nome, idade, notas = ler_aluno(
                    f"nome{i}",
                    f"idade{i}",
                    [
                        f"nota{i}_{n}"
                        for n in range(1, NUM_NOTAS + 1)
                    ],
                    rotulo=f"do aluno {i}"
                )

                media = calcular_media(notas)

                situacao, status_class = classificar(media)

                alunos.append({

                    "nome": nome,
                    "idade": idade,

                    "nota1": notas[0],
                    "nota2": notas[1],
                    "nota3": notas[2],

                    "media": media,
                    "situacao": situacao,
                    "status_class": status_class

                })

            # Salva os três alunos no banco
            with banco() as conexao:

                conexao.executemany("""
                    INSERT INTO alunos (
                        nome,
                        idade,
                        nota1,
                        nota2,
                        nota3
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, [

                    (
                        aluno["nome"],
                        aluno["idade"],
                        aluno["nota1"],
                        aluno["nota2"],
                        aluno["nota3"]
                    )

                    for aluno in alunos

                ])

            resultado = alunos

            flash(
                "Os três alunos foram cadastrados com sucesso!",
                "success"
            )

        except ValueError as e:

            erro = str(e)

        except sqlite3.Error:

            logger.exception("Erro ao cadastrar alunos.")

            erro = "Ocorreu um erro ao salvar os alunos no banco de dados."

    # Carrega os alunos já cadastrados
    try:

        alunos_cadastrados = carregar_alunos()

    except sqlite3.Error:

        logger.exception("Erro ao carregar alunos.")

        alunos_cadastrados = []

        erro = erro or "Não foi possível carregar os alunos."

    return render_template(
        "index.html",
        resultado=resultado,
        erro=erro,
        alunos_cadastrados=alunos_cadastrados
    )


# ==========================================
# INICIALIZAÇÃO DO SISTEMA
# ==========================================

if __name__ == "__main__":

    try:
        inicializar_banco()

        app.run(
            debug=True,
            host="127.0.0.1",
            port=5000
        )

    except Exception:
        logger.exception("Não foi possível iniciar o EduPortal.")
