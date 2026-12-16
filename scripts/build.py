"""Builds every file in data/, version.json and viewer.html from the three files in source/, as they were received.
Python 3, standard library only.   Usage: python -I scripts/build.py <version> <date>

source/topics.csv               the thematic division: sura, aya (first ayah), end (last ayah), text, TITLE
source/topic-titles.csv         a title for each division: sura, aya, end, title, source («الملف الأصلي» or «مقترح»)
source/topic-subdivisions.csv   the long topics split in parts: sura, aya, end, title, parent_aya, parent_end, parent_title, page_from, page_to
source/topic-splits.csv         the author's added starts: the topic holding ayah `aya` is cut there (title, before_title)
source/word-boundaries.csv      the author's corrections: the topic that holds ayah `aya` starts at word `word` of it (not at the ayah's start),
                                and the topic before it ends at the word before

Nothing in source/ is corrected here. A row that cannot be used is left out and listed in data/unwan.json under "skipped",
and ayat no topic covers are listed under "uncovered" (see DATA-ISSUES.md)."""
import csv, json, os, sqlite3, sys, hashlib

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
VER, DATE = sys.argv[1], sys.argv[2]
S, D = os.path.join(R, "source"), os.path.join(R, "data")
AYAHS = [7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,
         54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,
         19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
assert sum(AYAHS) == 6236
rd = lambda f: list(csv.DictReader(open(os.path.join(S, f), encoding="utf-8-sig", newline="")))
STATUS = {"الملف الأصلي": "original", "مقترح": "proposed"}

titles = {(int(r["sura"]), int(r["aya"]), int(r["end"])): (r["title"].strip(), STATUS[r["source"].strip()]) for r in rd("topic-titles.csv")}
parts = {}
for r in rd("topic-subdivisions.csv"):
    parts.setdefault((int(r["sura"]), int(r["parent_aya"]), int(r["parent_end"])), []).append(
        {"id": f'{r["sura"]}:{r["aya"]}-{r["end"]}', "surah": int(r["sura"]), "from": int(r["aya"]), "to": int(r["end"]),
         "title": r["title"].strip(), "status": "proposed", "page_from": int(r["page_from"]), "page_to": int(r["page_to"])})
for k, v in parts.items():
    v.sort(key=lambda x: x["from"])
    assert [a for x in v for a in range(x["from"], x["to"] + 1)] == list(range(k[1], k[2] + 1)), f"parts do not cover {k}"

for ps in parts.values():
    for p in ps: p["from_word"], p["to_word"] = 1, None

topics, skipped = [], []
for r in rd("topics.csv"):
    s, a, e = int(r["sura"]), int(r["aya"]), int(r["end"])
    if e < a or e > AYAHS[s - 1]: skipped.append({"surah": s, "from": a, "to": e, "why": "end before start" if e < a else "past the surah"}); continue
    own = (r.get("TITLE") or "").strip()
    title, status = (own, "original") if own else titles.get((s, a, e), ("", "untitled"))
    t = {"id": f"{s}:{a}-{e}", "surah": s, "from": a, "from_word": 1, "to": e, "to_word": None, "title": title, "status": status}
    if (s, a, e) in parts: t["parts"] = parts.pop((s, a, e))
    topics.append(t)
assert not parts, f"parts whose parent topic is not in topics.csv: {list(parts)}"
topics.sort(key=lambda t: (t["surah"], t["from"]))
# The author's added starts (source/topic-splits.csv): the topic holding ayah `aya` is cut there, each side with its own title.
for r in rd("topic-splits.csv"):
    s_, a_ = int(r["sura"]), int(r["aya"])
    i = next(i for i, t in enumerate(topics) if t["surah"] == s_ and t["from"] < a_ <= t["to"])
    t = topics[i]
    assert "parts" not in t, f"cannot split {s_}:{a_}"
    new = {**t, "from": a_, "title": r["title"].strip(), "status": "proposed"}
    t["to"], t["title"] = a_ - 1, r["before_title"].strip()
    topics.insert(i + 1, new)
for x, y in zip(topics, topics[1:]):
    assert x["surah"] != y["surah"] or y["from"] > x["to"], f'overlap {x["id"]} / {y["id"]}'
# Word-level starts: the topic holding (s, a) starts at word w; the topic before it now runs to (a, w - 1).
for r in rd("word-boundaries.csv"):
    s, a, w = int(r["sura"]), int(r["aya"]), int(r["word"])
    i = next(i for i, t in enumerate(topics) if t["surah"] == s and t["from"] <= a <= t["to"])
    t, prev = topics[i], topics[i - 1]
    assert t["from"] == a and w > 1 and prev["surah"] == s and prev["to"] == a - 1 and "parts" not in t and "parts" not in prev, f"cannot apply {s}:{a}:{w}"
    t["from_word"], t["starts_with"] = w, r["starts_with"].strip()
    prev["to"], prev["to_word"] = a, w - 1
for t in topics:   # the id shows a word only where the topic starts or ends inside an ayah: 2:196-200:10, 2:200:11-202
    t["id"] = f'{t["surah"]}:{t["from"]}' + (f':{t["from_word"]}' if t["from_word"] > 1 else "") + f'-{t["to"]}' + (f':{t["to_word"]}' if t["to_word"] else "")
covered = {(t["surah"], a) for t in topics for a in range(t["from"], t["to"] + 1)}
uncovered = {str(s): [a for a in range(1, AYAHS[s - 1] + 1) if (s, a) not in covered] for s in range(1, 115)}
uncovered = {k: v for k, v in uncovered.items() if v}
finest = [p for t in topics for p in (t.get("parts") or [t])]

NOTE = "العناوين المعلَّمة «proposed» مقترحة آليًّا وتنتظر المراجعة العلمية، فلا تُعرض على أنها عناوين معتمدة."
full = {
    "name": "العنوان لموضوعات القرآن", "version": VER, "date": DATE, "note": NOTE,
    "fields": {
        "id": "سورة:أول آية-آخر آية، وتُذكر الكلمة إذا بدأ الموضوع أو انتهى داخل آية: 2:196-200:10 ثم 2:200:11-202",
        "surah": "رقم السورة", "from": "أول آية في الموضوع", "to": "آخر آية فيه (المدى شامل للطرفين)",
        "from_word": "الكلمة التي يبدأ منها الموضوع في آيته الأولى (١ في الغالب). الكلمات بترقيم quran.com بلا علامات الوقف",
        "to_word": "آخر كلمة من الموضوع في آيته الأخيرة، أو null إن انتهى بانتهاء الآية",
        "starts_with": "أول كلمات الموضوع، إذا بدأ من وسط آية",
        "title": "عنوان الموضوع",
        "status": "original: عنوان من الملف الأصلي · proposed: عنوان مقترح آليًّا ينتظر المراجعة · untitled: بلا عنوان",
        "parts": "إن وُجدت: الموضوع الطويل مقسّمًا أجزاءً متتالية تغطي آياته كلها، ولكل جزء page_from وpage_to (صفحات مصحف المدينة ١٤٤١ التي يقع فيها)",
        "uncovered": "آيات لا يقع عليها موضوع في الملف الأصلي",
        "skipped": "صفوف في الملف الأصلي لم تُستعمل، وسبب ذلك",
    },
    "counts": {
        "topics": len(topics), "parts": sum(len(t.get("parts", [])) for t in topics), "split_topics": sum(1 for t in topics if "parts" in t),
        "finest": len(finest), "mid_ayah_starts": sum(1 for t in topics if t["from_word"] > 1), "original_titles": sum(1 for t in topics if t["status"] == "original"),
        "proposed_titles": sum(1 for x in topics + [p for t in topics for p in t.get("parts", [])] if x["status"] == "proposed"),
    },
    "topics": topics, "uncovered": uncovered, "skipped": skipped,
}
os.makedirs(D, exist_ok=True)
json.dump(full, open(os.path.join(D, "unwan.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)

# Compact: the finest level only, per surah, as [from, to, title, proposed (1) or not (0), from_word, to_word (0 = to the ayah's end)].
compact = {}
for x in finest: compact.setdefault(str(x["surah"]), []).append([x["from"], x["to"], x["title"], 1 if x["status"] == "proposed" else 0, x["from_word"], x["to_word"] or 0])
json.dump(compact, open(os.path.join(D, "unwan-compact.json"), "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))

with open(os.path.join(D, "unwan.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "surah", "from", "from_word", "to", "to_word", "level", "parent", "title", "status", "page_from", "page_to"])
    for t in topics:
        w.writerow([t["id"], t["surah"], t["from"], t["from_word"], t["to"], t["to_word"] or "", 1, "", t["title"], t["status"], "", ""])
        for p in t.get("parts", []): w.writerow([p["id"], p["surah"], p["from"], 1, p["to"], "", 2, t["id"], p["title"], p["status"], p["page_from"], p["page_to"]])

db = os.path.join(D, "unwan.sqlite")
if os.path.exists(db): os.remove(db)
c = sqlite3.connect(db)
c.executescript('''
CREATE TABLE topics (id TEXT PRIMARY KEY, surah INTEGER, from_ayah INTEGER, from_word INTEGER, to_ayah INTEGER, to_word INTEGER,
                     title TEXT, status TEXT, has_parts INTEGER);   -- to_word NULL: to the end of to_ayah
CREATE TABLE parts (id TEXT PRIMARY KEY, topic TEXT REFERENCES topics(id), surah INTEGER, from_ayah INTEGER, to_ayah INTEGER,
                    title TEXT, status TEXT, page_from INTEGER, page_to INTEGER);
CREATE TABLE uncovered (surah INTEGER, ayah INTEGER);    -- ayat no topic covers in the source
CREATE INDEX topics_surah ON topics(surah, from_ayah);
CREATE INDEX parts_surah ON parts(surah, from_ayah);
-- The finest level: a topic's parts where it has them, else the topic itself.
CREATE VIEW finest AS
  SELECT id, surah, from_ayah, from_word, to_ayah, to_word, title, status, id AS topic FROM topics WHERE has_parts = 0
  UNION ALL SELECT id, surah, from_ayah, 1, to_ayah, NULL, title, status, topic FROM parts;
''')
for t in topics:
    c.execute("INSERT INTO topics VALUES (?,?,?,?,?,?,?,?,?)", (t["id"], t["surah"], t["from"], t["from_word"], t["to"], t["to_word"], t["title"], t["status"], 1 if "parts" in t else 0))
    for p in t.get("parts", []):
        c.execute("INSERT INTO parts VALUES (?,?,?,?,?,?,?,?,?)", (p["id"], t["id"], p["surah"], p["from"], p["to"], p["title"], p["status"], p["page_from"], p["page_to"]))
for s, l in uncovered.items():
    for a in l: c.execute("INSERT INTO uncovered VALUES (?,?)", (int(s), a))
c.commit()
with open(os.path.join(D, "unwan.sql"), "w", encoding="utf8", newline="\n") as f:
    for line in c.iterdump(): f.write(line + "\n")
c.close()

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
files = ["unwan.json", "unwan-compact.json", "unwan.csv", "unwan.sqlite", "unwan.sql"]
v = {"version": VER, "date": DATE, **full["counts"], "files": {f: {"sha256": sha(os.path.join(D, f)), "bytes": os.path.getsize(os.path.join(D, f))} for f in files}}
json.dump(v, open(os.path.join(R, "version.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)

tpl = open(os.path.join(R, "scripts", "viewer.tpl.html"), encoding="utf8").read()
open(os.path.join(R, "viewer.html"), "w", encoding="utf8").write(tpl.replace("/*DATA*/null", json.dumps(full, ensure_ascii=False, separators=(",", ":"))))
print(json.dumps(v, ensure_ascii=False, indent=1))
print("skipped:", skipped)
print("uncovered:", uncovered)
