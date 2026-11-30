import sqlite3

# Create a connection to wardrobe database
class WardrobeDatabase:
    def __init__(self, db_name="wardrobe.db"):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self):
        self.conn.execute(""" Create table if not exists clothes (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, category TEXT NOT NULL, colour TEXT NOT NULL, season TEXT NOT NULL) """)
        self.conn.commit()

    # Add clothing items
    def add_item(self, name, category, colour, season):
        cursor = self.conn.execute("Insert into clothes (name, category, colour, season) values (?, ?, ?, ?)", (name, category, colour, season))
        self.conn.commit()
        return cursor.lastrowid

if __name__ == "__main__":
    db = WardrobeDatabase()
    db.add_item("T-shirt", "Top", "Blue", "Summer")
    for row in db.conn.execute("Select * from clothes"):
        print(dict(row))