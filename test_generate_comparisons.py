# test_generate_comparisons.py
from main import MainOrchestrator

o = MainOrchestrator()
comparisons = o.step5_generate_comparisons()
print(f"\n✅ {comparisons} comparaciones generadas")