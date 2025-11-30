import sqlite3

# premier etape creation de base de donnee
connet = sqlite3.connect("../MesBaseDeDonnees/MaBdd.db")
# deuxieme etape la creation du curseur pour l'envoie des requetes
curs = connet.cursor()
# troisieme etape execution des requetes
req = "CREATE TABLE IF NOT EXISTS utilisateur (" \
      "userName TEXT(30) PRIMARY KEY, mdp TEXT(20))"
curs.execute(req)
reqins = "INSERT INTO utilisateur(userName, mdp) VALUES (?,?)"
# curs.execute(reqins, ("Leiticia", "motpasse"))
curs.execute(reqins, ("Manel", "Manel2024"))
# quatrieme etape l'envoie de la requete
connet.commit()
# cinquieme etape fermeture de la base de donne
connet.close()
