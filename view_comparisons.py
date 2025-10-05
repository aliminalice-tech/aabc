# view_comparisons.py
from mysql_database import MySQLManager
from sqlalchemy import text

db = MySQLManager()
session = db.get_session()

query = text("SELECT * FROM COMPARISON")
comps = session.execute(query).fetchall()

print(f"\n{'='*80}")
print(f"COMPARACIONES GENERADAS: {len(comps)}")
print(f"{'='*80}\n")

for comp in comps:
    print(f"Tema: {comp.topic}")
    print(f"  A favor: {comp.papers_supporting}")
    print(f"  En contra: {comp.papers_against}")
    print(f"  Neutros: {comp.papers_neutral}")
    print(f"  Consenso: {comp.consensus_level}")
    print(f"  Resumen: {comp.summary}")
    print()

session.close()