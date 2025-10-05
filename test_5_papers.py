import pandas as pd
from mysql_database import MySQLManager
from process_csv_papers import CSVPaperProcessor

# Leer solo 5 papers
df = pd.read_csv('SB_publications.csv', nrows=5)
df.columns = df.columns.str.lower().str.strip()

print(f"\n{'='*60}")
print(f"Procesando {len(df)} papers de prueba...")
print(f"{'='*60}\n")

# Guardar temporal
df.to_csv('temp_5.csv', index=False)

# Procesar
db = MySQLManager()
processor = CSVPaperProcessor(db)
processor.process_csv('temp_5.csv', delay=2)
processor.close()

print("\n✅ Completado! Ahora ejecuta: python verify_database.py")