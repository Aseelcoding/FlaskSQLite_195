# FlaskSQLite_195

**Student Directory CRUD Application** built with Python Flask and SQLite.

## Features
- View all registered students.
- Add students with a unique student number.
- Edit student names and majors.
- Delete student records.
- Validate required fields and duplicate student numbers.
- Show success and error feedback.

## Technology Stack
- Python 3
- Flask
- SQLite
- HTML / Jinja2
- CSS

## Project Structure
```text
FlaskSQLite_195/
├── app.py
├── schema.sql
├── requirements.txt
├── docs/
│   └── PROJECT_OVERVIEW.md
├── instance/             # Created automatically at runtime
├── static/
│   └── style.css
└── templates/
    ├── index.html
    └── form.html
```

## Installation and Execution
Create and activate a virtual environment, then install the dependency:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

Open **http://127.0.0.1:6001** in your browser.

On the first run, the application creates the `instance` directory and initializes `campus.db` using `schema.sql`.

## Database
The `students` table contains:
- `id`: auto-increment primary key.
- `student_no`: required unique student number.
- `name`: required student name.
- `major`: required study major.

## Application Routes
| HTTP Method | Route | Description |
| --- | --- | --- |
| GET | `/` | List students |
| GET, POST | `/add` | Add a student |
| GET, POST | `/edit/<id>` | Edit a student |
| POST | `/delete/<id>` | Delete a student |

See [the project overview](docs/PROJECT_OVERVIEW.md) for a concise summary.
