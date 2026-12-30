"""Tests simples du projet d'arithmétique."""

import unittest
from unittest.mock import Mock, patch
from arith1 import ChiffreurVague as VagueGrille
from arith2 import Chiffreur
from arith3 import ChiffreurVague as VagueListes


class TestChiffrementVague(unittest.TestCase):
    def test_exemple_classique(self):
        for classe in (VagueGrille, VagueListes):
            chiffreur = classe(3, 0)
            self.assertEqual(chiffreur.chiffrer("WEAREDISCOVEREDFLEEATONCE"),
                             "WECRLTEERDSOEEFEAOCAIVDEN")
            self.assertEqual(chiffreur.dechiffrer("WECRLTEERDSOEEFEAOCAIVDEN"),
                             "WEAREDISCOVEREDFLEEATONCE")

    def test_retour_avec_tous_les_decalages(self):
        for n in range(2, 9):
            for decalage in range(2 * n - 2):
                for classe in (VagueGrille, VagueListes):
                    with self.subTest(n=n, decalage=decalage, classe=classe):
                        chiffreur = classe(n, decalage)
                        texte = "BONJOUR LE MONDE"
                        self.assertEqual(chiffreur.dechiffrer(chiffreur.chiffrer(texte)),
                                         "BONJOURLEMONDE")

    def test_variantes_coherentes(self):
        texte = "ALGORITHMESDECHIFFREMENT"
        for n in range(2, 9):
            for decalage in range(2 * n - 2):
                with self.subTest(n=n, decalage=decalage):
                    self.assertEqual(VagueGrille(n, decalage).chiffrer(texte),
                                     VagueListes(n, decalage).chiffrer(texte))

    def test_texte_vide(self):
        for classe in (VagueGrille, VagueListes):
            chiffreur = classe(4, 1)
            self.assertEqual(chiffreur.chiffrer(""), "")
            self.assertEqual(chiffreur.dechiffrer(""), "")

    def test_parametres_invalides(self):
        for classe in (VagueGrille, VagueListes):
            for n, decalage in ((1, 0), (3, -1), (3, 4)):
                with self.assertRaises(ValueError):
                    classe(n, decalage)

    def test_grille_visuelle(self):
        chiffreur = VagueGrille(3, 0)
        self.assertEqual(chiffreur.afficher_vague("ABCDE"),
                         "A   E\n B D \n  C  ")

    def test_normalisation(self):
        self.assertEqual(VagueGrille(3, 0).dechiffrer(
            VagueGrille(3, 0).chiffrer("Bonjour 2026!")), "BONJOUR2026!")
        self.assertEqual(VagueListes(3, 0).dechiffrer(
            VagueListes(3, 0).chiffrer("Bonjour 2026!")), "BONJOUR")


    def test_visualisation_utilise_la_fenetre_parent(self):
        parent = Mock()
        chiffreur = VagueListes(3, 0)
        with patch("arith3.tk.Toplevel") as toplevel, \
                patch("arith3.tk.Canvas") as canvas, \
                patch("arith3.tk.Button"):
            chiffreur.montrer_vagues_fenetre("ABC", parent)
            toplevel.assert_called_once_with(parent)
            self.assertEqual(canvas.return_value.create_text.call_count, 3)


class TestDeuxAlphabets(unittest.TestCase):
    def setUp(self):
        self.chiffreur = Chiffreur("ALZBHGUWIEFJCDYNMQRVKPTOXS",
                                  "TWXLPRDZMNUGSAQKJHEBCIFYVO")

    def test_chiffrement_exemple(self):
        texte = "UNPROJETPYTHONPOURAPPRENDRELARITHMETIQUE"
        chiffre, _, _ = self.chiffreur.chiffrer_texte(texte)
        self.assertEqual(chiffre, "FIZZEFCCJMVQMEHYWAIASICNKHBXAYGSEOXPOXTY")
        self.assertEqual(self.chiffreur.dechiffrer_texte(chiffre)[0], texte)

    def test_reinitialisation(self):
        chiffre, gauche, droite = self.chiffreur.chiffrer_texte("BONJOUR")
        self.assertEqual(self.chiffreur.chiffrer_texte("BONJOUR"),
                         (chiffre, gauche, droite))
        self.assertEqual(self.chiffreur.dechiffrer_texte(chiffre)[0], "BONJOUR")

    def test_texte_invalide(self):
        with self.assertRaises(ValueError):
            self.chiffreur.chiffrer_texte("BONJOUR 2026")


if __name__ == "__main__":
    unittest.main()
