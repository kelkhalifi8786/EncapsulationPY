class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self._titulaire = titulaire          # attribut protégé
        self.__solde = solde_initial        # attribut privé
        self._operations = []               # historique des opérations

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Dépôt : +{montant} €")
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} €")
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde  # lecture seule

    def afficher_operations(self):
        print(f"Historique des opérations pour {self._titulaire} :")
        for op in self._operations:
            print("-", op)

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


# Classe dérivée pour un compte épargne
class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux_annuel=0.02):
        super().__init__(titulaire, solde_initial)
        self.taux_annuel = taux_annuel

    def calculer_interet(self):
        interet = self.solde * self.taux_annuel
        return interet
