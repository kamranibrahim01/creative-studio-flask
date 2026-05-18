# Creative Studio — Flask Web Project

A fully responsive, multi-page website built with **Flask** (Python) on the backend and plain **HTML / CSS / JavaScript** on the frontend.

---

## Project Structure

```
creative_studio/
│
├── main.py                  # Flask application — all routes defined here
├── requirements.txt         # Python dependencies (just Flask)
│
├── templates/               # Jinja2 HTML templates (served by Flask)
│   ├── index.html           # Home page
│   ├── about.html           # About Us page
│   ├── services.html        # Services & pricing page
│   ├── gallery.html         # Filterable portfolio gallery
│   ├── contact.html         # Contact form
│   ├── login.html           # Login form
│   ├── register.html        # Registration form
│   └── getpptx.html         # Presentation download page (client-side pptxgenjs)
│
└── static/                  # Static assets served at /static/
    ├── css/
    │   └── style.css        # All page styles (CSS variables, responsive, animations)
    └── js/
        └── main.js          # Mobile nav toggle, gallery filter, AJAX form handling
```

---

## Pages & Routes

| URL          | Template          | Method(s)   | Description                              |
|--------------|-------------------|-------------|------------------------------------------|
| `/`          | `index.html`      | GET         | Home — hero banner + features section    |
| `/about`     | `about.html`      | GET         | Team, story, stats                       |
| `/services`  | `services.html`   | GET         | Service cards with pricing               |
| `/gallery`   | `gallery.html`    | GET         | Filterable portfolio grid                |
| `/contact`   | `contact.html`    | GET / POST  | Contact form (returns JSON response)     |
| `/login`     | `login.html`      | GET / POST  | Login form (session-based, returns JSON) |
| `/register`  | `register.html`   | GET / POST  | Registration form (returns JSON)         |
| `/logout`    | —                 | GET         | Clears session, redirects to home        |
| `/getpptx`   | `getpptx.html`    | GET         | Client-side PPTX generator via pptxgenjs |

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the development server

```bash
python main.py
```

The site will be live at **http://127.0.0.1:5000**

### 3. (Optional) Set a real secret key

The default secret key is fine for local development. For production set an environment variable:

```bash
export SECRET_KEY="your-very-secret-key"
python main.py
```

---

## How Static Files Work

Flask serves anything inside `static/` at the URL path `/static/`.  
In every template, assets are referenced with Jinja2's `url_for` helper:

```html
<!-- CSS -->
<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">

<!-- JS -->
<script src="{{ url_for('static', filename='js/main.js') }}"></script>
```

This makes the paths correct no matter where the app is hosted.

---

## Forms & AJAX

The login, register, and contact forms submit via `fetch()` (no full page reload).  
Flask routes return JSON:

```json
{ "status": "success", "message": "Login successful!", "redirect": "/" }
```

`main.js` reads the response and either shows an error message or redirects automatically.

---

## Authentication Notes

- Login/Register are **demo implementations** — credentials are validated in-memory only.  
- For a real application, replace the stub logic in `main.py` with:
  - A database (SQLite / PostgreSQL via SQLAlchemy)
  - Password hashing (`werkzeug.security.generate_password_hash`)
  - Proper session management or JWT tokens


