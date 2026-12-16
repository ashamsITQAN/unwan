<?php
// The topic an ayah falls in, and its title. PHP 8:  php php.php 2 255
$base = "https://raw.githubusercontent.com/ashamsITQAN/unwan/main/";
[$surah, $ayah] = [(int)($argv[1] ?? 2), (int)($argv[2] ?? 255)];
$version = json_decode(file_get_contents($base . "version.json"), true); // keep it; fetch again when it changes
$db = json_decode(file_get_contents($base . "data/unwan.json"), true);
$label = fn($x) => "«{$x['title']}» ({$x['from']}-{$x['to']})" . ($x['status'] === 'proposed' ? '  [proposed, awaiting review]' : '');

echo "version {$version['version']}, $surah:$ayah\n";
foreach ($db['topics'] as $t) {
    if ($t['surah'] !== $surah || $ayah < $t['from'] || $ayah > $t['to']) continue;
    echo "topic: " . $label($t) . "\n";
    foreach ($t['parts'] ?? [] as $p) if ($ayah >= $p['from'] && $ayah <= $p['to']) echo "part:  " . $label($p) . "\n";
    exit;
}
echo "no topic covers this ayah\n";
