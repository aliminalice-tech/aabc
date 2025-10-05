from mysql_database import MySQLManager
from sqlalchemy import text

db = MySQLManager()
session = db.get_session()

print("\n=== PAPERS CON IA ===")
query = text("""
    SELECT p.id_paper, p.title, ai.summary_abstract, ai.hypothesis
    FROM PAPER p
    JOIN AI_SUMMARY ai ON p.id_paper = ai.id_paper
    LIMIT 10
""")

papers = session.execute(query).fetchall()
for paper in papers:
    print(f"\n📄 Paper {paper.id_paper}: {paper.title[:60]}...")
    print(f"   Resumen: {paper.summary_abstract[:100] if paper.summary_abstract else 'N/A'}...")
    print(f"   Hipótesis: {paper.hypothesis[:100] if paper.hypothesis else 'N/A'}...")

print("\n=== EFECTOS DETECTADOS ===")
query = text("SELECT COUNT(*) as count FROM EFFECT")
count = session.execute(query).fetchone().count
print(f"Total efectos: {count}")

if count > 0:
    query = text("SELECT * FROM EFFECT LIMIT 5")
    effects = session.execute(query).fetchall()
    for eff in effects:
        print(f"   - Paper {eff.id_paper}: {eff.effect_type} - {eff.effect_description[:60]}...")

print("\n=== COMPARACIONES ===")
query = text("SELECT COUNT(*) as count FROM COMPARISON")
count = session.execute(query).fetchone().count
print(f"Total comparaciones: {count}")

if count > 0:
    query = text("SELECT * FROM COMPARISON LIMIT 5")
    comps = session.execute(query).fetchall()
    for comp in comps:
        print(f"   - {comp.topic}: {comp.papers_supporting} a favor, {comp.papers_against} en contra")

session.close()