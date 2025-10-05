# generate_test_themes.py
from mysql_database import MySQLManager
from sqlalchemy import text

db = MySQLManager()

# Crear temas
themes = [
    ('Microgravity Effects', 'Efectos de microgravedad en sistemas biológicos', '#3498db'),
    ('Immune System', 'Cambios en el sistema inmune', '#e74c3c'),
    ('Cell Biology', 'Biología celular en el espacio', '#2ecc71'),
]

session = db.get_session()

for theme_name, desc, color in themes:
    theme_id = db.insert_theme(theme_name, desc, color)
    print(f"✅ Tema creado: {theme_name} (ID: {theme_id})")

# Asignar temas a papers
query = text("SELECT id_paper FROM AI_SUMMARY LIMIT 10")
papers = session.execute(query).fetchall()

for i, paper in enumerate(papers):
    theme_id = (i % 3) + 1  # Distribuir entre los 3 temas
    db.link_paper_theme(paper.id_paper, theme_id, confidence=0.8)
    print(f"✅ Paper {paper.id_paper} → Tema {theme_id}")

session.close()
print("\n🎉 Temas asignados")