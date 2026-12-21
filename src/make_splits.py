import json
import random
from collections import defaultdict
from pathlib import Path

CATEGORIES = [
    "Cap On Liability", "Uncapped Liability", "Termination For Convenience",
    "Renewal Term", "Notice Period To Terminate Renewal", "Governing Law",
    "Anti-Assignment", "Exclusivity",
]

json_path = sorted(Path("data/cuad").rglob("*.json"))[0]
data = json.load(open(json_path, encoding="utf-8"))["data"]

titles = sorted(doc["title"] for doc in data)
random.Random(42).shuffle(titles)
n = len(titles)
split_of = {}
for i, t in enumerate(titles):
    split_of[t] = "train" if i < int(0.70 * n) else "val" if i < int(0.85 * n) else "test"

splits = {s: [t for t in titles if split_of[t] == s] for s in ("train", "val", "test")}

counts = defaultdict(lambda: defaultdict(int))
for doc in data:
    for qa in doc["paragraphs"][0]["qas"]:
        category = qa["id"].rsplit("__", 1)[-1]
        if category in CATEGORIES and qa["answers"]:
            counts[category][split_of[doc["title"]]] += 1

Path("splits").mkdir(exist_ok=True)
out = {"seed": 42, "categories": CATEGORIES, **splits}
json.dump(out, open("splits/splits.json", "w"), indent=2)

print({s: len(v) for s, v in splits.items()})
print(f"{'train':>6} {'val':>5} {'test':>5}  Category")
for c in CATEGORIES:
    print(f"{counts[c]['train']:>6} {counts[c]['val']:>5} {counts[c]['test']:>5}  {c}")