### Gestion de Stagiaires
## Description
Ce projet est une application Python permettant de gérer les stagiaires d’une organisation. Il permet de créer, lire, mettre à jour et supprimer des informations sur les stagiaires.
L’application utilise une base de données SQLite externe, manipulable via DB Browser for SQLite, 
et peut être développée et exécutée facilement avec PyCharm.
## Fonctionnalités principales :
- Ajouter un stagiaire (nom, prénom, email, téléphone, etc.)
- Modifier les informations d’un stagiaire
- Supprimer un stagiaire
- Consulter la liste des stagiaires
- Rechercher un stagiaire par différents critères

## Prérequis
Python 3.x  
PyCharm (version Community ou Professional)    
Les modules Python nécessaires     
DB Browser for SQLite pour visualiser/modifier la base de données  

## Installation

Clonez le dépôt :
```bash 
git clone git remote add origin https://github.com/leiti20/statgiaireSysteme.git
cd StagiaireSysteme
```
Ouvrez le projet dans PyCharm :  
Lancez PyCharm → File → Open → sélectionnez le dossier du projet.  
Assurez-vous que la base de données SQLite est disponible (stagiaires.db ou autre nom).  
# Utilisation
Dans PyCharm, lancez le script principal main.py via le bouton “Run” ou le terminal intégré :
```bash
python main.py
```
