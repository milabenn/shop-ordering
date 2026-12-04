import sqlite3
import os

conn = sqlite3.connect("book/book_db.db")
cur = conn.cursor()

cur.execute(
    "INSERT OR IGNORE INTO materials (material_name ,is_hardware, sku) VALUES (?, ?, ?)", 
    ("2\" BY 2\" SQUARE TUBING", 0, "SFDG5452DS1" )
    )
conn.commit()
conn.close()