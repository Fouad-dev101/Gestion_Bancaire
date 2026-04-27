import tkinter as tk
from tkinter import ttk, messagebox
from BibCompte.CompteCourant import CompteCourant
from BibCompte.CompteEpargne import CompteEpargne

# Dictionnaire pour stocker les objets comptes
comptes_objets = {}

def mettre_a_jour_champs():
    type_compte = var_type.get()
    if type_compte == "courant":
        entry_decouvert.configure(state="normal")
        entry_taux.configure(state="disabled")
        entry_taux.delete(0, tk.END)
    else:
        entry_taux.configure(state="normal")
        entry_decouvert.configure(state="disabled")
        entry_decouvert.delete(0, tk.END)

def creer_compte():
    numero = entry_num.get().strip()
    proprietaire = entry_nom.get().strip()
    
    # Vérifier si le numéro existe déjà
    if numero in comptes_objets:
        label_resultat.config(text="Erreur : Ce numéro de compte existe déjà !", foreground="red")
        return
    
    if not numero or not proprietaire:
        label_resultat.config(text="Erreur : Numéro et nom requis !", foreground="red")
        return
    
    try:
        solde = float(entry_solde.get())
    except ValueError:
        label_resultat.config(text="Erreur : Solde invalide.", foreground="red")
        return

    type_compte = var_type.get()

    try:
        if type_compte == "courant":
            decouvert_text = entry_decouvert.get()
            decouvert = float(decouvert_text) if decouvert_text else 0
            compte = CompteCourant(numero, proprietaire, solde, decouvert)
            extra = f"{compte.get_decouvert():.2f} DH"
            type_aff = "Courant"
        else:
            taux_text = entry_taux.get()
            taux = float(taux_text) if taux_text else 2.5
            compte = CompteEpargne(numero, proprietaire, solde, taux)
            extra = f"{compte.get_taux_interet():.2f} %"
            type_aff = "Epargne"
        
        # Stocker l'objet compte
        comptes_objets[numero] = compte
        
        # Ajouter au tableau
        comptes_tree.insert("", "end", values=(
            numero, 
            proprietaire, 
            f"{solde:.2f} DH", 
            type_aff, 
            extra
        ))
        
        # Vider les champs
        entry_num.delete(0, tk.END)
        entry_nom.delete(0, tk.END)
        entry_solde.delete(0, tk.END)
        entry_solde.insert(0, "0")
        entry_decouvert.delete(0, tk.END)
        entry_decouvert.insert(0, "0")
        entry_taux.delete(0, tk.END)
        entry_taux.insert(0, "2.5")
        
        label_resultat.config(text="Compte créé avec succès.", foreground="green")
        
    except ValueError:
        label_resultat.config(text="Erreur : Valeur invalide.", foreground="red")

def supprimer_compte():
    """Fonction pour supprimer le compte sélectionné"""
    selection = comptes_tree.selection()
    if not selection:
        messagebox.showwarning("Aucune sélection", "Veuillez sélectionner un compte à supprimer.")
        return
    
    # Confirmation
    if messagebox.askyesno("Confirmation", "Êtes-vous sûr de vouloir supprimer ce compte ?"):
        # Récupérer l'item sélectionné
        item = selection[0]
        valeurs = comptes_tree.item(item)['values']
        numero = valeurs[0]
        
        # Supprimer du dictionnaire
        if numero in comptes_objets:
            del comptes_objets[numero]
        
        # Supprimer du Treeview
        comptes_tree.delete(item)
        
        label_resultat.config(text=f"Compte {numero} supprimé avec succès.", foreground="green")

# === Interface ===
root = tk.Tk()
root.title("Gestion des Comptes Bancaires")
root.geometry("700x600")
root.resizable(False, False)

# Frame principale
frame = ttk.Frame(root, padding=20)
frame.pack()

# Champs de base
ttk.Label(frame, text="Numéro du compte :").grid(row=0, column=0, sticky="w", pady=5)
entry_num = ttk.Entry(frame, width=30)
entry_num.grid(row=0, column=1, pady=5)

ttk.Label(frame, text="Nom du propriétaire :").grid(row=1, column=0, sticky="w", pady=5)
entry_nom = ttk.Entry(frame, width=30)
entry_nom.grid(row=1, column=1, pady=5)

ttk.Label(frame, text="Solde initial :").grid(row=2, column=0, sticky="w", pady=5)
entry_solde = ttk.Entry(frame, width=30)
entry_solde.grid(row=2, column=1, pady=5)
entry_solde.insert(0, "0")

# Type de compte
ttk.Label(frame, text="Type de compte :").grid(row=3, column=0, sticky="w", pady=5)
var_type = tk.StringVar(value="courant")
ttk.Radiobutton(frame, text="Compte Courant", variable=var_type, value="courant", command=mettre_a_jour_champs).grid(row=3, column=1, sticky="w")
ttk.Radiobutton(frame, text="Compte Épargne", variable=var_type, value="epargne", command=mettre_a_jour_champs).grid(row=4, column=1, sticky="w")

# Champs spécifiques
ttk.Label(frame, text="Montant découvert :").grid(row=5, column=0, sticky="w", pady=5)
entry_decouvert = ttk.Entry(frame, width=30)
entry_decouvert.grid(row=5, column=1, pady=5)
entry_decouvert.insert(0, "0")

ttk.Label(frame, text="Taux d'intérêt :").grid(row=6, column=0, sticky="w", pady=5)
entry_taux = ttk.Entry(frame, width=30, state="disabled")
entry_taux.grid(row=6, column=1, pady=5)
entry_taux.insert(0, "2.5")

# Frame pour les boutons
button_frame = ttk.Frame(frame)
button_frame.grid(row=7, column=0, columnspan=2, pady=10)

# Bouton créer
ttk.Button(button_frame, text="Créer le compte", command=creer_compte, width=18).pack(side=tk.LEFT, padx=5)

# Bouton supprimer
ttk.Button(button_frame, text="Supprimer le compte", command=supprimer_compte, width=18).pack(side=tk.LEFT, padx=5)

# Résultat - Utilisation de tk.Label au lieu de ttk.Label pour les couleurs
label_resultat = tk.Label(frame, text="", fg="blue")
label_resultat.grid(row=8, column=0, columnspan=2, pady=5)

# Tableau des comptes
columns = ("Numéro", "Propriétaire", "Solde", "Type", "Découvert / Taux")
comptes_tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
for col in columns:
    comptes_tree.heading(col, text=col)
    comptes_tree.column(col, width=120, anchor="center")

comptes_tree.pack(padx=10, pady=(0, 10))

# Ajouter une scrollbar
scrollbar = ttk.Scrollbar(root, orient=tk.VERTICAL, command=comptes_tree.yview)
comptes_tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=(0, 10))

# Initialiser les bons champs
mettre_a_jour_champs()

# Lancer la fenêtre
root.mainloop()