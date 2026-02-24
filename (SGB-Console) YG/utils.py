def ler_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("❌ Entrada inválida. Digite um número inteiro.")


def ler_float(msg: str) -> float:
    while True:
        try:
            return float(input(msg).strip().replace(",", "."))
        except ValueError:
            print("❌ Entrada inválida. Digite um número (ex: 10.50).")