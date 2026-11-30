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

    #get all clothing items and add filter
    def get_clothing_items(self,category=None,colour=None,season=None):
        if colour and colour != "All":
            rows = self.conn.execute("Select * from clothes where colour=? Order by name", (colour,)).fetchall()
        else:
            rows = self.conn.execute("Select * from clothes Order by name").fetchall()
        return [dict(row) for row in rows]

    #update clothing items
    def update_item(self, item_id, name, category, colour, season):
        self.conn.execute("Update clothes set name=?, category=?, colour=?, season=? where id=?", (name, category, colour, season, item_id))
        self.conn.commit()

    #delete clothing items
    def delete_item(self, item_id):
        self.conn.execute("Delete from clothes where id=?", (item_id,))
        self.conn.commit()

if __name__ == "__main__":
    db = WardrobeDatabase()
    db.add_item("T-shirt", "Top", "Blue", "Summer")
    new_id = db.add_item("Hoodie", "Outerwear", "Grey", "Winter")
    db.update_item(new_id, "Black Hoodie", "Outerwear", "Black", "Winter")
    print(db.get_clothing_items("Outerwear"))
    db.delete_item(new_id)
    print(db.get_clothing_items("Outerwear"))