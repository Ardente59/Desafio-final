import sqlite3
from contextlib import closing

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError

DATABASE_PATH = "banco_de_dados.db"
password_hasher = PasswordHasher()


def gerar_hash_senha(senha: str) -> str:
    """Gera um hash Argon2id para armazenar no banco, nunca a senha em texto puro."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")
    return password_hasher.hash(senha)


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado"

    with closing(sqlite3.connect(DATABASE_PATH)) as conexao:
        resultado = conexao.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        ).fetchone()

    if resultado is None:
        return "Acesso Negado"

    try:
        password_hasher.verify(resultado[0], senha)
    except (InvalidHashError, VerificationError):
        return "Acesso Negado"

    return "Acesso Permitido!"
