# generate_test_effects.py
from mysql_database import MySQLManager
from sqlalchemy import text

db = MySQLManager()
session = db.get_session()

print("Generando efectos de prueba para los 10 papers procesados...")

# Obtener papers con IA
query = text("SELECT id_paper FROM AI_SUMMARY LIMIT 10")
papers = session.execute(query).fetchall()

effects_data = [
    ('positive', 'Aumento significativo en la proliferación celular'),
    ('positive', 'Mejora en la expresión de genes relacionados con inmunidad'),
    ('negative', 'Disminución de la viabilidad celular en microgravedad'),
    ('negative', 'Reducción de la función inmune de células NK'),
    ('neutral', 'No se observaron cambios significativos en la morfología'),
    ('positive', 'Incremento de factores anti-inflamatorios'),
    ('negative', 'Deterioro de la estructura muscular'),
    ('neutral', 'Respuesta adaptativa sin cambios drásticos'),
]

count = 0
for i, paper in enumerate(papers):
    effect_type, description = effects_data[i % len(effects_data)]
    
    query = text("""
        INSERT INTO EFFECT (id_paper, effect_type, effect_description, confidence_score, section_source)
        VALUES (:paper_id, :type, :desc, 0.85, 'results')
    """)
    
    session.execute(query, {
        'paper_id': paper.id_paper,
        'type': effect_type,
        'desc': description
    })
    count += 1
    print(f"✅ Efecto agregado al paper {paper.id_paper}")

session.commit()
session.close()
print(f"\n🎉 {count} efectos generados")