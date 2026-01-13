class CompteBancaire:
    _compteur_id = 1  # identifiant unique pour chaque compte

    def __init__(self, solde_initial=0.0):
        self.__solde = solde_initial
        self.id = CompteBancaire._compteur_id
        CompteBancaire._compteur_id += 1
        self._operations = []

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Dépôt : +{montant} €")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} €")
        else:
            print("Fonds insuffisants ou montant invalide.")

    def get_solde(self):
        return self.__solde

    def afficher_operations(self):
        print(f"Historique du compte {self.id} :")
        for op in self._operations:
            print("-", op)


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = []  # un client peut avoir plusieurs comptes

    def ajouter_compte(self, compte):
        self.comptes.append(compte)

    def afficher(self):
        print(f"Client : {self.nom}")
        for c in self.comptes:
            print(f"  Compte ID {c.id} : Solde = {c.get_solde()} €")
