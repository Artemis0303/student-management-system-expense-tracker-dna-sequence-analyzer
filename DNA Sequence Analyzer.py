# dna_analyzer.py

print("=== DNA Sequence Analyzer ===")

dna = input("Enter DNA Sequence: ").upper()

a_count = dna.count("A")
t_count = dna.count("T")
g_count = dna.count("G")
c_count = dna.count("C")

length = len(dna)

gc_content = ((g_count + c_count) / length) * 100

print("\n--- Results ---")
print("Sequence Length:", length)
print("A Count:", a_count)
print("T Count:", t_count)
print("G Count:", g_count)
print("C Count:", c_count)
print(f"GC Content: {gc_content:.2f}%")