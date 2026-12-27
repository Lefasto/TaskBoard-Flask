# TaskBoard Flask

Webbasierte Aufgabenverwaltung mit einem Kanban-Board. Das Projekt ist eine Python-/Flask-Umsetzung einer ursprünglich mit ASP.NET Core entwickelten TaskBoard-Webanwendung.

## Funktionen

- Aufgaben erstellen, anzeigen, bearbeiten und löschen
- Aufgaben zwischen **To Do**, **In Progress** und **Done** verschieben
- Serverseitige Eingabevalidierung mit Marshmallow
- REST-API mit Flask Blueprints und Service Layer
- Persistenz mit SQLAlchemy und SQLite
- Responsives Frontend mit HTML, CSS und Vanilla JavaScript

## Technologien

| Bereich | Technologie |
|---|---|
| Backend | Python, Flask |
| ORM | Flask-SQLAlchemy / SQLAlchemy |
| Datenbank | SQLite |
| Migrationen | Flask-Migrate / Alembic |
| Validierung | Marshmallow |
| Frontend | HTML, CSS, JavaScript |
| Entwicklungsumgebung | Visual Studio Code |

## Voraussetzungen

- Python 3.12 oder neuer (eine mit den Paketversionen in `requirements.txt` kompatible Version)
- Git
- Optional: Visual Studio Code mit der Python-Erweiterung von Microsoft

Prüfen unter Windows (PowerShell):

```powershell
python --version
git --version
```

Falls `python` nicht erkannt wird, `py --version` ausprobieren und bei den folgenden Befehlen gegebenenfalls `python` durch `py` ersetzen.

## Installation nach dem Klonen

### 1. Repository klonen

```powershell
git clone https://github.com/DEIN-BENUTZERNAME/TaskBoard-Flask.git
cd TaskBoard-Flask
```

Die URL durch die tatsächliche GitHub-Repository-URL ersetzen. Alternativ das Repository in VS Code über **Git: Clone** klonen.

### 2. Virtuelle Umgebung erstellen

```powershell
python -m venv .venv
```

Unter Windows mit PowerShell aktivieren:

```powershell
.\.venv\Scripts\Activate.ps1
```

Falls PowerShell die Aktivierung blockiert, nur für das aktuelle Terminal erlauben:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Danach sollte `(.venv)` vor der Terminaleingabe stehen. In VS Code bei Bedarf über **Python: Select Interpreter** den Interpreter `.venv\Scripts\python.exe` auswählen.

**Linux/macOS:** Die Aktivierung erfolgt mit `source .venv/bin/activate`.

### 3. Abhängigkeiten installieren

```powershell
python -m pip install -r requirements.txt
```

Damit werden die im Repository dokumentierten Paketversionen installiert. Es ist nicht nötig, Flask und SQLAlchemy einzeln zu installieren.

### 4. SQLite-Datenbank erstellen

**Die Datenbankdatei wird absichtlich nicht mit Git versioniert.** Das Repository enthält stattdessen den Ordner `migrations/` mit dem Datenbankschema.

Im Projekt-Hauptverzeichnis (dort, wo `run.py` liegt) ausführen:

```powershell
python -m flask --app "app:create_app" db upgrade
```

Dieser Befehl erstellt die lokale SQLite-Datenbank, falls sie noch nicht vorhanden ist, und wendet alle vorhandenen Migrationen an. Bei der Erstinstallation werden unter anderem die Tabellen `tasks` und `alembic_version` angelegt.

**Wichtig:** Nicht erneut `flask db init` oder `flask db migrate` ausführen. `db init` wurde bei der ursprünglichen Entwicklung bereits ausgeführt; die Migrationen sind Teil des Repositories. `db migrate` ist erst erforderlich, wenn das Datenmodell später verändert wird.

Die Datenbank befindet sich gemäß der Projektkonfiguration in `config.py` unter `taskboard.db` im Projekt-Hauptverzeichnis. Sie startet ohne Aufgaben; lokale Testdaten werden nicht aus GitHub übernommen.

### 5. Anwendung starten

```powershell
python run.py
```

Die Entwicklungsanwendung ist standardmäßig erreichbar unter:

**http://127.0.0.1:5000/**

Hier sollte das Kanban-Board erscheinen. Die REST-API ist unter `http://127.0.0.1:5000/api/tasks` erreichbar. Bei einer leeren Datenbank liefert `GET /api/tasks` ein leeres JSON-Array (`[]`).

Zum Beenden im Terminal `Strg + C` drücken.

> **Hinweis:** Der Flask-Debugserver in `run.py` ist ausschließlich für die lokale Entwicklung gedacht und darf nicht ungeschützt im Produktivbetrieb eingesetzt werden.

## Funktionstest

Nach dem Start:

1. Eine Aufgabe mit Titel und Beschreibung erstellen.
2. Prüfen, ob sie unter **To Do** erscheint.
3. Status auf **In Progress** ändern.
4. Aufgabe bearbeiten.
5. Browser neu laden: Die Aufgabe muss erhalten bleiben.
6. Aufgabe löschen.

Damit werden Frontend, REST-API und Datenbank gemeinsam getestet.

## REST-API

| Methode | Endpunkt | Zweck | Erfolgsstatus |
|---|---|---|---|
| GET | `/api/tasks` | Alle Aufgaben abrufen | 200 |
| GET | `/api/tasks/{id}` | Aufgabe abrufen | 200 |
| POST | `/api/tasks` | Aufgabe erstellen | 201 |
| PUT | `/api/tasks/{id}` | Aufgabe bearbeiten | 204 |
| PATCH | `/api/tasks/{id}/status` | Status ändern | 204 |
| DELETE | `/api/tasks/{id}` | Aufgabe löschen | 204 |

Beispiel für POST:

```json
{
  "title": "Flask testen",
  "description": "TaskBoard nach dem Klonen prüfen"
}
```

Beispiel für PATCH:

```json
{
  "status": "InProgress"
}
```

Ungültige Eingaben führen zu `400 Bad Request`, unbekannte Aufgaben zu `404 Not Found`.

## Projektstruktur

```text
TaskBoard-Flask/
├── app/
│   ├── __init__.py             # Application Factory und Routenregistrierung
│   ├── extensions.py           # SQLAlchemy und Flask-Migrate
│   ├── models/task.py          # Datenmodell
│   ├── routes/tasks.py         # REST-Endpunkte
│   ├── schemas/task_schema.py  # Marshmallow-Validierung
│   ├── services/task_service.py# Geschäftslogik und Datenbankoperationen
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/app.js
│   └── templates/index.html
├── migrations/                # Versionierte Datenbankmigrationen
├── config.py                  # SQLite-Verbindung
├── run.py                     # Lokaler Start
├── requirements.txt          # Python-Abhängigkeiten
├── .gitignore
└── README.md
```

## Fehlerbehebung

**`ModuleNotFoundError: No module named 'flask'`**  
Virtuelle Umgebung aktivieren und `python -m pip install -r requirements.txt` erneut ausführen. Prüfen, ob VS Code den `.venv`-Interpreter verwendet.

**`No such command 'db'`**  
Prüfen, ob Flask-Migrate installiert ist, `migrate.init_app(app, db)` in der Application Factory ausgeführt wird und der Befehl im Projekt-Hauptverzeichnis gestartet wurde.

**`no such table: tasks`**  
Die Datenbankmigration wurde möglicherweise noch nicht angewendet oder die Anwendung verwendet einen anderen Datenbankpfad. `python -m flask --app "app:create_app" db upgrade` ausführen und `config.py` prüfen.

**Port 5000 bereits belegt**  
Den anderen Prozess beenden oder den lokalen Port in `run.py` ändern, beispielsweise `app.run(debug=True, port=5001)`. Danach die entsprechende Browseradresse verwenden.

**Frontend erscheint, aber Aufgaben werden nicht geladen**  
Prüfen, ob `/api/tasks` erreichbar ist. In den Browser-Entwicklertools (F12) unter **Netzwerk** und **Konsole** nach fehlgeschlagenen Anfragen schauen.

## Versionsverwaltung

Die `.gitignore` schließt lokale Dateien wie `.venv/`, `__pycache__/` und `*.db` aus. Der Ordner `migrations/` und `requirements.txt` müssen dagegen versioniert werden, damit das Projekt nach dem Klonen reproduzierbar eingerichtet werden kann.

## Mögliche Erweiterungen

- Automatisierte API-Tests mit pytest
- Drag-and-drop im Kanban-Board
- Benutzeranmeldung und Berechtigungen
- Weitere Boards, Prioritäten und Fälligkeitsdaten

## Hintergrund

Die Flask-Version verwendet denselben API-Vertrag wie die ursprüngliche ASP.NET-Core-Version. Deshalb konnte das vorhandene HTML-/CSS-/JavaScript-Frontend weitgehend unverändert übernommen werden.
