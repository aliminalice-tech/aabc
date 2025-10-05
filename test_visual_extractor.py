# test_visual_extractor.py
from visual_extractor import VisualElementsExtractor

url = "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4136787/"
extractor = VisualElementsExtractor(url, "test_output")
soup = extractor.fetch_page_content()

if soup:
    metadata = extractor.extract_metadata(soup)
    print("\n=== METADATOS EXTRAÍDOS ===")
    for key, value in metadata.items():
        print(f"{key}: {value}")