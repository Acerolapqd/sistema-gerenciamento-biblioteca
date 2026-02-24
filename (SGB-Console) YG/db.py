import sqlite3
from datetime import date

DB_NAME = "biblioteca.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def criar_tabelas(conn):
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS alunos (
        ra INTEGER PRIMARY KEY,
        nome TEXT NOT NULL,
        senha TEXT NOT NULL,
        saldo_devedor REAL NOT NULL DEFAULT 0.0
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS livros (
        id_livro INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        autor TEXT NOT NULL,
        area TEXT NOT NULL,
        status TEXT NOT NULL CHECK(status IN ('Disponível','Emprestado'))
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS emprestimos (
        id_emprestimo INTEGER PRIMARY KEY,
        ra_aluno INTEGER NOT NULL,
        id_livro INTEGER NOT NULL,
        data_retirada TEXT,
        FOREIGN KEY (ra_aluno) REFERENCES alunos(ra),
        FOREIGN KEY (id_livro) REFERENCES livros(id_livro)
    )
    """)

    conn.commit()


def tabela_vazia(conn, tabela: str) -> bool:
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {tabela}")
    return cur.fetchone()[0] == 0


def popular_dados_iniciais(conn):
    cur = conn.cursor()

    if tabela_vazia(conn, "alunos"):
        alunos = [
            (202301, "Ana Silva", "senha123", 0.00),
            (202302, "Carlos Souza", "python20", 15.50),
            (202303, "Beatriz Costa", "livrosbr", 0.00),
            (202304, "Daniel Oliveira", "123456", 4.00),
            (202305, "Elena Martins", "elena_m", 0.00),
        ]
        cur.executemany("INSERT INTO alunos (ra, nome, senha, saldo_devedor) VALUES (?,?,?,?)", alunos)

    if tabela_vazia(conn, "livros"):
        livros = [
            (1, "Python Fluente", "Luciano Ramalho", "Tecnologia", "Disponível"),
            (2, "O Senhor dos Anéis", "J.R.R. Tolkien", "Fantasia", "Emprestado"),
            (3, "Código Limpo", "Robert C. Martin", "Tecnologia", "Disponível"),
            (4, "Dom Casmurro", "Machado de Assis", "Literatura", "Disponível"),
            (5, "Entendendo Algoritmos", "Aditya Bhargava", "Tecnologia", "Emprestado"),
            (6, "1984", "George Orwell", "Ficção", "Disponível"),
            (7, "Harry Potter e a Pedra Filosofal", "J.K. Rowling", "Fantasia", "Disponível"),
        ]
        cur.executemany("INSERT INTO livros (id_livro, titulo, autor, area, status) VALUES (?,?,?,?,?)", livros)

    if tabela_vazia(conn, "emprestimos"):
        emprestimos = [
            (100, 202301, 2, "2023-10-01"),
            (101, 202303, 5, "2023-10-05"),
        ]
        cur.executemany(
            "INSERT INTO emprestimos (id_emprestimo, ra_aluno, id_livro, data_retirada) VALUES (?,?,?,?)",
            emprestimos
        )

    conn.commit()


def garantir_banco_pronto():
    conn = conectar()
    criar_tabelas(conn)
    popular_dados_iniciais(conn)
    conn.close()