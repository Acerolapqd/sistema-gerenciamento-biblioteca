import sqlite3
from utils import ler_int


def login(conn) -> int:
    cur = conn.cursor()
    while True:
        print("\n=== LOGIN ===")
        try:
            ra = ler_int("RA: ")
            senha = input("Senha: ").strip()

            cur.execute("SELECT ra, nome FROM alunos WHERE ra = ? AND senha = ?", (ra, senha))
            aluno = cur.fetchone()

            if aluno:
                print(f"\n✅ Bem-vindo(a), {aluno[1]}! (RA: {aluno[0]})")
                return aluno[0]
            else:
                print("❌ RA ou senha incorretos. Tente novamente.")

        except sqlite3.Error as e:
            print("❌ Erro no banco durante login:", e)