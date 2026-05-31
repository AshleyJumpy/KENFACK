# 🚀 GUIDE DE DÉMARRAGE - EduSoutien
# Arold Kenfack - ISSAM

==============================================================
ÉTAPE 1 : INSTALLER LES PRÉREQUIS
==============================================================

Ouvre le terminal (cmd ou PowerShell sur Windows) et installe :

    pip install django==4.2.7
    pip install mysqlclient==2.2.0
    pip install Pillow==10.1.0

OU tout en une fois :
    pip install -r requirements.txt

==============================================================
ÉTAPE 2 : CONFIGURER MYSQL
==============================================================

1. Ouvre MySQL Workbench ou le terminal MySQL

2. Connecte-toi avec root :
       mysql -u root -p

3. Crée la base de données :
       CREATE DATABASE edusoutien_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

4. Vérifie que c'est créé :
       SHOW DATABASES;

5. Quitte MySQL :
       EXIT;

==============================================================
ÉTAPE 3 : CONFIGURER LE MOT DE PASSE MYSQL DANS DJANGO
==============================================================

Ouvre le fichier : config/settings.py

Cherche cette partie :
    DATABASES = {
        'default': {
            ...
            'PASSWORD': 'root',   ← Change ici avec ton mot de passe MySQL
            ...
        }
    }

Si ton mot de passe MySQL est vide, mets : 'PASSWORD': '',
Si ton mot de passe est "1234", mets : 'PASSWORD': '1234',

==============================================================
ÉTAPE 4 : CRÉER LES TABLES DANS MYSQL
==============================================================

Dans le terminal, va dans le dossier du projet :
    cd chemin/vers/edusoutien

Lance ces deux commandes Django :
    python manage.py makemigrations
    python manage.py migrate

Tu verras Django créer toutes les tables automatiquement dans MySQL !

==============================================================
ÉTAPE 5 : CRÉER UN COMPTE ADMINISTRATEUR
==============================================================

    python manage.py createsuperuser

Entre les informations demandées (nom, email, mot de passe).
Ce compte donne accès à http://localhost:8000/admin/

==============================================================
ÉTAPE 6 : LANCER LE SERVEUR
==============================================================

    python manage.py runserver

Tu verras :
    Starting development server at http://127.0.0.1:8000/
    Quit the server with CTRL-BREAK.

Ouvre ton navigateur et va sur : http://localhost:8000

==============================================================
STRUCTURE DU PROJET
==============================================================

edusoutien/
│
├── config/                   ← Configuration Django
│   ├── settings.py           ← Paramètres (base de données, etc.)
│   ├── urls.py               ← URLs principales
│   └── wsgi.py
│
├── edusoutien/               ← L'application principale
│   ├── models.py             ← Tables de la base de données
│   ├── views.py              ← Logique de chaque page
│   ├── forms.py              ← Formulaires
│   ├── urls.py               ← URLs de l'application
│   └── admin.py              ← Interface d'administration
│
├── templates/
│   └── edusoutien/           ← Fichiers HTML
│       ├── base.html         ← Template de base (navbar, footer)
│       ├── accueil.html      ← Page d'accueil
│       ├── inscription.html  ← Inscription
│       ├── connexion.html    ← Connexion
│       ├── dashboard_enseignant.html
│       ├── dashboard_eleve.html
│       ├── detail_classe.html
│       ├── creer_classe.html
│       ├── rejoindre_classe.html
│       ├── publier_cours.html
│       ├── creer_devoir.html
│       ├── soumettre_devoir.html
│       ├── corriger_devoir.html
│       └── mes_notes.html
│
├── static/
│   ├── css/
│   │   ├── base.css          ← Styles communs (navbar, footer)
│   │   ├── accueil.css       ← Styles page accueil seulement
│   │   ├── formulaires.css   ← Styles formulaires
│   │   ├── dashboard.css     ← Styles tableaux de bord
│   │   └── classe.css        ← Styles page classe
│   └── js/
│       ├── base.js           ← JS commun (messages)
│       ├── accueil.js        ← JS page accueil
│       ├── formulaires.js    ← JS formulaires
│       ├── dashboard.js      ← JS dashboard
│       └── classe.js         ← JS onglets de classe
│
├── manage.py                 ← Commande principale Django
└── requirements.txt          ← Liste des bibliothèques

==============================================================
PAGES DU SITE
==============================================================

/                          → Page d'accueil
/inscription/              → Créer un compte
/connexion/                → Se connecter
/tableau-de-bord/          → Dashboard (selon le rôle)
/creer-classe/             → Créer une classe (enseignant)
/rejoindre-classe/         → Rejoindre une classe (élève)
/classe/<id>/              → Détail d'une classe
/mes-notes/                → Voir ses notes (élève)
/admin/                    → Administration Django

==============================================================
EN CAS DE PROBLÈME
==============================================================

Erreur "No module named 'mysqlclient'" :
    pip install mysqlclient

Erreur de connexion MySQL :
    → Vérifier le mot de passe dans config/settings.py
    → Vérifier que MySQL est bien démarré

Erreur "Table doesn't exist" :
    python manage.py makemigrations edusoutien
    python manage.py migrate
