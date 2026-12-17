import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from agent import app


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "usuarios.db"
        with closing(sqlite3.connect(self.database_path)) as conexao:
            conexao.execute(
                "CREATE TABLE usuarios "
                "(username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password_hash) VALUES (?, ?)",
                ("aluna", app.gerar_hash_senha("senha-segura")),
            )
            conexao.commit()
        self.database_patch = patch.object(app, "DATABASE_PATH", self.database_path)
        self.database_patch.start()

    def tearDown(self):
        self.database_patch.stop()
        self.temp_dir.cleanup()

    def test_login_com_senha_correta_e_permitido(self):
        self.assertEqual(app.fazer_login("aluna", "senha-segura"), "Acesso Permitido!")

    def test_login_com_senha_incorreta_e_negado(self):
        self.assertEqual(app.fazer_login("aluna", "senha-errada"), "Acesso Negado")

    def test_username_com_aspas_nao_altera_a_consulta(self):
        self.assertEqual(app.fazer_login("aluna'", "senha-segura"), "Acesso Negado")

    def test_hash_gerado_pode_ser_verificado_com_argon2(self):
        senha_hash = app.gerar_hash_senha("senha-segura")
        self.assertTrue(app.password_hasher.verify(senha_hash, "senha-segura"))

    def test_hash_invalido_nao_permite_login(self):
        with closing(sqlite3.connect(self.database_path)) as conexao:
            conexao.execute(
                "UPDATE usuarios SET password_hash = ? WHERE username = ?",
                ("valor-invalido", "aluna"),
            )
            conexao.commit()
        self.assertEqual(app.fazer_login("aluna", "senha-segura"), "Acesso Negado")


if __name__ == "__main__":
    unittest.main()
