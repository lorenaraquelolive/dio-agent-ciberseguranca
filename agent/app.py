import hashlib
import hmac
import sqlite3

DB_PATH = "banco_de_dados.db"


def verificar_senha(senha_fornecida: str, hash_armazenado: str) -> bool:
    """
    Espera o formato armazenado no banco: 'salt_hex$hash_hex'.
    """
    try:
        salt_hex, digest_hex = hash_armazenado.split("$", 1)
    except ValueError:
        return False

    salt = bytes.fromhex(salt_hex)
    hash_calculado = hashlib.scrypt(
        senha_fornecida.encode("utf-8"),
        salt=salt,
        n=16384,
        r=8,
        p=1,
    ).hex()

    # Comparação em tempo constante para mitigar timing attacks
    return hmac.compare_digest(hash_calculado, digest_hex)


def fazer_login(usuario: str, senha: str) -> str:
    query = "SELECT password_hash FROM usuarios WHERE username = ?"

    with sqlite3.connect(DB_PATH) as conexao:
        cursor = conexao.cursor()
        # Parâmetros passados separadamente: o driver trata como dado, nunca como código SQL
        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"

    return "Acesso Negado!"