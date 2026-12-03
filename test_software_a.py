import unittest
import software_a


class TestBebidas(unittest.TestCase):

    def setUp(self):
        software_a.bebidas.clear()

    def test_cadastrar_bebida_valida(self):
        sucesso, mensagem = software_a.cadastrar_bebida(
            "Guaraná", 7.50, 15
        )
        self.assertTrue(sucesso)

    def test_cadastrar_nome_vazio(self):
        sucesso, mensagem = software_a.cadastrar_bebida(
            "", 7.50, 15
        )
        self.assertFalse(sucesso)

    def test_cadastrar_preco_zero(self):
        sucesso, mensagem = software_a.cadastrar_bebida(
            "Suco", 0, 10
        )
        self.assertFalse(sucesso)

    def test_cadastrar_quantidade_negativa(self):
        sucesso, mensagem = software_a.cadastrar_bebida(
            "Suco", 5.00, -1
        )
        self.assertFalse(sucesso)

    def test_buscar_bebida_existente(self):
        software_a.cadastrar_bebida("Coca-Cola", 9.00, 10)
        bebida = software_a.buscar_bebida("Coca-Cola")
        self.assertIsNotNone(bebida)

    def test_vender_quantidade_zero(self):
        software_a.cadastrar_bebida("Fanta", 8.00, 10)
        sucesso, mensagem = software_a.vender_bebida("Fanta", 0)
        self.assertFalse(sucesso)


    def test_cadastrar_e_vender_bebida(self):
        software_a.cadastrar_bebida("Fanta", 8.00, 10)

        sucesso, mensagem = software_a.vender_bebida("Fanta", 3)

        self.assertTrue(sucesso)

        bebida = software_a.buscar_bebida("Fanta")
        self.assertEqual(bebida["quantidade"], 7)


if __name__ == "__main__":
    unittest.main()