"""Demonstração local de login com consulta SQL parametrizada.

Banco SQLite em memória e conta fictícia. Não abre portas de rede.
Este exemplo é didático; aplicações reais devem armazenar hashes de senha.
"""
import sqlite3

def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("aluna_demo", "senha-ficticia"),
    )
    return connection

def authenticate(connection, username, password):
    cursor = connection.execute(
        "SELECT id FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    return cursor.fetchone() is not None

if __name__ == "__main__":
    db = create_database()
    username = input("Usuário de demonstração: ")
    password = input("Senha de demonstração: ")
    print("Login aceito." if authenticate(db, username, password) else "Credenciais inválidas.")
    db.close()
