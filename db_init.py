
import sqlite3
import os

os.makedirs("book", exist_ok=True)

conn = sqlite3.connect("book/book_db.db")

cur = conn.cursor()

cur.execute("PRAGMA foreign_keys = ON")

# default makes a default value if not entered
cur.execute("""
CREATE TABLE IF NOT EXISTS materials (
    material_name TEXT NOT NULL,
    is_hardware INTEGER NOT NULL DEFAULT 0 CHECK (is_hardware IN (0, 1)), 
    sku TEXT,
    PRIMARY KEY (material_name)
)
""") 

cur.execute("""
CREATE TABLE IF NOT EXISTS assembly (
    assembly_name TEXT NOT NULL,
    PRIMARY KEY (assembly_name)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS assembly_ammounts (
    assembly_name TEXT NOT NULL REFERENCES assembly(assembly_name), 
    material_name TEXT NOT NULL REFERENCES materials(material_name), 
    length_in REAL, 
    qnty INTEGER NOT NULL CHECK (qnty > 0)
)
""")

conn.commit()
conn.close()