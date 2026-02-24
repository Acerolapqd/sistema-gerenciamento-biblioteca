import sqlite3


def pagar_multa(conn, ra_logado: int):
    cur = conn.cursor()
    print("\n=== PAGAR MULTA ===")
    try:
        cur.execute("SELECT nome, saldo_devedor FROM alunos WHERE ra = ?", (ra_logado,))
        nome, saldo = cur.fetchone()

        print(f"Aluno: {nome}")
        print(f"Saldo devedor atual: R$ {saldo:.2f}")

        if saldo <= 0:
            print("✅ Você não possui dívidas.")
            return

        resp = input("Deseja quitar agora? (s/n): ").strip().lower()
        if resp == "s":
            cur.execute("UPDATE alunos SET saldo_devedor = 0.0 WHERE ra = ?", (ra_logado,))
            conn.commit()
            print("✅ Dívida quitada com sucesso!")
        else:
            print("ℹ️ Pagamento cancelado.")

    except sqlite3.Error as e:
        conn.rollback()
        print("❌ Erro no banco ao pagar multa:", e)