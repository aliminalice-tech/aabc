# diagnostic_tables.py
from mysql_database import MySQLManager
from sqlalchemy import text

def check_all_tables():
    db = MySQLManager()
    session = db.get_session()
    
    print("🔍 DIAGNÓSTICO COMPLETO DE LA BASE DE DATOS")
    print("=" * 60)
    
    tables_to_check = [
        'PAPER', 'AI_SUMMARY', 'THEME', 'PAPER_THEME', 
        'EFFECT', 'COMPARISON', 'KEYWORD', 'PAPER_KEYWORD'
    ]
    
    for table in tables_to_check:
        try:
            result = session.execute(text(f"SELECT COUNT(*) as count FROM {table}")).fetchone()
            print(f"📊 {table:15}: {result.count} registros")
        except Exception as e:
            print(f"❌ {table:15}: NO EXISTE - {e}")
    
    print("=" * 60)
    
    # Verificar estructura de tablas críticas
    critical_tables = ['EFFECT', 'COMPARISON']
    for table in critical_tables:
        try:
            columns = session.execute(text(f"DESCRIBE {table}")).fetchall()
            print(f"\n🏗️  ESTRUCTURA DE {table}:")
            for col in columns:
                print(f"   - {col.Field:20} {col.Type}")
        except Exception as e:
            print(f"\n❌ No se puede verificar {table}: {e}")
    
    session.close()

if __name__ == "__main__":
    check_all_tables()