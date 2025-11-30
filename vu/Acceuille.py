from tkinter import *
from tkinter import ttk, messagebox
from modele.ScripteBddStagiaire import *
from os import *

# declaration des commandes
def afficher():
    creationTable()
    popen("python ListStagiaire.py")


def ajoute():
    # recuperer les donnees du formulaire
    n = enom.get()
    p = eprenom.get()
    a = eage.get()
    st = None
    if s.get() == 1:
        st = "Etudiant"
    else:
        st = "Professionnel"
    fo = boxformation.get()
    fr = ""
    if j.get() == 1:
        fr = fr + "Journée" + ' '
    if so.get() == 1:
        fr = fr + "Soir" + ' '
    if w.get() == 1:
        fr = fr + "Week-end" + ' '
    insertTuple(n, p, a, st, fo, fr)
    messagebox.showinfo("Confirmation", "Stagiaire ajouter avec succes")
    reinit()


def reinit():
    enom.delete(0, END)
    eprenom.delete(0, END)
    eage.delete(0, END)
    s.set(0)
    boxformation.set("")
    j.set(0)
    so.set(0)
    w.set(0)


def rechercher():
    reinit()
    id = eid.get()
    t = rechercheStagiaire(id)
    for i in t:
        nom.set(i[1])
        prenom.set(i[2])
        age.set(i[3])
        if i[4] == "Etudiant":
            s.set(1)
        else:
            s.set(2)
        boxformation.set(i[5])
        listf = i[6].split(" ")
        if "Journée" in listf:
            j.set(1)
        if "Week-end" in listf:
            w.set(1)
        if "Soir" in listf:
            so.set(1)


def suppStagiaire():
    rep = messagebox.askyesno("Suppresion", "Voulez-vous vraiment supprimer ?")
    if rep:
        suppresionStagiaire(eid.get())
        messagebox.showinfo("Suppresion", "Suppresion faite avec successer")
        reinit()


def modifierStagiaire():
    rep = messagebox.askyesno("Modification", "Voulez-vous vraiment modifier?")
    if rep:
        n = enom.get()
        p = eprenom.get()
        a = eage.get()
        st = None
        if s.get() == 1:
            st = "Etudiant"
        else:
            st = "Professionnel"
        fo = boxformation.get()
        fr = ""
        if j.get() == 1:
            fr = fr + "Journée" + ' '
        if so.get() == 1:
            fr = fr + "Soir" + ' '
        if w.get() == 1:
            fr = fr + "Week-end" + ' '
        modifyStagiaire(eid.get(), n, p, a, st, fo, fr)
        messagebox.showinfo("Modification", "Modification faite avec succes")


# interface graphique
fen = Tk()
fen.geometry("831x594")
# la creation d'une photo image
fond = PhotoImage(file="../IHM/fondbdd.png")
# la creation du canvas
c = Canvas(width=831, height=594)
# l'enpactage du canvas
c.pack(fill="both")
# application de l'image au canvas
c.create_image(0, 0, image=fond, anchor="nw")
# le titre de la fenetre
ltitre = Label(c, text="GESTION DES STAGIAIRE", font=("Times New Roman", 15, "bold"), fg="#26869a", bg="#fff")
ltitre.place(x=400, y=20)
# la section des buttons d'action
lfbutton = LabelFrame(c, text="Operation :", bg="#26869a", pady=10)
lfbutton.place(x=50, y=320)
document = PhotoImage(file="../IHM/document.png")
bdocument = Button(lfbutton, command=afficher)
bdocument.config(image=document)
bdocument.pack()
ajouter = PhotoImage(file="../IHM/plus.png")
bajouter = Button(lfbutton, command=ajoute)
bajouter.config(image=ajouter)
bajouter.pack()
modifier = PhotoImage(file="../IHM/edit.png")
bmodifier = Button(lfbutton, command=modifierStagiaire)
bmodifier.config(image=modifier)
bmodifier.pack()
supprimer = PhotoImage(file="../IHM/trash.png")
bsupprimer = Button(lfbutton, command=suppStagiaire)
bsupprimer.config(image=supprimer)
bsupprimer.pack()
# recherche
lid = Label(c, text="Id :", bg="#fff")
lid.place(x=470, y=160)
eid = Entry(c, width=30)
eid.place(x=490, y=160)
recherche = PhotoImage(file="../IHM/search.png")
breche = Button(c, command=rechercher)
breche.config(image=recherche)
breche.place(x=680, y=158)

# le formulaire d'inscription des stagiaires
lformulaire = LabelFrame(c, text="Veuillez rensigner les champs :", bg="#fff", pady=10, padx=10)
lformulaire.place(x=380, y=185)
lnom = Label(lformulaire, text="Nom :", bg="#fff", pady=5)
lnom.grid(row=0, column=0)
nom = StringVar()
enom = Entry(lformulaire, width=40, textvariable=nom)
enom.grid(row=0, column=1, columnspan=3)
lprenom = Label(lformulaire, text="Prenom :", bg="#fff", pady=5)
lprenom.grid(row=1, column=0)
prenom = StringVar()
eprenom = Entry(lformulaire, width=40, textvariable=prenom)
eprenom.grid(row=1, column=1, columnspan=3)
lage = Label(lformulaire, text="Age :", bg='#fff', pady=5)
lage.grid(row=2, column=0)
age = StringVar()
eage = Entry(lformulaire, width=40, textvariable=age)
eage.grid(row=2, column=1, columnspan=3)
lstatue = Label(lformulaire, text="Statut :", bg="#fff", pady=5)
lstatue.grid(row=3, column=0)
s = IntVar()
betudiant = Radiobutton(lformulaire, text="Etudiant", bg="#fff", variable=s, value=1)
betudiant.grid(row=3, column=1)
bproffessionnel = Radiobutton(lformulaire, text="Professionnel", bg="#fff", variable=s, value=2)
bproffessionnel.grid(row=3, column=2)
lformation = Label(lformulaire, text="Formation :", bg="#fff", pady=5)
lformation.grid(row=4, column=0)
listFromation = ["Developpeur python", "Developpeur java", "Createur sites web", "Infographiste"]
boxformation = ttk.Combobox(lformulaire, values=listFromation, width=37)
boxformation.grid(row=4, column=1, columnspan=3)
lformule = Label(lformulaire, text="Formule :", bg="#fff", pady=5)
lformule.grid(row=5, column=0)
j = IntVar()
bjour = Checkbutton(lformulaire, text="Jour", bg="#fff", variable=j)
bjour.grid(row=5, column=1)
so = IntVar()
bsoir = Checkbutton(lformulaire, text="Soir", bg="#fff", variable=so)
bsoir.grid(row=5, column=2)
w = IntVar()
bweekend = Checkbutton(lformulaire, text="Week-end", bg="#fff", variable=w)
bweekend.grid(row=5, column=3)

# les mentions legales
adress = PhotoImage(file="../IHM/address.png")
ladress = Label(c, bg="#fff")
ladress.config(image=adress)
ladress.place(x=400, y=540)
ladd = Label(c, text="Bejaia", bg="#fff")
ladd.place(x=440, y=545)
email = PhotoImage(file="../IHM/envelope.png")
lemail = Label(c, bg="#fff")
lemail.config(image=email)
lemail.place(x=490, y=540)
lem = Label(c, text="Email", bg="#fff")
lem.place(x=530, y=545)
facebook = PhotoImage(file="../IHM/facebook.png")
lfacebook = Label(c, bg="#fff")
lfacebook.config(image=facebook)
lfacebook.place(x=580, y=540)
lfb = Label(c, text="Facebook", bg="#fff")
lfb.place(x=620, y=545)
fen.mainloop()