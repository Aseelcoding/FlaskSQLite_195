# Project Overview

## Purpose
A simple web application for managing campus student records.

## Technology
- Python
- Flask
- SQLite
- HTML and CSS

## Main features
- List students ordered by name.
- Add a student with a unique student number.
- Edit a student's name and major.
- Delete a student record.
- Display validation and operation feedback.

## Database
The `students` table is initialized from `schema.sql`. The database file is created at `instance/campus.db` when the application starts.

## Routes
| Method | Route | Purpose |
| --- | --- | --- |
| GET | / | Display all students |
| GET, POST | /add | Show and process the add form |
| GET, POST | /edit/<id> | Show and process the edit form |
| POST | /delete/<id> | Delete a student |
