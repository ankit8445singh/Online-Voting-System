import sqlite3

def init_db():
    connection = sqlite3.connect('database.db')
    with open('schema.sql') as f:
        connection.executescript(f.read())

    cur = connection.cursor()
    # Add a default admin: admin / admin123
    from werkzeug.security import generate_password_hash
    cur.execute("INSERT INTO users (username, password, role, name) VALUES (?, ?, ?, ?)",
                ('admin', generate_password_hash('admin123'), 'admin', 'System Admin'))

    connection.commit()
    connection.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized with default admin (admin/admin123).")
