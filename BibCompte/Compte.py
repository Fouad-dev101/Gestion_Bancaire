class Compte:
    def __init__(self, numero, proprietaire, solde=0):
        self.numero = numero
        self.proprietaire = proprietaire
        self.solde = solde
    
    def get_numero(self):
        return self.numero
    
    def get_proprietaire(self):
        return self.proprietaire
    
    def get_solde(self):
        return self.solde
    
    def deposer(self, montant):
        if montant > 0:
            self.solde += montant
            return True
        return False
    
    def retirer(self, montant):
        if montant > 0 and montant <= self.solde:
            self.solde -= montant
            return True
        return False
    
    def __str__(self):
        return f"Compte {self.numero} - {self.proprietaire} - Solde: {self.solde:.2f} DH"