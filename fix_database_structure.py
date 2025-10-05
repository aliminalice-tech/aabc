# fix_database_structure.py
from mysql_database import MySQLManager
from sqlalchemy import text

def fix_database_tables():
    """Corregir todas las tablas necesarias"""
    db = MySQLManager()
    session = db.get_session()
    
    try:
        print("🔧 CORRIGIENDO ESTRUCTURA DE LA BASE DE DATOS...")
        
        # 1. Corregir tabla COMPARISON
        try:
            # Verificar si existe la columna 'conclusion'
            session.execute(text("SELECT conclusion FROM COMPARISON LIMIT 1"))
            print("✅ Tabla COMPARISON tiene estructura correcta")
        except Exception as e:
            print("🔄 Corrigiendo tabla COMPARISON...")
            # Crear tabla temporal y migrar datos
            session.execute(text("""
                CREATE TABLE IF NOT EXISTS COMPARISON_NEW (
                    id_comparison INT AUTO_INCREMENT PRIMARY KEY,
                    topic VARCHAR(500),
                    papers_supporting INT DEFAULT 0,
                    papers_against INT DEFAULT 0,
                    papers_neutral INT DEFAULT 0,
                    consensus_level VARCHAR(100),
                    summary TEXT,
                    conclusion TEXT,
                    confidence FLOAT DEFAULT 0.8,
                    paper_ids JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            
            # Migrar datos existentes si hay
            try:
                session.execute(text("""
                    INSERT INTO COMPARISON_NEW (topic, papers_supporting, papers_against, conclusion, confidence)
                    SELECT topic, papers_supporting, papers_against, conclusion, confidence 
                    FROM COMPARISON
                """))
                print("✅ Datos migrados a nueva tabla")
            except:
                print("ℹ️ No hay datos para migrar")
            
            # Reemplazar tabla
            session.execute(text("DROP TABLE IF EXISTS COMPARISON"))
            session.execute(text("ALTER TABLE COMPARISON_NEW RENAME TO COMPARISON"))
            print("✅ Tabla COMPARISON corregida")
        
        # 2. Verificar y corregir tabla EFFECT
        try:
            session.execute(text("SELECT * FROM EFFECT LIMIT 1"))
            print("✅ Tabla EFFECT existe")
        except:
            print("🔄 Creando tabla EFFECT...")
            session.execute(text("""
                CREATE TABLE EFFECT (
                    id_effect INT AUTO_INCREMENT PRIMARY KEY,
                    id_paper INT,
                    effect_type ENUM('positive', 'negative', 'neutral'),
                    effect_description TEXT,
                    confidence_score FLOAT DEFAULT 0.8,
                    section_source VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (id_paper) REFERENCES PAPER(id_paper) ON DELETE CASCADE
                )
            """))
            print("✅ Tabla EFFECT creada")
        
        # 3. Verificar tabla PAPER_THEME
        try:
            session.execute(text("SELECT * FROM PAPER_THEME LIMIT 1"))
            print("✅ Tabla PAPER_THEME existe")
        except:
            print("🔄 Creando tabla PAPER_THEME...")
            session.execute(text("""
                CREATE TABLE PAPER_THEME (
                    id_paper_theme INT AUTO_INCREMENT PRIMARY KEY,
                    id_paper INT,
                    id_theme INT,
                    confidence_score FLOAT DEFAULT 0.8,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (id_paper) REFERENCES PAPER(id_paper) ON DELETE CASCADE,
                    FOREIGN KEY (id_theme) REFERENCES THEME(id_theme) ON DELETE CASCADE,
                    UNIQUE KEY unique_paper_theme (id_paper, id_theme)
                )
            """))
            print("✅ Tabla PAPER_THEME creada")
        
        # 4. Asegurar que existan temas básicos
        themes = [
            ('Microgravity Effects', 'Efectos de microgravedad en sistemas biológicos', '#3498db'),
            ('Immune System', 'Cambios en el sistema inmune en el espacio', '#e74c3c'),
            ('Cell Biology', 'Biología celular y molecular en microgravedad', '#2ecc71'),
            ('Space Medicine', 'Aplicaciones médicas y de salud para astronautas', '#9b59b6'),
            ('Plant Biology', 'Crecimiento y desarrollo de plantas en el espacio', '#27ae60')
        ]
        
        for theme_name, description, color in themes:
            # Verificar si el tema existe
            result = session.execute(
                text("SELECT id_theme FROM THEME WHERE theme_name = :name"), 
                {'name': theme_name}
            ).fetchone()
            
            if not result:
                session.execute(text("""
                    INSERT INTO THEME (theme_name, description, color) 
                    VALUES (:name, :desc, :color)
                """), {'name': theme_name, 'desc': description, 'color': color})
                print(f"✅ Tema creado: {theme_name}")
        
        session.commit()
        print("🎉 Estructura de base de datos corregida completamente")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        session.rollback()
        raise
    finally:
        session.close()

if __name__ == "__main__":
    fix_database_tables()