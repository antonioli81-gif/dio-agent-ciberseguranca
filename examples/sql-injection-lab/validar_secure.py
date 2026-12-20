"""Teste de revalidacao do app_secure.py (laboratorio local, dados ficticios)."""

import sys
sys.path.insert(0, "examples/sql-injection-lab")

import app_secure as s

conn = s.criar_banco_memoria()
results = []


def check(nome, esperado, obtido):
    ok = esperado == obtido
    results.append((nome, ok, obtido))


# 1. Login legitimo funciona
r = s.autenticar_usuario(conn, "admin", "senha_ficticia_lab_admin")
check("login legítimo admin", True, r is not None and r["perfil"] == "administrador")

# 2. Senha errada com usuario valido
check("senha errada nega acesso", None,
      s.autenticar_usuario(conn, "admin", "senha_errada"))

# 3. Tentativa de injecao no usuario (seeding do usuario valido)
check("injecao no usuario nega acesso", None,
      s.autenticar_usuario(conn, "admin' OR '1'='1", "qualquer_coisa"))

# 4. Comentario SQL no fim do usuario
check("comentario SQL no usuario nega acesso", None,
      s.autenticar_usuario(conn, "admin'--", "qualquer_coisa"))

# 5. Injecao na senha (usuario valido, senha maliciosa)
check("injecao na senha nega acesso", None,
      s.autenticar_usuario(conn, "admin", "' OR '1'='1"))

# 6. Injection que tentaria virar consulta em bloco / UNION
check("UNION nega acesso", None,
      s.autenticar_usuario(conn, "' UNION SELECT 1,'admin','administrador' --", "x"))

# 7. Nao vazio mas sem usuario
check("usuario inexistente nega acesso", None,
      s.autenticar_usuario(conn, "naoexiste", "senha_errada"))

# 8. Entrada nao-string
check("entrada nao-string nega acesso", None,
      s.autenticar_usuario(conn, 123, "x"))

# 9. Armazenamento: senha nao deve existir em texto puro no banco
cursor = conn.cursor()
cursor.execute("SELECT username, password_salt, password_hash, perfil FROM usuarios")
linhas = cursor.fetchall()
senhas_ficticias = {"senha_ficticia_lab_admin", "senha_ficticia_lab_user"}
vazou = []
for usuario, salt, digest, perfil in linhas:
    for senha in senhas_ficticias:
        if senha.encode() in salt or senha.encode() in digest:
            vazou.append(usuario)
    # hash deve ter saida do scrypt (32 bytes por padrao) e salt aleatorio
check("senha nao em texto puro no banco", [], vazou)
check("salt tem 16 bytes", 16, len(linhas[0][1]))
check("hash scrypt tem 64 bytes (padrao)", 64, len(linhas[0][2]))

# 10. Salt unico por usuario
check("salt unico por usuario", 2, len({str(l[1]) for l in linhas}))

# 11. Resultado nao deve expor segredo (nem hash nem senha)
r = s.autenticar_usuario(conn, "admin", "senha_ficticia_lab_admin")
check("resultado nao expoe segredo", {"id", "username", "perfil"}, set(r or {}))

print(f"{'Teste':<42} {'Resultado':<12} Valor")
print("-" * 80)
falhas = 0
for nome, ok, valor in results:
    print(f"{nome:<42} {'PASS' if ok else 'FAIL':<12} {valor!r}")
    if not ok:
        falhas += 1
print("-" * 80)
print(f"Total: {len(results)} testes, {falhas} falhas")