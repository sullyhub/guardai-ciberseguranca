"""Exemplo INTENCIONALMENTE vulnerável para estudo local.

Não use em produção, não exponha na rede e não conecte a dados reais.
"""
import sqlite3

def create_database():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT, password TEXT)")
    db.execute("INSERT INTO users VALUES ('aluna_demo', 'senha-ficticia')")
    return db

def authenticate(db, username, password):
    # VULNERÁVEL: entrada controlada pelo usuário altera a instrução SQL.
    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    return db.execute(query).fetchone() is not None

if __name__ == "__main__":
    connection = create_database()
    username = input("Usuário de demonstração: ")
    password = input("Senha de demonstração: ")
    print("Login aceito." if authenticate(connection, username, password) else "Credenciais inválidas.")
    connection.close()
