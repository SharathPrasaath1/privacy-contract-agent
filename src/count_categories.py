import json
import sys
from collections import defaultdict
from pathlib import Path

# Use the path given on the command line, or find a JSON file in data/cuad
if len(sys.argv) > 1:
    json_path = Path(sys.argv[1])
else:
    matches = sorted(Path("data/cuad").rglob("*.json"))
    if not matches:
        sys.exit("No JSON file found in data/cuad. Pass the path as an argument.")
    json_path = matches[0]

print(f"Reading {json_path}")
data = json.load(open(json_path, encoding="utf-8"))["data"]
print(f"Contracts: {len(data)}")

contracts_with = defaultdict(set)  # category -> contracts with at least one label
spans = defaultdict(int)           # category -> total labelled spans
categories = set()

for doc in data:
    title = doc["title"]
    for paragraph in doc["paragraphs"]:
        for qa in paragraph["qas"]:
            category = qa["id"].rsplit("__", 1)[-1]
            categories.add(category)
            if qa["answers"]:
                contracts_with[category].add(title)
                spans[category] += len(qa["answers"])

print(f"Categories found: {len(categories)}\n")
print(f"{'Contracts':>9} {'Spans':>6}  Category")
for category in sorted(categories, key=lambda c: -len(contracts_with[c])):
    print(f"{len(contracts_with[category]):>9} {spans[category]:>6}  {category}")