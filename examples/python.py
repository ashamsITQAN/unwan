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
    return f'«{x["title"]}» ({x["from"]}-{x["to"]})' + ("  [proposed, awaiting review]" if x["status"] == "proposed" else "")

print(f'version {version["version"]}, {surah}:{ayah}')
t = next((x for x in db["topics"] if x["surah"] == surah and x["from"] <= ayah <= x["to"]), None)
if not t:
    print("no topic covers this ayah")
else:
    print("topic:", label(t))
    p = next((x for x in t.get("parts", []) if x["from"] <= ayah <= x["to"]), None)
    if p:
        print("part: ", label(p))
