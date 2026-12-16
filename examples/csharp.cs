// The topic an ayah falls in, and its title. .NET 8 (top-level program):  dotnet run 2 255
using System.Net.Http;
using System.Text.Json;

const string Base = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/";
int surah = args.Length > 1 ? int.Parse(args[0]) : 2, ayah = args.Length > 1 ? int.Parse(args[1]) : 255;
using var http = new HttpClient();
var version = JsonDocument.Parse(await http.GetStringAsync(Base + "version.json")).RootElement; // keep it; fetch again when it changes
var topics = JsonDocument.Parse(await http.GetStringAsync(Base + "data/unwan.json")).RootElement.GetProperty("topics");

string Label(JsonElement x) => $"«{x.GetProperty("title").GetString()}» ({x.GetProperty("from")}-{x.GetProperty("to")})" +
    (x.GetProperty("status").GetString() == "proposed" ? "  [proposed, awaiting review]" : "");
bool In(JsonElement x) => ayah >= x.GetProperty("from").GetInt32() && ayah <= x.GetProperty("to").GetInt32();

Console.WriteLine($"version {version.GetProperty("version").GetString()}, {surah}:{ayah}");
foreach (var t in topics.EnumerateArray())
{
    if (t.GetProperty("surah").GetInt32() != surah || !In(t)) continue;
    Console.WriteLine("topic: " + Label(t));
    if (t.TryGetProperty("parts", out var parts))
        foreach (var p in parts.EnumerateArray()) if (In(p)) Console.WriteLine("part:  " + Label(p));
    return;
}
Console.WriteLine("no topic covers this ayah");
