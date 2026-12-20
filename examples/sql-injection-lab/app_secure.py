"""
LABORATORIO DIDATICO — VERSAO MITIGADA (SQL Injection corrigido).

Esta versao substitui a concatenacao direta de strings por consulta
parametrizada (prepared statement) e aplica hash de senha com salt usando
recursos nativos do Python (`hashlib.scrypt` e `hmac.compare_digest`).
Todos os dados sao ficticios e vivem apenas em um banco SQLite em memoria.
"""

import hashlib
import hmac
import secrets
import sqlite3


def gerar_hash_senha(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return salt, digest


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )

    for username, password, perfil in [
        ("admin", "senha_ficticia_lab_admin", "administrador"),
        ("estudante", "senha_ficticia_lab_user", "estudante"),
    ]:
        salt, digest = gerar_hash_senha(password)
        cursor.execute(
            """
            INSERT INTO usuarios (username, password_salt, password_hash, perfil)
            VALUES (?, ?, ?, ?)
            """,
            (username, salt, digest, perfil),
        )

    conn.commit()
    return conn


def autenticar_usuario(conn: sqlite3.Connection, username: str, password: str) -> dict | None:
    if not isinstance(username, str) or not isinstance(password, str):
        return None

    username_limpo = username.strip()
    if not username_limpo or not password:
        return None

    cursor = conn.cursor()

    # MITIGACAO (CWE-89): consulta parametrizada com placeholder `?`.
    # A entrada do usuario e tratada estritamente como dado, nunca como SQL.
    cursor.execute(
        "SELECT id, username, password_salt, password_hash, perfil FROM usuarios WHERE username = ?",
        (username_limpo,),
    )
    row = cursor.fetchone()
    if not row:
        return None

    user_id, found_user, salt, stored_hash, perfil = row
    _, candidate_hash = gerar_hash_senha(password, salt=salt)

    if hmac.compare_digest(stored_hash, candidate_hash):
        return {"id": user_id, "username": found_user, "perfil": perfil}
    return None


if __name__ == "__main__":
    conexao = criar_banco_memoria()
    print("=== Laboratorio de Login (Versao Mitigada) ===")
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    resultado = autenticar_usuario(conexao, usuario, senha)
    if resultado:
        print(f"Acesso permitido: {resultado['username']} (perfil: {resultado['perfil']})")
    else:
        print("Usuario ou senha invalidos.")
