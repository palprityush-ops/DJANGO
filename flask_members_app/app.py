import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)
app.config['DATABASE'] = 'database.db'

def get_db_connection():
    """Get a database connection"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with the members table"""
    conn = sqlite3.connect(app.config['DATABASE'])
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL,
            contact TEXT NOT NULL
        )
    ''')
    
    # Insert sample data if table is empty
    c.execute('SELECT COUNT(*) FROM members')
    if c.fetchone()[0] == 0:
        sample_data = [
            ('Naman', 'Jadaun', 'namanjadaun88@gmail.com', '9389393232328'),
            ('Priyush', 'Jhutha', 'ppjhutha99@gmail.com', '9387487829709')
        ]
        c.executemany('INSERT INTO members (first_name, last_name, email, contact) VALUES (?, ?, ?, ?)', sample_data)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """Display all members"""
    conn = get_db_connection()
    members = conn.execute('SELECT * FROM members').fetchall()
    conn.close()
    return render_template('index.html', members=members)

@app.route('/add', methods=['GET', 'POST'])
def add():
    """Add a new member"""
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        contact = request.form['contact']
        
        conn = get_db_connection()
        conn.execute('INSERT INTO members (first_name, last_name, email, contact) VALUES (?, ?, ?, ?)',
                     (first_name, last_name, email, contact))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    return render_template('add.html')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    """Update a member"""
    conn = get_db_connection()
    member = conn.execute('SELECT * FROM members WHERE id = ?', (id,)).fetchone()
    
    if member is None:
        conn.close()
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        contact = request.form['contact']
        
        conn.execute('UPDATE members SET first_name = ?, last_name = ?, email = ?, contact = ? WHERE id = ?',
                     (first_name, last_name, email, contact, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('update.html', member=member)

@app.route('/delete/<int:id>')
def delete(id):
    """Delete a member"""
    conn = get_db_connection()
    conn.execute('DELETE FROM members WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
