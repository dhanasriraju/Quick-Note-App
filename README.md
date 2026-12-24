# Quick Note Application

A simple one-page note-taking web app built with **Python Flask**, **SQLite**, **HTML**, **CSS**, and **JavaScript Fetch API**.

## Features

- Write and save notes from a single page
- View saved notes without reloading the page
- Display newest notes first
- Store notes in SQLite so they persist after server restarts
- Validate empty and whitespace-only notes on the server
- Return notes through a JSON API
- Responsive, clean user interface

## Screenshot

![Quick Notes application screenshot](screenshot.png)

## Tech Stack

- Python 3
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## Project Structure

```text
quick-note-app/
├── app.py
├── templates/
│   └── index.html
├── requirements.txt
├── README.md
├── screenshot.png
└── .gitignore
```

The `notes.db` database file is generated automatically when the app starts. It is intentionally excluded from Git.

## Setup and Run

### 1. Clone this repository

```bash
git clone https://github.com/YOUR_USERNAME/quick-note-app.git
cd quick-note-app
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. (Optional) Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Flask server

```bash
python app.py
```

### 5. Open the app

Visit http://127.0.0.1:5000 in your browser.

## API Endpoints

### `POST /notes`

Creates a note.

Request JSON:

```json
{
  "text": "My first note"
}
```

- Returns `201 Created` with the saved note on success.
- Returns `400 Bad Request` if text is missing, empty, or only whitespace.

### `GET /notes`

Returns all saved notes as JSON, newest first.

Example response:

```json
[
  {
    "id": 2,
    "text": "A newer note",
    "created_at": "2026-12-24T04:20:00+00:00"
  },
  {
    "id": 1,
    "text": "My first note",
    "created_at": "2026-12-24T04:10:00+00:00"
  }
]
```

## Verification Checklist

- [ ] Save a note and confirm it appears without a page reload.
- [ ] Save multiple notes and confirm newest-first order.
- [ ] Restart the server and confirm existing notes remain.
- [ ] Submit an empty note and confirm the server returns HTTP 400.
- [ ] Call `GET /notes` and confirm it returns JSON.

## Author

Add your name here.
