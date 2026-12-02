import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
# Caminhos do banco de dados
BASE_DIR = Path(__file__).resolve().parent.parent

DB_DIR = BASE_DIR / "banco_de_dados"
DB_PATH = DB_DIR / "sistema.db"
SQL_PATH = DB_DIR / "estrutura.sql"


# Criar e configurar o banco de dados
def inicializar_banco():
    DB_DIR.mkdir(exist_ok=True)

    with sqlite3.connect(DB_PATH) as conexao:
        sql = SQL_PATH.read_text(encoding="utf-8")
        conexao.executescript(sql)


inicializar_banco()

NUM_ALUNOS = 3
NUM_NOTAS = 3


def ler_numero(campo, tipo, rotulo):
    """Lê um campo do formulário e converte para int/float.
    Aceita vírgula decimal (7,5) e gera mensagens de erro amigáveis."""
    valor = (request.form.get(campo) or "").strip().replace(",", ".")
    if not valor:
        raise ValueError(f"Preencha {rotulo}.")
    try:
        return tipo(valor)
    except ValueError:
        raise ValueError(f"Valor inválido em {rotulo}: '{valor}'.")


def classificar(media):
    if media >= 7:
        return "FOI APROVADO", "aprovado"
    if media >= 5:
        return "FICOU EM RECUPERAÇÃO", "recuperacao"
    return "FOI REPROVADO", "reprovado"

@app.route("/editar/<int:id>")
def editar(id):
    with sqlite3.connect(DB_PATH) as conexao:
        conexao.row_factory = sqlite3.Row

        aluno = conexao.execute("""
            SELECT * FROM alunos WHERE id = ?
        """, (id,)).fetchone()

    if aluno is None:
        return "Aluno não encontrado.", 404

    return render_template("editar.html", aluno=aluno)


@app.route("/atualizar/<int:id>", methods=["POST"])
def atualizar(id):
    try:
        nome = (request.form.get("nome") or "").strip()

        if not nome:
            raise ValueError("Informe o nome do aluno.")

        idade = ler_numero("idade", int, "a idade")

        if not (14 <= idade <= 18):
            raise ValueError("A idade deve estar entre 14 e 18 anos.")

        notas = []

        for n in range(1, 4):
            nota = ler_numero(f"nota{n}", float, f"a nota {n}")

            if not (0 <= nota <= 10):
                raise ValueError("As notas devem estar entre 0 e 10.")

            notas.append(nota)

        with sqlite3.connect(DB_PATH) as conexao:
            cursor = conexao.execute("""
                UPDATE alunos
                SET nome = ?, idade = ?, nota1 = ?, nota2 = ?, nota3 = ?
                WHERE id = ?
            """, (nome, idade, notas[0], notas[1], notas[2], id))

            if cursor.rowcount == 0:
                return "Aluno não encontrado.", 404

        return redirect(url_for("index"))

    except ValueError as e:
        return str(e), 400

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    with sqlite3.connect(DB_PATH) as conexao:
        cursor = conexao.execute("""
            DELETE FROM alunos
            WHERE id = ?
        """, (id,))

        if cursor.rowcount == 0:
            return "Aluno não encontrado.", 404

    return redirect(url_for("index"))

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    erro = None
    with sqlite3.connect(DB_PATH) as conexao:
        conexao.row_factory = sqlite3.Row
        alunos_cadastrados = conexao.execute("""
            SELECT * FROM alunos
        """).fetchall()

    if request.method == "POST":
        try:
            alunos = []

            for i in range(1, NUM_ALUNOS + 1):
                nome = (request.form.get(f"nome{i}") or "").strip()
                if not nome:
                    raise ValueError(f"Informe o nome do aluno {i}.")

                idade = ler_numero(f"idade{i}", int, f"a idade de {nome}")
                if not (14 <= idade <= 18):
                    raise ValueError(f"O aluno {nome} deve ter entre 14 e 18 anos.")

                notas = []
                for n in range(1, NUM_NOTAS + 1):
                    nota = ler_numero(f"nota{i}_{n}", float, f"a nota {n} de {nome}")
                    if not (0 <= nota <= 10):
                        raise ValueError(f"As notas do aluno {nome} devem estar entre 0 e 10.")
                    notas.append(nota)

                # Arredonda ANTES de classificar: evita que erros de ponto
                # flutuante (ex.: 6.999999999) mostrem 7.0 mas reprovem na recuperação
                media = round(sum(notas) / NUM_NOTAS, 2)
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

        
            with sqlite3.connect(DB_PATH) as conexao:
                conexao.executemany("""
                    INSERT INTO alunos (nome, idade, nota1, nota2, nota3)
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

        except ValueError as e:
            erro = str(e)

    return render_template(
    "index.html",
    resultado=resultado,
    erro=erro,
    alunos_cadastrados=alunos_cadastrados
)


if __name__ == "__main__":
    # debug=True só em desenvolvimento
    app.run(debug=True)