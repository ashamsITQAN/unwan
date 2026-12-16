-- Queries on data/unwan.sqlite:  sqlite3 data/unwan.sqlite < examples/sql.sql

-- 1. The topic of al-Baqarah 255, and its part if the topic is split
SELECT t.title AS topic, t.status, p.title AS part, p.status AS part_status
FROM topics t LEFT JOIN parts p ON p.topic = t.id AND 255 BETWEEN p.from_ayah AND p.to_ayah
WHERE t.surah = 2 AND 255 BETWEEN t.from_ayah AND t.to_ayah;

-- 2. All topics of Yusuf at the finest level, in order
SELECT from_ayah, to_ayah, title, status FROM finest WHERE surah = 12 ORDER BY from_ayah;

-- 3. Titles still awaiting review, per surah
SELECT surah, COUNT(*) AS proposed FROM finest WHERE status = 'proposed' GROUP BY surah ORDER BY surah;

-- 4. The longest topics (in ayat)
SELECT id, title, to_ayah - from_ayah + 1 AS ayat FROM topics ORDER BY ayat DESC LIMIT 10;
