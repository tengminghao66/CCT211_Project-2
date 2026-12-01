import sqlite3

# Connect to wardrobe database
class WardrobeDatabase:
    def __init__(self, db_name="wardrobe.db"):
        self.conn = sqlite3.connect(db_name)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self):
        self.conn.execute(""" Create table if not exists clothes (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, category TEXT NOT NULL, colour TEXT NOT NULL, season TEXT NOT NULL) """)  
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS outfits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                top TEXT,
                bottoms TEXT,
                shoes TEXT,
                outerwear TEXT,
                accessories TEXT
            )
        """)
        # check whether the image_path column already exists
        cursor = self.conn.execute("PRAGMA table_info(clothes)")
        columns = [row["name"] for row in cursor.fetchall()]

        # add image_path if it does not exist
        if "image_path" not in columns:
            self.conn.execute(
                "ALTER TABLE clothes ADD COLUMN image_path TEXT"
            )

        self.conn.commit()
    #add clothing items
    def add_item(self, name, category, colour, season):
        cursor = self.conn.execute("Insert into clothes (name, category, colour, season) values (?, ?, ?, ?)", (name, category, colour, season))
        self.conn.commit()
        return cursor.lastrowid

    #save an image path for a clothing item
    def set_clothing_image(self, item_id, image_path):
        self.conn.execute(
            "UPDATE clothes SET image_path=? WHERE id=?",
            (image_path, item_id)
        )
        self.conn.commit()

    #get all clothing items and add filter
    def get_clothing_items(self,category=None,colour=None,season=None):
        query = "Select * from clothes"
        filters = []
        params = []

        if category and category != "All":
            filters.append("category=?")
            params.append(category)
        if colour and colour != "All":
            filters.append("colour = ? collate nocase")
            params.append(colour)
        if season and season != "All":
            filters.append("season=?")
            params.append(season)

        if filters:
            query += " where " + " and ".join(filters)
        query += " order by name"

        cursor = self.conn.execute(query, params)
        return [dict(row) for row in cursor.fetchall()]
    

    #update and delete clothing items

    def update_item(self, item_id, name, category, colour, season):
        # find the clothing item before updating it
        cursor = self.conn.execute(
            "SELECT name, category FROM clothes WHERE id=?",
            (item_id,)
        )
        old_item = cursor.fetchone()

        if old_item is None:
            return

        old_name = old_item["name"]
        old_category = old_item["category"]

        # match clothing categories to outfit columns
        columns = {
            "Top": "top",
            "Bottoms": "bottoms",
            "Shoes": "shoes",
            "Outerwear": "outerwear",
            "Accessories": "accessories"
        }

        # update the clothing information
        self.conn.execute(
            """UPDATE clothes
            SET name=?, category=?, colour=?, season=?
            WHERE id=?""",
            (name, category, colour, season, item_id)
        )

        # update outfits that contain the clothing item
        old_column = columns.get(old_category)
        new_column = columns.get(category)

        if old_column and new_column and old_column == new_column:
            self.conn.execute(
                f"UPDATE outfits SET {old_column}=? WHERE {old_column}=?",
                (name, old_name)
            )

        self.conn.commit()


    def delete_item(self, item_id):
        # find the clothing item before deleting
        cursor = self.conn.execute(
            "SELECT name, category FROM clothes WHERE id=?",
            (item_id,)
        )
        clothing = cursor.fetchone()

        if clothing is None:
            return

        name = clothing["name"]
        category = clothing["category"]

        columns = {
            "Top": "top",
            "Bottoms": "bottoms",
            "Shoes": "shoes",
            "Outerwear": "outerwear",
            "Accessories": "accessories"
        }

        column = columns.get(category)

        # remove deleted clothing from saved outfits
        if column:
            self.conn.execute(
                f"UPDATE outfits SET {column}='None' WHERE {column}=?",
                (name,)
            )

        # delete the clothing item
        self.conn.execute(
            "DELETE FROM clothes WHERE id=?",
            (item_id,)
        )

        self.conn.commit()


    # Add an outfit
    def add_outfit(self, name, top, bottoms, shoes, outerwear, accessories):
        cursor = self.conn.execute(
            """INSERT INTO outfits
            (name, top, bottoms, shoes, outerwear, accessories)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (name, top, bottoms, shoes, outerwear, accessories)
        )
        self.conn.commit()
        return cursor.lastrowid

    # Retrieve saved outfits
    def get_outfits(self):
        cursor = self.conn.execute(
            "SELECT * FROM outfits ORDER BY id"
        )
        return [dict(row) for row in cursor.fetchall()]

    # Update an existing outfit
    def update_outfit(self, outfit_id, name, top, bottoms,
                      shoes, outerwear, accessories):
        self.conn.execute(
            """UPDATE outfits
            SET name=?, top=?, bottoms=?, shoes=?,
                outerwear=?, accessories=?
            WHERE id=?""",
            (name, top, bottoms, shoes,
             outerwear, accessories, outfit_id)
        )
        self.conn.commit()

    # Delete an outfit
    def delete_outfit(self, outfit_id):
        self.conn.execute(
            "DELETE FROM outfits WHERE id=?",
            (outfit_id,)
        )
        self.conn.commit()

if __name__ == "__main__":
    db = WardrobeDatabase()
    db.add_item("T-shirt", "Top", "Blue", "Summer")
    db.add_item("Jeans", "Bottom", "Blue", "All")
    db.add_item("Jacket", "Outerwear", "Black", "Winter")
    db.add_item("Hoodie", "Outerwear", "Grey", "Winter")
    db.update_item(3, "Black Hoodie", "Outerwear", "Black", "Winter")
    print(db.get_clothing_items("Outerwear"))
    print(db.get_clothing_items("All"))
    print(db.get_clothing_items(colour="Blue"))