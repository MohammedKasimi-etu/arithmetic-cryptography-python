class Chiffreur:
    def __init__(self, KeyLeft, KeyRight):
        """Initialise le Chiffreur avec les clés gauche et droite."""
        self.KeyLeft = KeyLeft
        self.KeyRight = KeyRight
        self.KeyLeft_actuelle = KeyLeft
        self.KeyRight_actuelle = KeyRight

    def reinitialiser_cles(self):
        """Réinitialise les clés à leur état initial."""
        self.KeyLeft_actuelle = self.KeyLeft
        self.KeyRight_actuelle = self.KeyRight

    def _dechiffrer_lettre(self, lettre_chiffree):
        """Déchiffre une seule lettre."""
        if lettre_chiffree in self.KeyLeft_actuelle:
            index = self.KeyLeft_actuelle.index(lettre_chiffree)
            if 0 <= index < len(self.KeyRight_actuelle):
                return self.KeyRight_actuelle[index]
        return None

    def _chiffrer_lettre(self, lettre_claire):
        """Chiffre une seule lettre."""
        if lettre_claire in self.KeyRight_actuelle:
            index = self.KeyRight_actuelle.index(lettre_claire)
            if 0 <= index < len(self.KeyLeft_actuelle):
                return self.KeyLeft_actuelle[index]
        return None

    def _permutation_circulaire_gauche(self, lettre_chiffree):
        """Effectue une permutation circulaire sur KeyLeft."""
        if lettre_chiffree in self.KeyLeft_actuelle:
            index = self.KeyLeft_actuelle.index(lettre_chiffree)
            return self.KeyLeft_actuelle[index:] + self.KeyLeft_actuelle[:index]
        return self.KeyLeft_actuelle

    def _remplacer_par_espace(self, cle, index):
        """Remplace le caractère à l'index par un espace et retourne la lettre."""
        if 0 <= index < len(cle):
            lettre_memorisee = cle[index]
            return cle[:index] + " " + cle[index + 1:], lettre_memorisee
        return cle, None

    def _decaler_indices_2_a_13(self, cle):
        """Décale les indices 2 à 13 dans la clé."""
        if len(cle) >= 14:
            return cle[:1] + cle[2:13] + cle[13:14] + " " + cle[14:]
        return cle

    def _reinserer_lettre(self, cle, lettre_memorisee):
        """Réinsère une lettre à la position de l'espace."""
        if " " in cle:
            index_espace = cle.index(" ")
            return cle[:index_espace] + lettre_memorisee + cle[index_espace + 1:]
        return cle

    def _permuter_KeyLeft(self, lettre_chiffree):
        """Permute KeyLeft en fonction de la lettre chiffrée."""
        self.KeyLeft_actuelle = self._permutation_circulaire_gauche(lettre_chiffree)
        self.KeyLeft_actuelle, lettre_memorisee = self._remplacer_par_espace(self.KeyLeft_actuelle, 1)
        self.KeyLeft_actuelle = self._decaler_indices_2_a_13(self.KeyLeft_actuelle)
        self.KeyLeft_actuelle = self._reinserer_lettre(self.KeyLeft_actuelle, lettre_memorisee)
        return self.KeyLeft_actuelle

    def _permutation_circulaire_droite(self, lettre):
        """Effectue une permutation circulaire sur KeyRight."""
        if lettre in self.KeyRight_actuelle:
            index = self.KeyRight_actuelle.index(lettre)
            return self.KeyRight_actuelle[index + 1:] + self.KeyRight_actuelle[:index + 1]
        return self.KeyRight_actuelle

    def _decaler_indices_3_a_13_droite(self, cle):
        """Décale les indices 3 à 13 dans KeyRight."""
        if len(cle) >= 14:
            return cle[:2] + cle[3:14] + " " + cle[14:]
        return cle

    def _permuter_KeyRight(self, lettre):
        """Permute KeyRight en fonction de la lettre déchiffrée."""
        self.KeyRight_actuelle = self._permutation_circulaire_droite(lettre)
        self.KeyRight_actuelle, lettre_memorisee = self._remplacer_par_espace(self.KeyRight_actuelle, 2)
        self.KeyRight_actuelle = self._decaler_indices_3_a_13_droite(self.KeyRight_actuelle)
        self.KeyRight_actuelle = self._reinserer_lettre(self.KeyRight_actuelle, lettre_memorisee)
        return self.KeyRight_actuelle

    def valider_entree(self, texte_clair):
        """Valide que tous les caractères de texte_clair sont dans KeyRight."""
        return all(c in self.KeyRight for c in texte_clair)

    def chiffrer_texte(self, texte_clair):
        """Chiffre le texte en entrée."""
        if not self.valider_entree(texte_clair):
            raise ValueError("Le texte en clair contient des lettres absentes de la clé droite")

        self.reinitialiser_cles()
        resultat = []
        for lettre_claire in texte_clair:
            lettre_chiffree = self._chiffrer_lettre(lettre_claire)
            if lettre_chiffree:
                resultat.append(lettre_chiffree)
                self._permuter_KeyLeft(lettre_chiffree)
                self._permuter_KeyRight(lettre_claire)
            else:
                resultat.append("?")
        return "".join(resultat), self.KeyLeft_actuelle, self.KeyRight_actuelle

    def dechiffrer_texte(self, texte_chiffre):
        """Déchiffre le texte en entrée."""
        self.reinitialiser_cles()
        resultat = []
        for lettre_chiffree in texte_chiffre:
            lettre_dechiffree = self._dechiffrer_lettre(lettre_chiffree)
            if lettre_dechiffree:
                resultat.append(lettre_dechiffree)
                self._permuter_KeyLeft(lettre_chiffree)
                self._permuter_KeyRight(lettre_dechiffree)
            else:
                resultat.append("?")
        return "".join(resultat), self.KeyLeft_actuelle, self.KeyRight_actuelle


# Test
if __name__ == "__main__":
    # Données initiales
    KeyLeft = "ALZBHGUWIEFJCDYNMQRVKPTOXS"
    KeyRight = "TWXLPRDZMNUGSAQKJHEBCIFYVO"
    texte_clair = "UNPROJETPYTHONPOURAPPRENDRELARITHMETIQUE"
    texte_chiffre = "FIZZEFCCJMVQMEHYWAIASICNKHBXAYGSEOXPOXTY"

    try:
        chiffreur = Chiffreur(KeyLeft, KeyRight)

        # Chiffrement
        texte_chiffre_resultat, _, _ = chiffreur.chiffrer_texte(texte_clair)
        print(f"Texte chiffré : {texte_chiffre_resultat}")

        # Déchiffrement
        texte_dechiffre, _, _ = chiffreur.dechiffrer_texte(texte_chiffre)
        print(f"Texte déchiffré : {texte_dechiffre}")
    except Exception as e:
        print(f"Erreur globale : {e}")