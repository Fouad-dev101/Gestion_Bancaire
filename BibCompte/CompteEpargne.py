from BibCompte.Compte import Compte

class CompteEpargne(Compte):
    def __init__(self, numero, proprietaire, solde=0, taux_interet=2.5):
        super().__init__(numero, proprietaire, solde)
        self.taux_interet = taux_interet

    def get_taux_interet(self):
        return self.taux_interet
    
    def set_taux_interet(self, taux):
        self.taux_interet = taux
    
    def calculer_interets(self):
        return self.solde * (self.taux_interet / 100)
    
    def ajouter_interets(self):
        interets = self.calculer_interets()
        self.solde += interets
        return interets

    def __str__(self):
        return f"[Compte Épargne] {super().__str__()} - Taux d'intérêt: {self.taux_interet:.2f}%"