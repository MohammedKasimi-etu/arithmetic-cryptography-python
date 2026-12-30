import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkfont

class ChiffreurVague:
    def __init__(self, nb_lignes: int, decalage: int):
        if nb_lignes < 2:
            raise ValueError("Le nombre de lignes doit être ≥ 2.")
        max_offset = 2 * nb_lignes - 3
        if not (0 <= decalage <= max_offset):
            raise ValueError(f"Le décalage doit être entre 0 et {max_offset}.")
        self.nb_lignes = nb_lignes
        self.decalage = decalage

    def _normaliser(self, texte: str) -> str:
        return ''.join(texte.split()).upper()

    def chiffrer(self, texte: str) -> str:
        s = self._normaliser(texte)
        L = len(s)
        grille = [[' ' for _ in range(L)] for _ in range(self.nb_lignes)]

        if self.decalage < self.nb_lignes:
            ligne, direction = self.decalage, 1
        else:
            ligne, direction = 2*self.nb_lignes - 2 - self.decalage, -1

        for col, car in enumerate(s):
            grille[ligne][col] = car
            if ligne == 0:
                direction = 1
            elif ligne == self.nb_lignes - 1:
                direction = -1
            ligne += direction

        return ''.join(char for l in grille for char in l if char != ' ')

    def dechiffrer(self, texte_chiffre: str) -> str:
        L = len(texte_chiffre)
        marqueurs = [[False]*L for _ in range(self.nb_lignes)]

        if self.decalage < self.nb_lignes:
            ligne, direction = self.decalage, 1
        else:
            ligne, direction = 2*self.nb_lignes - 2 - self.decalage, -1

        for col in range(L):
            marqueurs[ligne][col] = True
            if ligne == 0:
                direction = 1
            elif ligne == self.nb_lignes - 1:
                direction = -1
            ligne += direction

        grille = [[' ']*L for _ in range(self.nb_lignes)]
        idx = 0
        for i in range(self.nb_lignes):
            for j in range(L):
                if marqueurs[i][j]:
                    grille[i][j] = texte_chiffre[idx]
                    idx += 1

        resultat = []
        if self.decalage < self.nb_lignes:
            ligne, direction = self.decalage, 1
        else:
            ligne, direction = 2*self.nb_lignes - 2 - self.decalage, -1

        for col in range(L):
            resultat.append(grille[ligne][col])
            if ligne == 0:
                direction = 1
            elif ligne == self.nb_lignes - 1:
                direction = -1
            ligne += direction

        return ''.join(resultat)

    def afficher_vague(self, texte: str) -> str:
        s = self._normaliser(texte)
        L = len(s)
        grille = [[' ' for _ in range(L)] for _ in range(self.nb_lignes)]

        if self.decalage < self.nb_lignes:
            ligne, direction = self.decalage, 1
        else:
            ligne, direction = 2*self.nb_lignes - 2 - self.decalage, -1

        for col, car in enumerate(s):
            grille[ligne][col] = car
            if ligne == 0:
                direction = 1
            elif ligne == self.nb_lignes - 1:
                direction = -1
            ligne += direction

        return '\n'.join(''.join(l) for l in grille)

class ApplicationVagues(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Crée tes messages en vagues !")
        # Centre le cadre principal
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        cadre = ttk.Frame(self, padding=10)
        cadre.grid(row=0, column=0, sticky="NSEW")
        for i in range(4):  # colonnes adaptatives
            cadre.columnconfigure(i, weight=1)
        cadre.rowconfigure(6, weight=1)  # zone vague expansible

        ttk.Label(cadre, text="Ton texte :").grid(row=0, column=0, sticky="E")
        self.entre_texte = ttk.Entry(cadre)
        self.entre_texte.grid(row=0, column=1, columnspan=3, sticky="EW", pady=5)

        ttk.Label(cadre, text="Lignes :").grid(row=1, column=0, sticky="E")
        self.spin_lignes = ttk.Spinbox(cadre, from_=2, to=20, width=5)
        self.spin_lignes.set(6)
        self.spin_lignes.grid(row=1, column=1)

        ttk.Label(cadre, text="Décalage :").grid(row=1, column=2, sticky="E")
        self.spin_decalage = ttk.Spinbox(cadre, from_=0, to=2*20-3, width=5)
        self.spin_decalage.set(0)
        self.spin_decalage.grid(row=1, column=3)

        ttk.Button(cadre, text="Chiffrer",  command=self.action_chiffrer).grid(row=2, column=0, pady=10)
        ttk.Button(cadre, text="Déchiffrer",command=self.action_dechiffrer).grid(row=2, column=1)
        ttk.Button(cadre, text="Voir la vague",command=self.action_afficher_vague).grid(row=2, column=2)

        ttk.Label(cadre, text="Résultat :").grid(row=3, column=0, sticky="NE")
        # Texte monospace, coupe automatiquement les lignes longues
        self.zone_resultat = tk.Text(cadre, height=4, wrap='char', font=('Courier', 10))
        self.zone_resultat.grid(row=4, column=0, columnspan=4, sticky="EW", pady=5)

        ttk.Label(cadre, text="Vagues :").grid(row=5, column=0, sticky="NE")
        self.zone_vague = tk.Text(cadre, height=30, wrap='none', font=('Courier', 10))
        self.zone_vague.grid(row=6, column=0, columnspan=4, sticky="NSEW", pady=5)

        # Scrollbars pour la zone vague
        v_scroll = ttk.Scrollbar(cadre, orient='vertical', command=self.zone_vague.yview)
        v_scroll.grid(row=6, column=4, sticky='NS')
        h_scroll = ttk.Scrollbar(cadre, orient='horizontal', command=self.zone_vague.xview)
        h_scroll.grid(row=7, column=0, columnspan=4, sticky='EW')
        self.zone_vague.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

    def creer_chiffreur(self):
        try:
            n = int(self.spin_lignes.get())
            d = int(self.spin_decalage.get())
            return ChiffreurVague(n, d)
        except Exception as err:
            messagebox.showerror("Erreur de paramètre", str(err))
            return None

    def action_chiffrer(self):
        c = self.creer_chiffreur()
        if not c:
            return
        self.zone_resultat.delete(1.0, tk.END)
        self.zone_resultat.insert(tk.END, c.chiffrer(self.entre_texte.get()))

    def action_dechiffrer(self):
        c = self.creer_chiffreur()
        if not c:
            return
        # déchiffre et affiche le texte normalisé (sans espaces)
        self.zone_resultat.delete(1.0, tk.END)
        self.zone_resultat.insert(tk.END, c.dechiffrer(self.entre_texte.get()))

    def action_afficher_vague(self):
        c = self.creer_chiffreur()
        if not c:
            return
        self.zone_vague.delete(1.0, tk.END)
        self.zone_vague.insert(tk.END, c.afficher_vague(self.entre_texte.get()))

if __name__ == "__main__":
    app = ApplicationVagues()
    app.mainloop()
