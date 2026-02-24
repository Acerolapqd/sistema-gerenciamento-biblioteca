import sqlite3


def consultar_acervo(conn):
    cur = conn.cursor()
    print("\n=== CONSULTAR ACERVO ===")
    print("Buscar por:")
    print("1) Título")
    print("2) Autor")
    print("3) Área")
    opc = input("Opção: ").strip()

    if opc == "1":
        campo = "titulo"
    elif opc == "2":
        campo = "autor"
    elif opc == "3":
        campo = "area"
    else:
        print("❌ Opção inválida.")
        return

    termo = input(f"Digite o {campo}: ").strip()

    try:
        cur.execute(f"""
            SELECT id_livro, titulo, autor, area, status
            FROM livros
            WHERE {campo} LIKE ?
            ORDER BY id_livro
        """, (f"%{termo}%",))

        resultados = cur.fetchall()
        lista_livros = list(resultados)  

        if not lista_livros:
            print("🔎 Nenhum livro encontrado.")
            return

        print("\n--- Resultados ---")
        for (id_livro, titulo, autor, area, status) in lista_livros:
            print(f"ID {id_livro} | {titulo} | {autor} | {area} | Status: {status}")

    except sqlite3.Error as e:
        print("❌ Erro ao consultar acervo:", e)