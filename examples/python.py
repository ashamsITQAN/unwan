"""The topic an ayah falls in, and its title. Python 3, standard library only.
Run: python python.py 2 255"""
import json, sys, urllib.request

BASE = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/"

def get(path):
    with urllib.request.urlopen(BASE + path) as r:
        return json.load(r)

surah, ayah = (int(x) for x in (sys.argv[1:3] if len(sys.argv) > 2 else ("2", "255")))
version = get("version.json")            # keep this, and take the data again when "version" changes
db = get("data/unwan.json")

def label(x):
    return f'«{x["title"]}» ({x["id"]})' + ("  [proposed, awaiting review]" if x["status"] == "proposed" else "")

print(f'version {version["version"]}, {surah}:{ayah}')
# An ayah where a topic starts mid-way (from_word > 1) belongs to two topics: the one ending there and the one starting.
found = [x for x in db["topics"] if x["surah"] == surah and x["from"] <= ayah <= x["to"]]
if not found:
    print("no topic covers this ayah")
for t in found:
    print("topic:", label(t), f'(from word {t["from_word"]})' if t["from"] == ayah and t["from_word"] > 1 else "")
    p = next((x for x in t.get("parts", []) if x["from"] <= ayah <= x["to"]), None)
    if p:
        print("part: ", label(p))
