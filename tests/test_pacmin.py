import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Pacmin"))
from pacmin import PacminError, obter_pacotes


class ObterPacotesTests(unittest.TestCase):
    def test_empty_optional_queries_without_stderr_are_not_errors(self):
        comandos = (
            ["pacman", "-Qu"],
            ["pacman", "-Qdt"],
            ["pacman", "-Qem"],
            ["pacman", "-Quq"],
            ["pacman", "-Qdtq"],
            ["pacman", "-Qemq"],
        )
        resultado = SimpleNamespace(returncode=1, stdout="", stderr="")

        with patch("pacmin.subprocess.run", return_value=resultado):
            for comando in comandos:
                with self.subTest(comando=comando):
                    self.assertEqual(obter_pacotes(comando), [])

    def test_optional_query_no_packages_message_is_not_an_error(self):
        resultado = SimpleNamespace(
            returncode=1,
            stdout="",
            stderr="error: no packages found",
        )

        with patch("pacmin.subprocess.run", return_value=resultado):
            self.assertEqual(obter_pacotes(["pacman", "-Qu"]), [])

    def test_other_pacman_errors_are_preserved(self):
        resultado = SimpleNamespace(
            returncode=1, stdout="", stderr="error: failed to synchronize database"
        )

        with patch("pacmin.subprocess.run", return_value=resultado):
            with self.assertRaisesRegex(PacminError, "failed to synchronize database"):
                obter_pacotes(["pacman", "-Quq"])


if __name__ == "__main__":
    unittest.main()
