# Edulink

Edulink est une application Django en français pour suivre les étudiants,
leurs notes et l'emploi du temps des classes.

## Installation et démarrage

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Set-Location edulink
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Puis ouvrir <http://127.0.0.1:8000/>. Les données métier se gèrent depuis
`/admin/`; les pages de consultation nécessitent une connexion.

## Configuration

Les réglages utilisent des valeurs de développement sûres par défaut.
En production, définir `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False` et
`DJANGO_ALLOWED_HOSTS` (liste séparée par des virgules).

## Tests

```powershell
Set-Location edulink
py manage.py test
```
