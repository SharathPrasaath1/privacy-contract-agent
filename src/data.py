import json
from pathlib import Path


def load_splits(path="splits/splits.json"):
    return json.load(open(path))


def load_cuad(folder="data/cuad"):
    """Return {title: document} for all 510 contracts."""
    json_path = sorted(Path(folder).rglob("*.json"))[0]
    data = json.load(open(json_path, encoding="utf-8"))["data"]
    return {doc["title"]: doc for doc in data}


def get_text(doc):
    """The full contract text."""
    return doc["paragraphs"][0]["context"]


def get_gold(doc, categories):
    """{category: [labelled passages]} for the chosen categories."""
    gold = {c: [] for c in categories}
    for qa in doc["paragraphs"][0]["qas"]:
        category = qa["id"].rsplit("__", 1)[-1]
        if category in gold:
            gold[category] = [a["text"] for a in qa["answers"]]
    return gold