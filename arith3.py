import tkinter as tk
from tkinter import messagebox, ttk

class ChiffreurVague:
    def __init__(self, n, decalage):
        # On vérifie que tout est en ordre
        if n < 2:
            raise ValueError("Il faut au moins 2 lignes pour faire des vagues !")
        if decalage < 0 or decalage > 2 * n - 3:
            raise ValueError(f"Le décalage doit être entre 0 et {2 * n - 3}, sinon ça déborde !")
        self.__n = n  # Nombre de lignes, bien caché
        self.__decalage = decalage  # Décalage de départ, en sécurité

    def __nettoyer_texte(self, texte):
        # On garde juste les lettres et tout en majuscules
        return ''.join(c.upper() for c in texte if c.isalpha())

    def __faire_vagues(self, longueur):
        # On crée le motif des vagues, comme une danse
        positions = []
        if self.__decalage < self.__n:
            ligne = self.__decalage
            direction = 1
        else:
            ligne = 2 * self.__n - 2 - self.__decalage
            direction = -1
        for _ in range(longueur):
            positions.append(ligne)
            if ligne == 0:
                direction = 1  # Vers le bas
            elif ligne == self.__n - 1:
                direction = -1  # Vers le haut
            ligne += direction
        return positions

    def chiffrer(self, texte):
        texte = self.__nettoyer_texte(texte)
        if not texte:
            return ""  # Rien à chiffrer, on passe

        # On fait les vagues et on place les lettres
        positions = self.__faire_vagues(len(texte))
        lignes = [[] for _ in range(self.__n)]
        for i, caractere in enumerate(texte):
            lignes[positions[i]].append(caractere)

        # On lit tout pour faire le texte chiffré
        return ''.join(''.join(ligne) for ligne in lignes)

    def dechiffrer(self, texte):
        texte = self.__nettoyer_texte(texte)
        if not texte:
            return ""  # Rien à déchiffrer, on passe

        # On refait les vagues
        positions = self.__faire_vagues(len(texte))

        # On compte les lettres par ligne
        compte = [positions.count(i) for i in range(self.__n)]

        # On remet les lettres dans les lignes
        lignes = []
        debut = 0
        for nb in compte:
            lignes.append(list(texte[debut:debut + nb]))
            debut += nb

        # On lit dans l'ordre des vagues
        resultat = []
        for ligne in positions:
            if lignes[ligne]:
                resultat.append(lignes[ligne].pop(0))
        return ''.join(resultat)

    def montrer_vagues_console(self, texte):
        texte = self.__nettoyer_texte(texte)
        if not texte:
            print("Pas de texte à montrer, désolé !")
            return

        # On fait une grille vide
        lignes = [[' ' for _ in range(len(texte))] for _ in range(self.__n)]
        positions = self.__faire_vagues(len(texte))

        # On place les lettres
        for i, caractere in enumerate(texte):
            lignes[positions[i]][i] = caractere

        # On affiche, bien aligné
        for ligne in lignes:
            print(' '.join(ligne))

    def montrer_vagues_fenetre(self, texte, fenetre):
        texte = self.__nettoyer_texte(texte)
        if not texte:
            messagebox.showwarning("Oups", "Pas de texte à montrer !", parent=fenetre)
            return

        # On génère le motif
        positions = self.__faire_vagues(len(texte))

        # Nouvelle fenêtre pour les vagues
        fenetre_vagues = tk.Toplevel(fenetre)
        fenetre_vagues.title("Mes vagues en action")
        fenetre_vagues.configure(bg="#f0f4f8")

        # Canvas avec un fond doux
        canvas = tk.Canvas(fenetre_vagues, width=len(texte) * 20 + 20, height=self.__n * 30 + 20, bg="white", highlightthickness=1, highlightbackground="#d1d9e6")
        canvas.pack(padx=10, pady=10)

        # On place les lettres avec une police sympa
        for i, caractere in enumerate(texte):
            ligne = positions[i]
            canvas.create_text(i * 20 + 20, ligne * 30 + 20, text=caractere, font=("Helvetica", 12, "bold"), fill="#2c3e50")

        # Bouton pour fermer
        tk.Button(fenetre_vagues, text="Fermer", command=fenetre_vagues.destroy, bg="#e74c3c", fg="white", font=("Helvetica", 10, "bold"), relief="flat").pack(pady=5)

class AppliChiffrement:
    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.fenetre.title("Chiffrement en vagues ✨")
        self.fenetre.configure(bg="#f0f4f8")
        self.fenetre.geometry("600x500")

        # Style pour les widgets
        style = ttk.Style()
        style.configure("TLabel", background="#f0f4f8", font=("Helvetica", 12))
        style.configure("TEntry", font=("Helvetica", 12))
        style.configure("TButton", font=("Helvetica", 12, "bold"))

        # Cadre principal
        cadre = tk.Frame(fenetre, bg="#f0f4f8")
        cadre.pack(padx=20, pady=20, fill="both", expand=True)

        # Titre
        tk.Label(cadre, text="Chiffre tes messages en vagues !", font=("Helvetica", 16, "bold"), bg="#f0f4f8", fg="#2c3e50").pack(pady=10)

        # Champ texte
        tk.Label(cadre, text="Ton texte :", font=("Helvetica", 12), bg="#f0f4f8").pack()
        self.champ_texte = ttk.Entry(cadre, width=50)
        self.champ_texte.pack(pady=5)

        # Champs pour n et décalage
        frame_params = tk.Frame(cadre, bg="#f0f4f8")
        frame_params.pack(pady=10)
        tk.Label(frame_params, text="Lignes :", font=("Helvetica", 12), bg="#f0f4f8").pack(side="left")
        self.champ_n = ttk.Entry(frame_params, width=10)
        self.champ_n.pack(side="left", padx=5)
        tk.Label(frame_params, text="Décalage :", font=("Helvetica", 12), bg="#f0f4f8").pack(side="left")
        self.champ_decalage = ttk.Entry(frame_params, width=10)
        self.champ_decalage.pack(side="left", padx=5)

        # Boutons
        frame_boutons = tk.Frame(cadre, bg="#f0f4f8")
        frame_boutons.pack(pady=10)
        ttk.Button(frame_boutons, text="Chiffrer", command=self.chiffrer, style="Accent.TButton").pack(side="left", padx=5)
        ttk.Button(frame_boutons, text="Déchiffrer", command=self.dechiffrer, style="Accent.TButton").pack(side="left", padx=5)
        ttk.Button(frame_boutons, text="Voir les vagues", command=self.voir_vagues, style="Accent.TButton").pack(side="left", padx=5)

     

        # Zone de résultat
        tk.Label(cadre, text="Résultat :", font=("Helvetica", 12), bg="#f0f4f8").pack()
        self.zone_resultat = tk.Text(cadre, height=10, width=60, font=("Helvetica", 11), bg="white", fg="#2c3e50", relief="flat", borderwidth=1)
        self.zone_resultat.pack(pady=5)

    def chiffrer(self):
        try:
            n = int(self.champ_n.get())
            decalage = int(self.champ_decalage.get())
            texte = self.champ_texte.get()
            chiffreur = ChiffreurVague(n, decalage)
            texte_chiffre = chiffreur.chiffrer(texte)
            self.zone_resultat.delete('1.0', tk.END)
            self.zone_resultat.insert(tk.END, f"Texte chiffré :\n{texte_chiffre}\n")
        except ValueError as e:
            messagebox.showerror("Oups", str(e), parent=self.fenetre)

    def dechiffrer(self):
        try:
            n = int(self.champ_n.get())
            decalage = int(self.champ_decalage.get())
            texte = self.champ_texte.get()
            chiffreur = ChiffreurVague(n, decalage)
            texte_dechiffre = chiffreur.dechiffrer(texte)
            self.zone_resultat.delete('1.0', tk.END)
            self.zone_resultat.insert(tk.END, f"Texte déchiffré :\n{texte_dechiffre}\n")
        except ValueError as e:
            messagebox.showerror("Oups", str(e), parent=self.fenetre)

    def voir_vagues(self):
        try:
            n = int(self.champ_n.get())
            decalage = int(self.champ_decalage.get())
            texte = self.champ_texte.get()
            chiffreur = ChiffreurVague(n, decalage)
            self.zone_resultat.delete('1.0', tk.END)
            self.zone_resultat.insert(tk.END, "Vagues affichées dans la console et la fenêtre !\n")
            chiffreur.montrer_vagues_console(texte)
            chiffreur.montrer_vagues_fenetre(texte, self.fenetre)
        except ValueError as e:
            messagebox.showerror("Oups", str(e), parent=self.fenetre)

def demonstration():
    """Exemples de chiffrement et déchiffrement en console."""
    # Tests pour vérifier que tout fonctionne
    print("=== Test de base ===")
    texte_clair = "BONJOURLEMONDECECIUNTEST"
    texte_chiffre = "RCULEIOECUJMENTBNODTSONE"
    chiffreur = ChiffreurVague(6, 4)
    print("Vagues du texte clair :")
    chiffreur.montrer_vagues_console(texte_clair)
    print("\nTexte chiffré :", chiffreur.chiffrer(texte_clair))
    print("Texte déchiffré :", chiffreur.dechiffrer(texte_chiffre))

    print("\n=== Section 2.3 - Déchiffrement ===")
    texte_chiffre_2_3 = "LCATNAGEHSPAROSODITPLAIERSFNRTNTLIEFEENSITMRMNEPSHENO"
    chiffreur_2_3 = ChiffreurVague(7, 8)
    print("Texte déchiffré :", chiffreur_2_3.dechiffrer(texte_chiffre_2_3))

    print("\n=== Section 2.4 - Chiffrement ===")
    texte_choisi = "Ceci est un exemple de texte a chiffrer pour le projet."
    chiffreur_2_4 = ChiffreurVague(5, 3)
    print("Texte chiffré :", chiffreur_2_4.chiffrer(texte_choisi))
    print("Vagues du texte choisi :")
    chiffreur_2_4.montrer_vagues_console(texte_choisi)

# On lance l'interface graphique
if __name__ == "__main__":
    demonstration()
    fenetre = tk.Tk()
    app = AppliChiffrement(fenetre)
    fenetre.mainloop()