// The topic an ayah falls in, and its title. Works in a browser (as a module) or in Node 18+:  node javascript.mjs 2 255
const BASE = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/";
const get = (path) => fetch(BASE + path).then((r) => r.json());

const [surah = "2", ayah = "255"] = typeof process !== "undefined" ? process.argv.slice(2) : [];
const version = await get("version.json"); // keep it, and take the data again when version.version changes
const db = await get("data/unwan.json");
const a = Number(ayah);
// An ayah where a topic starts mid-way (from_word > 1) belongs to two topics: the one ending there and the one starting.
const found = db.topics.filter((x) => x.surah === Number(surah) && a >= x.from && a <= x.to);
const label = (x) => `«${x.title}» (${x.id})${x.status === "proposed" ? "  [proposed, awaiting review]" : ""}`;

console.log(`version ${version.version}, ${surah}:${ayah}`);
if (!found.length) console.log("no topic covers this ayah");
for (const t of found) {
  console.log("topic: " + label(t));
  const p = (t.parts || []).find((x) => a >= x.from && a <= x.to);
  if (p) console.log("part:  " + label(p));
}
