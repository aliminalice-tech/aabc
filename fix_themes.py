# fix_themes.py (CORREGIDO)
from mysql_database import MySQLManager
from sqlalchemy import text

db = MySQLManager()
session = db.get_session()

try:
    # Asignar temas a papers con efectos
    papers_with_effects = text("SELECT DISTINCT id_paper FROM EFFECT LIMIT 10")
    papers = session.execute(papers_with_effects).fetchall()
    
    for i, paper in enumerate(papers):
        theme_id = (i % 3) + 1
        
        query = text("""
            INSERT IGNORE INTO PAPER_THEME (id_paper, id_theme, confidence_score)
            VALUES (:paper_id, :theme_id, 0.85)
        """)
        
        session.execute(query, {'paper_id': paper.id_paper, 'theme_id': theme_id})
        print(f"Paper {paper.id_paper} → Tema {theme_id}")
    
    session.commit()
    print("\nTemas asignados")
    
except Exception as e:
    print(f"Error: {e}")
finally:
    session.close()