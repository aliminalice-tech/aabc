from mysql_database import MySQLManager
from sqlalchemy import text

db = MySQLManager()
session = db.get_session()

print("\n=== PAPERS ===")
papers = session.execute(text("SELECT id_paper, title, year FROM PAPER LIMIT 3")).fetchall()
for p in papers:
    print(f"ID: {p[0]}, Año: {p[2]}, Título: {p[1][:50]}")

print("\n=== IMÁGENES EN DB ===")
images = session.execute(text("""
    SELECT id_paper, resource_type, 
           CASE WHEN image_data IS NULL THEN 'NO' ELSE 'SI' END as tiene_imagen,
           LENGTH(image_data) as tamaño
    FROM PAPER_RESOURCE LIMIT 5
""")).fetchall()
for img in images:
    print(f"Paper {img[0]}, Tipo: {img[1]}, Imagen: {img[2]}, Tamaño: {img[3]} bytes")

print("\n=== AUTORES ===")
authors = session.execute(text("SELECT COUNT(*) FROM AUTHOR")).fetchone()
print(f"Total autores: {authors[0]}")

session.close()