import sqlite3

# Create a connection to wardrobe database
class WardrobeDatabase:
    def __init__(self, db_name="wardrobe.db"):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self):
        self.conn.execute(""" Create table if not exists clothes (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, type TEXT NOT NULL, color TEXT NOT NULL, size TEXT NOT NULL) """)
        self.conn.commit()

    # Add clothing items to the database
    def add_item(self, name, category, color, season):
        cursor = self.conn.execute("Insert into clothes (name, category, color, season) values (?, ?, ?, ?)", (name, category, color, season))
        self.conn.commit()
        return cursor.lastrowid

if __name__ == "__main__":
    db = WardrobeDatabase()
    db.add_item("T-shirt", "Top", "Blue", "Summer")
for row in db.conn.execute("Select * from clothes"):
    print(dict(row))