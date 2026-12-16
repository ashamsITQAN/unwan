// The topic an ayah falls in, and its title. Swift 5.5+ (macOS 12 / iOS 15):  swift swift.swift 2 255
import Foundation

struct Part: Decodable { let from: Int; let to: Int; let title: String; let status: String }
struct Topic: Decodable { let surah: Int; let from: Int; let to: Int; let title: String; let status: String; let parts: [Part]? }
struct DB: Decodable { let version: String; let topics: [Topic] }

let base = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/"
let args = CommandLine.arguments
let surah = args.count > 2 ? Int(args[1])! : 2, ayah = args.count > 2 ? Int(args[2])! : 255

func label(_ title: String, _ from: Int, _ to: Int, _ status: String) -> String {
    "«\(title)» (\(from)-\(to))" + (status == "proposed" ? "  [proposed, awaiting review]" : "")
}

let data = try Data(contentsOf: URL(string: base + "data/unwan.json")!)  // check version.json first, and fetch again when it changes
let db = try JSONDecoder().decode(DB.self, from: data)
print("version \(db.version), \(surah):\(ayah)")
if let t = db.topics.first(where: { $0.surah == surah && ($0.from...$0.to).contains(ayah) }) {
    print("topic: " + label(t.title, t.from, t.to, t.status))
    if let p = t.parts?.first(where: { ($0.from...$0.to).contains(ayah) }) { print("part:  " + label(p.title, p.from, p.to, p.status)) }
} else { print("no topic covers this ayah") }
