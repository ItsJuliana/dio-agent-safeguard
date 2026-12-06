import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path


BANCO_DE_DADOS = Path(__file__).with_name("banco_de_dados.db")
SCRYPT_N = 2**14
SCRYPT_R = 8
SCRYPT_P = 1
TAMANHO_SALT = 16
TAMANHO_HASH = 32
TAMANHO_MAXIMO_SENHA = 1024


def gerar_hash_senha(senha):
    """Gera o valor que deve ser armazenado na coluna usuarios.password."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")

    senha_bytes = senha.encode("utf-8")
    if len(senha_bytes) > TAMANHO_MAXIMO_SENHA:
        raise ValueError("A senha excede o tamanho máximo permitido.")

    salt = secrets.token_bytes(TAMANHO_SALT)
    digest = hashlib.scrypt(
        senha_bytes,
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=TAMANHO_HASH,
    )
    return f"scrypt${salt.hex()}${digest.hex()}"


def _verificar_hash_senha(senha, valor_armazenado):
    if not isinstance(senha, str) or not isinstance(valor_armazenado, str):
        return False

    senha_bytes = senha.encode("utf-8")
    if len(senha_bytes) > TAMANHO_MAXIMO_SENHA:
        return False

    try:
        algoritmo, salt_hex, digest_hex = valor_armazenado.split("$")
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
    except ValueError:
        return False

    if (
        algoritmo != "scrypt"
        or len(salt) != TAMANHO_SALT
        or len(digest_armazenado) != TAMANHO_HASH
    ):
        return False

    digest_calculado = hashlib.scrypt(
        senha_bytes,
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=TAMANHO_HASH,
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not usuario.strip():
        return "Acesso Negado."

    with closing(sqlite3.connect(BANCO_DE_DADOS)) as conexao:
        cursor = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        registro = cursor.fetchone()

    if registro and _verificar_hash_senha(senha, registro[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."