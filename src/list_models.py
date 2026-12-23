import json
import urllib.request

with urllib.request.urlopen("https://openrouter.ai/api/v1/models") as r:
    models = json.load(r)["data"]
for m in models:
    if m["id"].endswith(":free"):
        print(m["id"], "| context:", m.get("context_length"))