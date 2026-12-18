# Laboratório educacional: login VULNERÁVEL a SQL Injection
# O problema: o SQL é montado juntando o que a pessoa digitou.
# Se alguém digitar  ' OR '1'='1' --  como usuário, a consulta vira
# verdadeira para qualquer linha e o login é burlado.
import sqlite3

def login_vulneravel(usuario, senha):
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha-forte-de-teste')")
    # ERRADO: entrada do usuário colada direto no SQL.
    consulta = f"SELECT * FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    cursor.execute(consulta)
    return cursor.fetchone() is not None

if __name__ == "__main__":
    print("Login normal:", login_vulneravel("admin", "senha-forte-de-teste"))
    print("Tentativa de SQL Injection:", login_vulneravel("' OR '1'='1' --", "qualquer"))
