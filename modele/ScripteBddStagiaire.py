import sqlite3

base = sqlite3.connect("../MesBaseDeDonnees/ScripteStagiaire.db")
curs = base.cursor()


def creationTable():
    req = "CREATE TABLE IF NOT EXISTS stagiaire(id INTEGER PRIMARY KEY AUTOINCREMENT," \
          "nom TEXT(20), prenom TEXT(20), age INTEGER, satut TEXT(30), formation TEXT(30), formule TEXT(20))"
    curs.execute(req)
    base.commit()


def insertTuple(n, p, a, s, fo, fr):
    req = "INSERT INTO stagiaire(nom,prenom,age,satut,formation,formule) VALUES(?,?,?,?,?,?)"
    curs.execute(req, (n, p, a, s, fo, fr))
    base.commit()


def rechercheStagiaire(id):
    req = "SELECT * FROM stagiaire WHERE id = " + str(id)
    tup = curs.execute(req)
    base.commit()
    return tup


def suppresionStagiaire(id):
    req = "DELETE FROM stagiaire WHERE id = " + str(id)
    curs.execute(req)
    base.commit()


def modifyStagiaire(id, n, p, a, s, fo, fr):
    req = "UPDATE stagiaire SET nom=?,prenom=?,age=?,satut=?,formation=?,formule=? WHERE id = " + str(id)
    curs.execute(req, (n, p, a, s, fo, fr))
    base.commit()


def recupeStagiaire():
    req = "SELECT * FROM stagiaire"
    listtup = curs.execute(req)
    base.commit()
    return listtup

# base.close()
