import sqlite3

class Database:
    def __init__(self, db):
        self.connection = sqlite3.connect(db)
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            id INTEGER PRIMARY KEY,
            name TEXT,
            age TEXT,
            job TEXT,
            email TEXT,
            gender TEXT,
            contact TEXT,
            address TEXT
        )
        """)
        self.connection.commit()

    def insert(self, name, age, job, email, gender, contact, address):
        self.cursor.execute(
            "INSERT INTO employees VALUES(NULL,?,?,?,?,?,?,?)",
            (name, age, job, email, gender, contact, address)
        )
        self.connection.commit()

    def fetch(self):
        self.cursor.execute("SELECT * FROM employees")
        return self.cursor.fetchall()

    def delete(self, id):
        self.cursor.execute("DELETE FROM employees WHERE id=?", (id,))
        self.connection.commit()

    def update(self, id, name, age, job, email, gender, contact, address):
        self.cursor.execute(
            "UPDATE employees SET name=?, age=?, job=?, email=?, gender=?, contact=?, address=? WHERE id=?",
            (name, age, job, email, gender, contact, address, id)
        )
        self.connection.commit()