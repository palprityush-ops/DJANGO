# Members Management System - Flask

A full-stack web application for managing members using Flask, SQLite, Bootstrap 5, and Jinja2 templating.

## Features

✅ Display all members in a responsive Bootstrap table  
✅ Add new members with form validation  
✅ Update existing member information  
✅ Delete members with confirmation  
✅ Bootstrap 5 responsive design  
✅ SQLite database with automatic initialization  
✅ Clean, centered dashboard layout  

## Project Structure

```
flask_members_app/
├── app.py                 # Main Flask application
├── database.db           # SQLite database (auto-created)
├── requirements.txt      # Python dependencies
├── templates/
│   ├── base.html        # Base template with navbar
│   ├── index.html       # Members list page
│   ├── add.html         # Add member form
│   └── update.html      # Update member form
└── static/              # Static files (CSS, JS, images)
```

## Installation & Setup

### 1. Install Flask
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

### 3. Database
The SQLite database (`database.db`) is automatically created on first run with sample data.

## Database Schema

```sql
CREATE TABLE members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL,
    contact TEXT NOT NULL
)
```

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Display all members |
| `/add` | GET, POST | Add new member |
| `/update/<id>` | GET, POST | Update member by ID |
| `/delete/<id>` | GET | Delete member by ID |

## UI Features

- **Bootstrap Navbar**: Navigation with dropdown menu and search bar
- **Members Table**: Displays member data with dark header
- **Action Buttons**: Update (blue) and Delete (red) buttons for each member
- **Forms**: Add and Update forms with validation
- **Responsive Design**: Works on desktop and mobile devices
- **Confirmation Dialog**: Delete action confirms before removing

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML, Bootstrap 5, Jinja2
- **Database**: SQLite
- **Templating**: Jinja2

## Notes

- Delete action shows a confirmation dialog
- Update button opens a form with pre-filled member data
- Add Member button available on the main page
- All forms include validation and error handling
