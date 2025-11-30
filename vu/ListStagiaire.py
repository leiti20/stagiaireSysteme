from tkinter import *
from tkinter import ttk
from modele.ScripteBddStagiaire import recupeStagiaire

fen = Tk()
fen.title("Liste des stagiaires")
fen.geometry("800x500")
l = Label(fen, text="LISTE DES STAGIAIRES ", font=("Times New Roman", 15, "bold"), fg="#26869a")
l.pack()
tab = ttk.Treeview(fen, columns=(1, 2, 3, 4, 5, 6, 7), height=20, show="headings")
tab.pack()
tab.heading(1, text="ID")
tab.heading(2, text="NOM")
tab.heading(3, text="PRENOM")
tab.heading(4, text="AGE")
tab.heading(5, text="STATUT")
tab.heading(6, text="FORMATION")
tab.heading(7, text="FORMULE")

tab.column(1, width=30)
tab.column(2, width=150)
tab.column(3, width=150)
tab.column(4, width=40)
tab.column(5, width=100)
tab.column(6, width=150)
tab.column(7, width=150)

listStag = recupeStagiaire()
for ligne in listStag:
    tab.insert("", END, values=ligne)

fen.mainloop()
