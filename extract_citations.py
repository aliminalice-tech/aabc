import os
from dotenv import load_dotenv
from ingest_pmc_references_verbose import ingest_references_for_pmcid

load_dotenv()

# Lista de PMC IDs que quieras procesar
pmc_ids = ["PMC4136787", "PMC7998608"]  # Agrega más según tus papers

for pmcid in pmc_ids:
    print(f"\n=== Procesando {pmcid} ===")
    try:
        result = ingest_references_for_pmcid(pmcid)
        print(f"Referencias: {result['refs_parsed']}, Citaciones: {result['edges_created']}")
    except Exception as e:
        print(f"Error: {e}")