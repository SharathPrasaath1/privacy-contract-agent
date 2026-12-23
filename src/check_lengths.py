import statistics
from src.data import load_splits, load_cuad, get_text

splits = load_splits()
cuad = load_cuad()
lengths = [len(get_text(cuad[t]).split()) for t in splits["val"]]

print("validation contracts:", len(lengths))
print("shortest:", min(lengths))
print("median:", int(statistics.median(lengths)))
print("longest:", max(lengths))
print("first 20 total words:", sum(lengths[:20]))