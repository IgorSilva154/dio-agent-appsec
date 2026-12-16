import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")

    conexao.execute("""
        CREATE TABLE usuarios (
            usuario TEXT,
            senha TEXT
        )
    """)

    conexao.executemany(
        "INSERT INTO usuarios VALUES (?, ?)",
        [
            ("admin", "senha-demo"),
            ("visitante", "visitante-demo")
        ]
    )

    return conexao


def login(conexao, usuario, senha):
    # VULNERAVEL: concatenação dos dados na consulta SQL
    consulta = (
        "SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )

    print("\nConsulta montada:", consulta)

    return conexao.execute(consulta).fetchone()


if __name__ == "__main__":
    banco = criar_banco()

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    resultado = login(banco, usuario, senha)

    if resultado:
        print("Login realizado:", resultado[0])
    else:
        print("Acesso negado.")
