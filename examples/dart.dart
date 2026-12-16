// The topic an ayah falls in, and its title. Dart 3 / Flutter (package:http):  dart run dart.dart 2 255
import 'dart:convert';
import 'package:http/http.dart' as http;

const base = 'https://raw.githubusercontent.com/ashamsITQAN/unwan/main/';

String label(Map x) => '«${x['title']}» (${x['from']}-${x['to']})' +
    (x['status'] == 'proposed' ? '  [proposed, awaiting review]' : '');

Future<void> main(List<String> args) async {
  final surah = args.length > 1 ? int.parse(args[0]) : 2, ayah = args.length > 1 ? int.parse(args[1]) : 255;
  final version = jsonDecode((await http.get(Uri.parse('${base}version.json'))).body); // keep it; fetch again when it changes
  final db = jsonDecode(utf8.decode((await http.get(Uri.parse('${base}data/unwan.json'))).bodyBytes));
  print('version ${version['version']}, $surah:$ayah');
  final t = (db['topics'] as List).cast<Map>().where((x) => x['surah'] == surah && ayah >= x['from'] && ayah <= x['to']).firstOrNull;
  if (t == null) return print('no topic covers this ayah');
  print('topic: ${label(t)}');
  final p = ((t['parts'] ?? []) as List).cast<Map>().where((x) => ayah >= x['from'] && ayah <= x['to']).firstOrNull;
  if (p != null) print('part:  ${label(p)}');
}
