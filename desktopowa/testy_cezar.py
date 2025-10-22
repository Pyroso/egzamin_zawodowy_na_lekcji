from unittest import TestCase

from main import *

class TestCezar(TestCase):

    def test_dane_podstawowe(self):
        szyfr = Szyfr_cezara("abc", 3)
        wynik = szyfr.szyfrowanie_tekstu()
        self.assertEqual(wynik, "def")

    def test_zawijanie(self):
        szyfr = Szyfr_cezara("xyz", 3)
        wynik = szyfr.szyfrowanie_tekstu()
        self.assertEqual(wynik, "abc")

    def test_odszyfrowanie(self):
        szyfr = Szyfr_cezara("def", -3)
        wynik = szyfr.szyfrowanie_tekstu()
        self.assertEqual(wynik, "abc")

    def test_klucz_wiekszy_niz_dlugosc_alfabetu(self):
        szyfr = Szyfr_cezara("abc", 29)
        wynik = szyfr.szyfrowanie_tekstu()
        self.assertEqual(wynik, "def")

    def test_spacja(self):
        szyfr = Szyfr_cezara("ab cd", 2)
        wynik = szyfr.szyfrowanie_tekstu()
        self.assertEqual(wynik, "cd ef")