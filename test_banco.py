import unittest
from decimal import Decimal
from banco_Python_V2 import Banco, valor_monetario


class BancoTest(unittest.TestCase):
    def setUp(self):
        self.banco = Banco()
        self.banco.criar_usuario("demo-a", "Pessoa A")
        self.banco.criar_usuario("demo-b", "Pessoa B")
        self.a = self.banco.criar_conta("demo-a")
        self.b = self.banco.criar_conta("demo-b")

    def test_deposito_e_extrato(self):
        self.a.depositar("100,25")
        self.assertEqual(self.a.saldo, Decimal("100.25"))
        self.assertIn("Depósito", self.a.exibir_extrato())

    def test_saque_valido(self):
        self.a.depositar("100")
        self.a.sacar("20.50")
        self.assertEqual(self.a.saldo, Decimal("79.50"))
        self.assertEqual(self.a.numero_saques, 1)

    def test_saque_sem_saldo(self):
        with self.assertRaises(ValueError):
            self.a.sacar("1")
        self.assertEqual(self.a.saldo, 0)
        self.assertEqual(self.a.numero_saques, 0)

    def test_limite_de_valor(self):
        self.a.depositar("1000")
        with self.assertRaises(ValueError):
            self.a.sacar("500.01")
        self.assertEqual(self.a.saldo, Decimal("1000.00"))

    def test_limite_de_quantidade(self):
        self.a.depositar("100")
        for _ in range(3):
            self.a.sacar("10")
        with self.assertRaises(ValueError):
            self.a.sacar("10")
        self.assertEqual(self.a.saldo, Decimal("70.00"))

    def test_transferencia_entre_contas(self):
        self.a.depositar("100")
        self.a.transferir(self.b, "20")
        self.assertEqual(self.a.saldo, Decimal("80.00"))
        self.assertEqual(self.b.saldo, Decimal("20.00"))
        self.assertIn("enviada", self.a.exibir_extrato())
        self.assertIn("recebida", self.b.exibir_extrato())

    def test_transferencia_invalida_sem_alteracao(self):
        self.a.depositar("10")
        for destino, valor in [(self.a, "1"), (self.b, "20"), (self.b, "-1")]:
            with self.assertRaises(ValueError):
                self.a.transferir(destino, valor)
        self.assertEqual(self.a.saldo, Decimal("10.00"))
        self.assertEqual(self.b.saldo, Decimal("0.00"))

    def test_valores_invalidos(self):
        for valor in ("abc", "0", "-1", "1.001", "NaN", "Infinity", ""):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                valor_monetario(valor)

    def test_usuario_duplicado_e_conta_sem_usuario(self):
        with self.assertRaises(ValueError):
            self.banco.criar_usuario("DEMO-A", "Outro")
        with self.assertRaises(ValueError):
            self.banco.criar_conta("inexistente")

    def test_localizacao_conta(self):
        self.assertIs(self.banco.localizar_conta("1"), self.a)
        with self.assertRaises(ValueError):
            self.banco.localizar_conta("xyz")

    def test_contas_independentes_do_mesmo_usuario(self):
        outra = self.banco.criar_conta("demo-a")
        self.a.depositar("1")
        self.assertEqual(outra.saldo, Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
