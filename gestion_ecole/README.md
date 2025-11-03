# Gestion École - Django (simplified)
## Description
Projet Django de démo pour gestion d'école avec 3 tables : Classe, Etudiant, Inscription.
- CRUD pour chaque table
- Pages HTML séparées
- Recherche (affiche 'Aucun résultat trouvé' si vide)
- Pagination (Première, Précédente, Suivante, Dernière)
- Formulaires avec types (date, number, email)
## Instructions pour lancer
1. Créez et activez un environnement virtuel (recommandé):
   ```bash
   python -m venv venv
   source venv/bin/activate  # windows: venv\Scripts\activate
   ```
2. Installez les dépendances:
   ```bash
   pip install -r requirements.txt
   ```
3. Appliquez les migrations:
   ```bash
   python manage.py migrate
   ```
4. Créez un superutilisateur (optionnel):
   ```bash
   python manage.py createsuperuser
   ```
5. Lancez le serveur:
   ```bash
   python manage.py runserver
   ```
6. Ouvrez `http://127.0.0.1:8000/`
