# fix_comparisons_effects.py
from mysql_database import MySQLManager
from sqlalchemy import text

def fix_database_structure():
    """Corregir la estructura de la base de datos"""
    db = MySQLManager()
    session = db.get_session()
    
    try:
        print("🔧 CORRIGIENDO ESTRUCTURA DE LA BASE DE DATOS...")
        
        # 1. Verificar y corregir tabla COMPARISON
        try:
            session.execute(text("DESCRIBE COMPARISON"))
            print("✅ Tabla COMPARISON existe")
        except:
            print("❌ Tabla COMPARISON no existe, creándola...")
            session.execute(text("""
                CREATE TABLE COMPARISON (
                    id_comparison INT AUTO_INCREMENT PRIMARY KEY,
                    topic VARCHAR(500),
                    papers_supporting INT,
                    papers_against INT,
                    conclusion TEXT,
                    confidence FLOAT DEFAULT 0.8,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            print("✅ Tabla COMPARISON creada")
        
        # 2. Verificar estructura de EFFECT
        try:
            session.execute(text("DESCRIBE EFFECT"))
            print("✅ Tabla EFFECT existe")
        except:
            print("❌ Tabla EFFECT no existe, creándola...")
            session.execute(text("""
                CREATE TABLE EFFECT (
                    id_effect INT AUTO_INCREMENT PRIMARY KEY,
                    id_paper INT,
                    effect_type ENUM('positive', 'negative', 'neutral'),
                    effect_description TEXT,
                    confidence_score FLOAT DEFAULT 0.8,
                    section_source VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (id_paper) REFERENCES PAPER(id_paper)
                )
            """))
            print("✅ Tabla EFFECT creada")
        
        # 3. Verificar estructura de PAPER_THEME
        try:
            session.execute(text("DESCRIBE PAPER_THEME"))
            print("✅ Tabla PAPER_THEME existe")
        except:
            print("❌ Tabla PAPER_THEME no existe, creándola...")
            session.execute(text("""
                CREATE TABLE PAPER_THEME (
                    id_paper_theme INT AUTO_INCREMENT PRIMARY KEY,
                    id_paper INT,
                    id_theme INT,
                    confidence FLOAT DEFAULT 0.8,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (id_paper) REFERENCES PAPER(id_paper),
                    FOREIGN KEY (id_theme) REFERENCES THEME(id_theme)
                )
            """))
            print("✅ Tabla PAPER_THEME creada")
        
        session.commit()
        print("🎉 Estructura de base de datos corregida")
        
    except Exception as e:
        print(f"❌ Error corrigiendo estructura: {e}")
        session.rollback()
    finally:
        session.close()

def generate_real_comparisons():
    """Generar comparaciones reales basadas en datos existentes"""
    db = MySQLManager()
    session = db.get_session()
    
    try:
        print("\n📊 GENERANDO COMPARACIONES REALES...")
        
        # Limpiar comparaciones existentes
        session.execute(text("DELETE FROM COMPARISON"))
        
        # 1. Comparación por efecto de microgravedad en diferentes sistemas
        query = text("""
            SELECT 
                e.effect_type,
                COUNT(*) as paper_count
            FROM EFFECT e
            GROUP BY e.effect_type
        """)
        effect_stats = session.execute(query).fetchall()
        
        total_papers = sum(row.paper_count for row in effect_stats)
        positive_count = next((row.paper_count for row in effect_stats if row.effect_type == 'positive'), 0)
        negative_count = next((row.paper_count for row in effect_stats if row.effect_type == 'negative'), 0)
        neutral_count = next((row.paper_count for row in effect_stats if row.effect_type == 'neutral'), 0)
        
        if total_papers > 0:
            # Comparación 1: Balance general de efectos
            conclusion = ""
            if positive_count > negative_count:
                conclusion = f"Predominan los efectos positivos ({positive_count}/{total_papers} papers)"
            elif negative_count > positive_count:
                conclusion = f"Predominan los efectos negativos ({negative_count}/{total_papers} papers)"
            else:
                conclusion = f"Balance mixto de efectos ({positive_count} positivos, {negative_count} negativos)"
            
            session.execute(text("""
                INSERT INTO COMPARISON (topic, papers_supporting, papers_against, conclusion, confidence)
                VALUES (:topic, :supporting, :against, :conclusion, :confidence)
            """), {
                'topic': 'Balance general de efectos en biología espacial',
                'supporting': positive_count,
                'against': negative_count,
                'conclusion': conclusion,
                'confidence': 0.9
            })
            print(f"✅ Comparación 1 creada: {conclusion}")
        
        # 2. Comparación por temas específicos
        query = text("""
            SELECT 
                t.theme_name,
                e.effect_type,
                COUNT(*) as count
            FROM PAPER_THEME pt
            JOIN THEME t ON pt.id_theme = t.id_theme
            JOIN EFFECT e ON pt.id_paper = e.id_paper
            GROUP BY t.theme_name, e.effect_type
            HAVING COUNT(*) >= 2
        """)
        theme_effects = session.execute(query).fetchall()
        
        # Agrupar por tema
        themes_data = {}
        for row in theme_effects:
            if row.theme_name not in themes_data:
                themes_data[row.theme_name] = {'positive': 0, 'negative': 0, 'neutral': 0}
            themes_data[row.theme_name][row.effect_type] = row.count
        
        for theme_name, effects in themes_data.items():
            total = sum(effects.values())
            if total >= 3:  # Solo crear comparaciones con suficiente data
                supporting = effects['positive']
                against = effects['negative']
                
                if supporting + against > 0:  # Solo si hay datos positivos/negativos
                    conclusion = f"En {theme_name}, {supporting} papers muestran efectos positivos vs {against} negativos"
                    
                    session.execute(text("""
                        INSERT INTO COMPARISON (topic, papers_supporting, papers_against, conclusion, confidence)
                        VALUES (:topic, :supporting, :against, :conclusion, :confidence)
                    """), {
                        'topic': f'Tendencias en {theme_name}',
                        'supporting': supporting,
                        'against': against,
                        'conclusion': conclusion,
                        'confidence': min(0.8 + (total * 0.05), 0.95)  # Más confianza con más datos
                    })
                    print(f"✅ Comparación para {theme_name}: {supporting} vs {against}")
        
        session.commit()
        print(f"🎉 {len(themes_data)} comparaciones temáticas generadas")
        
    except Exception as e:
        print(f"❌ Error generando comparaciones: {e}")
        session.rollback()
    finally:
        session.close()

def verify_data_exists():
    """Verificar que existen datos para procesar"""
    db = MySQLManager()
    session = db.get_session()
    
    try:
        print("\n🔍 VERIFICANDO DATOS EXISTENTES...")
        
        # Verificar papers con IA
        query = text("SELECT COUNT(*) as count FROM AI_SUMMARY")
        ai_count = session.execute(query).fetchone().count
        print(f"📄 Papers con IA: {ai_count}")
        
        # Verificar efectos existentes
        query = text("SELECT COUNT(*) as count FROM EFFECT")
        effect_count = session.execute(query).fetchone().count
        print(f"🎯 Efectos: {effect_count}")
        
        # Verificar temas existentes
        query = text("SELECT COUNT(*) as count FROM THEME")
        theme_count = session.execute(query).fetchone().count
        print(f"🏷️ Temas: {theme_count}")
        
        # Verificar papers con temas
        query = text("SELECT COUNT(*) as count FROM PAPER_THEME")
        paper_theme_count = session.execute(query).fetchone().count
        print(f"📊 Papers con temas: {paper_theme_count}")
        
        return ai_count > 0
        
    except Exception as e:
        print(f"❌ Error verificando datos: {e}")
        return False
    finally:
        session.close()

def main():
    print("🚀 CORRECTOR DE COMPARACIONES Y EFECTOS")
    print("=" * 50)
    
    # Paso 1: Corregir estructura
    fix_database_structure()
    
    # Paso 2: Verificar datos
    if verify_data_exists():
        # Paso 3: Generar comparaciones reales
        generate_real_comparisons()
        
        print("\n🎉 CORRECCIÓN COMPLETADA")
        print("Puedes ejecutar: python view_comparisons.py para ver los resultados")
    else:
        print("\n⚠️  No hay suficientes datos. Ejecuta primero el procesamiento de IA:")
        print("python main.py --action process")

if __name__ == "__main__":
    main()