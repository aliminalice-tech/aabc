# view_paper_details.py
from mysql_database import MySQLManager
from sqlalchemy import text
import json

db = MySQLManager()
session = db.get_session()

paper_id = 598  # Cambia este número

# Obtener todo del paper
query = text("""
    SELECT p.*, ai.*, e.effect_type, e.effect_description, t.theme_name
    FROM PAPER p
    LEFT JOIN AI_SUMMARY ai ON p.id_paper = ai.id_paper
    LEFT JOIN EFFECT e ON p.id_paper = e.id_paper
    LEFT JOIN PAPER_THEME pt ON p.id_paper = pt.id_paper
    LEFT JOIN THEME t ON pt.id_theme = t.id_theme
    WHERE p.id_paper = :id
""")

results = session.execute(query, {'id': paper_id}).fetchall()

if results:
    paper = results[0]
    
    print(f"\n{'='*80}")
    print(f"PAPER {paper.id_paper}: {paper.title}")
    print(f"{'='*80}\n")
    
    print(f"Año: {paper.year}")
    print(f"Journal: {paper.journal}")
    print(f"\nABSTRACT:")
    print(paper.abstract if paper.abstract else "No disponible")
    
    print(f"\n{'─'*80}")
    print("PROCESAMIENTO IA:")
    print(f"{'─'*80}")
    print(f"\nResumen: {paper.summary_abstract if paper.summary_abstract else 'N/A'}")
    print(f"\nHipótesis: {paper.hypothesis if paper.hypothesis else 'N/A'}")
    
    if paper.key_findings:
        print(f"\nHallazgos clave:")
        try:
            findings = json.loads(paper.key_findings)
            for f in findings:
                print(f"  • {f}")
        except:
            print(f"  {paper.key_findings}")
    
    print(f"\nModo estudiante: {paper.student_mode_explanation if paper.student_mode_explanation else 'N/A'}")
    
    print(f"\n{'─'*80}")
    print("CLASIFICACIÓN:")
    print(f"{'─'*80}")
    print(f"Tema: {paper.theme_name if paper.theme_name else 'Sin tema'}")
    print(f"Efecto detectado: {paper.effect_type if paper.effect_type else 'Sin efecto'}")
    if paper.effect_description:
        print(f"Descripción: {paper.effect_description}")

session.close()