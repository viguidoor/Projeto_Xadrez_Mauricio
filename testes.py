"""Testes automatizados do tabuleiro, das peças, das capturas e dos turnos.

Execute: python -m unittest -v testes.py
"""
import unittest

from tabuleiro import criar_tabuleiro, posicao_valida
from pecas_linha import (
    caminho_livre, movimento_torre, movimento_bispo, movimento_dama,
)
from peao import movimento_peao, controlar_turno, trocar_turno
from capturas import movimento_rei, movimento_cavalo, captura_permitida, capturar_peca


def tabuleiro_vazio() -> list:
    # Cria uma matriz 8x8 apenas com casas vazias.
    return [["#" for _ in range(8)] for _ in range(8)]


class TestesTabuleiro(unittest.TestCase):
    def test_tamanho_tabuleiro(self):
        tabuleiro = criar_tabuleiro()
        self.assertEqual(len(tabuleiro), 8)
        for linha in tabuleiro:
            self.assertEqual(len(linha), 8)

    def test_limites_tabuleiro(self):
        self.assertTrue(posicao_valida(0, 0))
        self.assertTrue(posicao_valida(7, 7))
        self.assertFalse(posicao_valida(8, 0))
        self.assertFalse(posicao_valida(0, -1))


class TestesPecasLinha(unittest.TestCase):
    def test_caminho_livre(self):
        tabuleiro = tabuleiro_vazio()
        self.assertTrue(caminho_livre(tabuleiro, 0, 0, 0, 7))
        tabuleiro[0][3] = "p"
        self.assertFalse(caminho_livre(tabuleiro, 0, 0, 0, 7))

    def test_torre_movimentos_validos(self):
        tabuleiro = tabuleiro_vazio()
        self.assertTrue(movimento_torre(tabuleiro, 4, 4, 4, 0))
        self.assertTrue(movimento_torre(tabuleiro, 4, 4, 0, 4))

    def test_torre_movimentos_invalidos(self):
        tabuleiro = tabuleiro_vazio()
        self.assertFalse(movimento_torre(tabuleiro, 4, 4, 5, 5))
        self.assertFalse(movimento_torre(tabuleiro, 4, 4, 4, 4))

    def test_torre_obstruida(self):
        tabuleiro = criar_tabuleiro()
        # A torre branca não passa pelo próprio peão.
        self.assertFalse(movimento_torre(tabuleiro, 7, 0, 4, 0))

    def test_bispo_movimentos_validos(self):
        tabuleiro = tabuleiro_vazio()
        self.assertTrue(movimento_bispo(tabuleiro, 4, 4, 1, 1))
        self.assertTrue(movimento_bispo(tabuleiro, 4, 4, 7, 1))

    def test_bispo_movimentos_invalidos(self):
        tabuleiro = tabuleiro_vazio()
        self.assertFalse(movimento_bispo(tabuleiro, 4, 4, 4, 6))
        self.assertFalse(movimento_bispo(tabuleiro, 4, 4, 6, 5))

    def test_bispo_obstruido(self):
        tabuleiro = criar_tabuleiro()
        self.assertFalse(movimento_bispo(tabuleiro, 7, 2, 4, 5))

    def test_dama_movimentos(self):
        tabuleiro = tabuleiro_vazio()
        self.assertTrue(movimento_dama(tabuleiro, 4, 4, 4, 0))
        self.assertTrue(movimento_dama(tabuleiro, 4, 4, 1, 7))
        self.assertFalse(movimento_dama(tabuleiro, 4, 4, 6, 5))

    def test_dama_obstruida(self):
        tabuleiro = criar_tabuleiro()
        self.assertFalse(movimento_dama(tabuleiro, 7, 3, 5, 3))


class TestesPeao(unittest.TestCase):
    def test_peao_uma_e_duas_casas(self):
        tabuleiro = criar_tabuleiro()
        self.assertTrue(movimento_peao(tabuleiro, (6, 4), (5, 4)))
        self.assertTrue(movimento_peao(tabuleiro, (6, 4), (4, 4)))
        self.assertTrue(movimento_peao(tabuleiro, (1, 4), (3, 4)))

    def test_peao_movimentos_invalidos(self):
        tabuleiro = criar_tabuleiro()
        self.assertFalse(movimento_peao(tabuleiro, (6, 4), (3, 4)))
        self.assertFalse(movimento_peao(tabuleiro, (6, 4), (7, 4)))
        self.assertFalse(movimento_peao(tabuleiro, (6, 4), (5, 5)))

    def test_peao_bloqueado(self):
        tabuleiro = criar_tabuleiro()
        tabuleiro[5][4] = "p"
        self.assertFalse(movimento_peao(tabuleiro, (6, 4), (5, 4)))
        self.assertFalse(movimento_peao(tabuleiro, (6, 4), (4, 4)))

    def test_peao_captura_diagonal(self):
        tabuleiro = criar_tabuleiro()
        tabuleiro[5][5] = "p"
        self.assertTrue(movimento_peao(tabuleiro, (6, 4), (5, 5)))
        tabuleiro[5][5] = "C"
        self.assertFalse(movimento_peao(tabuleiro, (6, 4), (5, 5)))


class TestesTurnos(unittest.TestCase):
    def test_controlar_turno(self):
        tabuleiro = criar_tabuleiro()
        self.assertTrue(controlar_turno(tabuleiro, (6, 0), "B"))
        self.assertFalse(controlar_turno(tabuleiro, (1, 0), "B"))
        self.assertTrue(controlar_turno(tabuleiro, (1, 0), "P"))
        self.assertFalse(controlar_turno(tabuleiro, (4, 4), "B"))

    def test_trocar_turno(self):
        self.assertEqual(trocar_turno("B"), "P")
        self.assertEqual(trocar_turno("P"), "B")


class TestesReiCavaloCapturas(unittest.TestCase):
    def test_rei(self):
        self.assertTrue(movimento_rei((4, 4), (5, 5)))
        self.assertFalse(movimento_rei((4, 4), (6, 4)))
        self.assertFalse(movimento_rei((7, 4), (8, 4)))

    def test_cavalo(self):
        self.assertTrue(movimento_cavalo((7, 1), (5, 2)))
        self.assertFalse(movimento_cavalo((4, 4), (6, 6)))
        self.assertFalse(movimento_cavalo((7, 1), (8, 3)))

    def test_captura_adversario(self):
        tabuleiro = tabuleiro_vazio()
        tabuleiro[4][4] = "R"
        tabuleiro[5][5] = "p"
        self.assertTrue(capturar_peca(tabuleiro, (4, 4), (5, 5)))
        self.assertEqual(tabuleiro[5][5], "R")
        self.assertEqual(tabuleiro[4][4], "#")

    def test_nao_captura_mesma_cor(self):
        tabuleiro = criar_tabuleiro()
        self.assertFalse(captura_permitida(tabuleiro, (7, 4), (6, 4)))
        self.assertFalse(capturar_peca(tabuleiro, (7, 4), (6, 4)))
        self.assertEqual(tabuleiro[6][4], "P")


if __name__ == "__main__":
    unittest.main()
