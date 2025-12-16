# Hlášení chyb obsluhou stroje

Jednoduchá webová aplikace pro hlášení chyb obsluhou stroje (Flask + SQLite).

Rychlý start (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
# Aplikace poběží na http://127.0.0.1:5000
```

Soubory:
- `app.py` - hlavní aplikace a model
- `requirements.txt` - závislosti
- `templates/` - HTML šablony
- `static/style.css` - jednoduchý styl

Poznámky:
- Změňte `SECRET_KEY` pro produkci.
