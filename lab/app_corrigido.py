# Laboratório educacional: login CORRIGIDO com consulta parametrizada
# A correção: os valores vão separados do SQL, com marcadores (?).
# O banco trata a entrada sempre como dado, nunca como comando,
# então a tentativa de SQL Injection não funciona mais.
import sqlite3

def login_seguro(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-de-teste')")
    # CERTO: consulta parametrizada, entrada separada do comando.
    cursor.execute(
        "SELECT * FROM usuarios WHERE nome = ? AND senha = ?",
        (usuario, senha),
    )
    return cursor.fetchone() is not None

if __name__ == "__main__":
    print("Login normal:", login_seguro("admin", "senha-forte-de-teste"))
    print("Tentativa de SQL Injection:", login_seguro("' OR '1'='1' --", "qualquer"))
