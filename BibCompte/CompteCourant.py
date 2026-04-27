from BibCompte.Compte import Compte

class CompteCourant(Compte):
    def __init__(self, numero, proprietaire, solde=0, decouvert=0):
        super().__init__(numero, proprietaire, solde)
        self.decouvert = decouvert
    
    def get_decouvert(self):
        return self.decouvert
    
    def set_decouvert(self, decouvert):
        self.decouvert = decouvert
    
    def retirer(self, montant):
        if montant > 0 and montant <= (self.solde + self.decouvert):
            self.solde -= montant
            return True
        return False
    
    def __str__(self):
        return f"[Compte Courant] {super().__str__()} - Découvert autorisé: {self.decouvert:.2f} DH"