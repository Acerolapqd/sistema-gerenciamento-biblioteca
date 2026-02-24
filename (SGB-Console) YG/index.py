from db import garantir_banco_pronto, conectar
from auth import login
from acervo import consultar_acervo
from emprestimos import realizar_emprestimo, devolver_livro
from multas import pagar_multa


def menu_principal(conn, ra_logado: int):
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Consultar Acervo")
        print("2. Realizar Empréstimo")
        print("3. Devolver Livro")
        print("4. Pagar Multa")
        print("5. Sair")

        opc = input("Escolha uma opção: ").strip()

        if opc == "1":
            consultar_acervo(conn)
        elif opc == "2":
            realizar_emprestimo(conn, ra_logado)
        elif opc == "3":
            devolver_livro(conn, ra_logado)
        elif opc == "4":
            pagar_multa(conn, ra_logado)
        elif opc == "5":
            print("👋 Saindo... Até mais!")
            break
        else:
            print("❌ Opção inválida.")


def main():
    garantir_banco_pronto()
    conn = conectar()
    try:
        ra_logado = login(conn)
        menu_principal(conn, ra_logado)
    finally:
        conn.close()


if __name__ == "__main__":
    main()