// The topic an ayah falls in, and its title. Run:  kotlin kotlin.main.kts 2 255
@file:DependsOn("org.json:json:20240303")
import org.json.JSONObject
import java.net.URL

val base = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/"
val surah = args.getOrNull(0)?.toInt() ?: 2
val ayah = args.getOrNull(1)?.toInt() ?: 255

fun label(x: JSONObject) = "«${x.getString("title")}» (${x.getInt("from")}-${x.getInt("to")})" +
    if (x.getString("status") == "proposed") "  [proposed, awaiting review]" else ""

val version = JSONObject(URL(base + "version.json").readText())   // keep it, and take the data again when "version" changes
val topics = JSONObject(URL(base + "data/unwan.json").readText()).getJSONArray("topics")
println("version ${version.getString("version")}, $surah:$ayah")
val t = (0 until topics.length()).map { topics.getJSONObject(it) }
    .firstOrNull { it.getInt("surah") == surah && ayah in it.getInt("from")..it.getInt("to") }
if (t == null) println("no topic covers this ayah") else {
    println("topic: " + label(t))
    val parts = t.optJSONArray("parts")
    if (parts != null) (0 until parts.length()).map { parts.getJSONObject(it) }
        .firstOrNull { ayah in it.getInt("from")..it.getInt("to") }?.let { println("part:  " + label(it)) }
}
