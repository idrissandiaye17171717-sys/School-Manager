# School Manager

School Manager est une application Django de gestion scolaire permettant de consulter,
inscrire, modifier et supprimer les étudiants et les enseignants.

## Fonctionnalités

- Gestion des étudiants et des enseignants
- Recherche des étudiants par nom ou prénom
- Filtrage des étudiants par classe
- Création, modification et suppression depuis le site
- Validation des données avec les formulaires Django
- Authentification des utilisateurs
- Permissions par rôles : consultation, enseignants et direction
- Interface d’administration Django
- Protection CSRF

## Technologies

- Python
- Django
- SQLite
- HTML
- CSS

## Installation

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Ouvrez ensuite :

- Application : http://127.0.0.1:8000/
- Administration : http://127.0.0.1:8000/admin/
- Connexion : http://127.0.0.1:8000/accounts/login/

## Comptes de démonstration

| Rôle | Nom d’utilisateur | Mot de passe |
|---|---|---|
| Consultation | consultation | Consultation2026! |
| Enseignant | enseignant | Enseignant2026! |
| Direction | direction | Direction2026! |

---

## Auteur

Idrissa NDIAYE
