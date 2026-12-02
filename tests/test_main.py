import unittest

from src.main import mensagem_boas_vindas


class TestMain(unittest.TestCase):
    def test_mensagem_boas_vindas(self):
        self.assertEqual(mensagem_boas_vindas(), "Hello World - Robô no Labirinto")


if __name__ == "__main__":
    unittest.main()
