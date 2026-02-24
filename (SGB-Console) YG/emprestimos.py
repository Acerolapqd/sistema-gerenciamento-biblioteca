import sqlite3
import random
from datetime import date
from utils import ler_int


def realizar_emprestimo(conn, ra_logado: int):
    cur = conn.cursor()
    print("\n=== REALIZAR EMPRÉSTIMO ===")
    try:
        id_livro = ler_int("Digite o ID do livro: ")

        cur.execute("SELECT titulo, status FROM livros WHERE id_livro = ?", (id_livro,))
        livro = cur.fetchone()

        if not livro:
            print("❌ Livro não existe.")
            return

        titulo, status = livro
        if status != "Disponível":
            print(f"❌ Livro '{titulo}' não está disponível (Status: {status}).")
            return

        cur.execute("UPDATE livros SET status = 'Emprestado' WHERE id_livro = ?", (id_livro,))

        cur.execute("SELECT COALESCE(MAX(id_emprestimo), 0) + 1 FROM emprestimos")
        novo_id = cur.fetchone()[0]

        cur.execute("""
            INSERT INTO emprestimos (id_emprestimo, ra_aluno, id_livro, data_retirada)
            VALUES (?,?,?,?)
        """, (novo_id, ra_logado, id_livro, str(date.today())))

        conn.commit()

        protocolo = random.randint(100000, 999999)
        print("\n✅ Empréstimo realizado com sucesso!")
        print(f"📄 Protocolo de Atendimento: {protocolo}")
        print(f"📚 Livro: {titulo} (ID {id_livro})")

    except sqlite3.Error as e:
        conn.rollback()
        print("❌ Erro no banco ao realizar empréstimo:", e)


def devolver_livro(conn, ra_logado: int):
    import math  
    cur = conn.cursor()
    print("\n=== DEVOLVER LIVRO ===")
    try:
        id_livro = ler_int("Digite o ID do livro a devolver: ")

        cur.execute("""
            SELECT e.id_emprestimo, l.titulo
            FROM emprestimos e
            JOIN livros l ON l.id_livro = e.id_livro
            WHERE e.ra_aluno = ? AND e.id_livro = ?
        """, (ra_logado, id_livro))
        emprestimo = cur.fetchone()

        if not emprestimo:
            print("❌ Não existe empréstimo desse livro no seu RA.")
            return

        id_emprestimo, titulo = emprestimo

        dias = ler_int("Houve atraso? Digite a quantidade de dias (0 = sem atraso): ")
        if dias < 0:
            print("❌ Dias não pode ser negativo.")
            return

        if dias > 0:
            multa_base = dias * 2.50
            juros = 1.12
            multa_com_juros = multa_base * juros
            multa_final = math.ceil(multa_com_juros * 100) / 100.0 

            cur.execute("SELECT saldo_devedor FROM alunos WHERE ra = ?", (ra_logado,))
            saldo_atual = cur.fetchone()[0]
            cur.execute("UPDATE alunos SET saldo_devedor = ? WHERE ra = ?", (saldo_atual + multa_final, ra_logado))

            print(f"⚠️ Multa gerada: R$ {multa_final:.2f} (dias: {dias})")

        cur.execute("UPDATE livros SET status = 'Disponível' WHERE id_livro = ?", (id_livro,))
        cur.execute("DELETE FROM emprestimos WHERE id_emprestimo = ?", (id_emprestimo,))

        conn.commit()
        print(f"✅ Devolução concluída: '{titulo}' (ID {id_livro})")

    except sqlite3.Error as e:
        conn.rollback()
        print("❌ Erro no banco ao devolver:", e)