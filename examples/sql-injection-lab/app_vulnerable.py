"""
LABORATORIO DIDATICO — NAO USE EM PRODUCAO!

Este arquivo simula um login propositalmente vulneravel a SQL Injection
para fins de estudo e validacao da skill `vulnerability-analysis` do DIO Agent.
Todos os dados sao ficticios e vivem apenas em um banco SQLite em memoria.
"""

import sqlite3


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, perfil) VALUES (?, ?, ?)",
        ("admin", "senha_ficticia_lab_admin", "administrador"),
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password, perfil) VALUES (?, ?, ?)",
        ("estudante", "senha_ficticia_lab_user", "estudante"),
    )
    conn.commit()
    return conn


def autenticar_usuario(conn: sqlite3.Connection, username: str, password: str) -> dict | None:
    cursor = conn.cursor()

    # FALHA PROPOSITAL (CWE-89): concatenacao direta de entrada do usuario no SQL.
    query = (
        "SELECT id, username, perfil FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    row = cursor.fetchone()

    if row:
        return {"id": row[0], "username": row[1], "perfil": row[2]}
    return None


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    print("=== Laboratorio de Login (Versao Vulneravel) ===")
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    resultado = autenticar_usuario(conexao, usuario, senha)
    if resultado:
        print(f"Acesso permitido: {resultado['username']} (perfil: {resultado['perfil']})")
    else:
        print("Usuario ou senha invalidos.")
