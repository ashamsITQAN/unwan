# العنوان لموضوعات القرآن

تقسيم موضوعي للقرآن الكريم كله: كل سورة مقسّمة إلى مقاطع متتالية من الآيات، كل مقطع يتناول موضوعًا واحدًا، ولكل مقطع عنوان. بيانات مفتوحة تُركَّب في أي موقع أو تطبيق أو قاعدة بيانات.

إعداد: **أحمد محمود شمس**، معلّم قرآن برواية حفص عن عاصم.

**المصدر:** مواضع التفصيل الموضوعي مقتبسة من رسالة دكتوراه للدكتورة **منى السويلمي** بعنوان «**الموضوعات القرآنية**»، مع تصرّف يسير، واجتهاد في وضع العناوين.

> **تنبيه مهم:** أكثر العناوين هنا **مقترحة آليًّا** (اقترحها الذكاء الاصطناعي) و**تنتظر المراجعة العلمية**. كل عنوان معلَّم بحالته (`status`)، فاعرض المقترح على أنه مقترح، لا على أنه عنوان معتمد.

لتصفّح البيانات دون برمجة: [`viewer.html`](viewer.html). صفحة واحدة تعمل بلا إنترنت بعد تنزيلها، وفيها:
- كل الموضوعات مرتبة بالسور، وأجزاء الموضوعات الطويلة تحتها؛
- بحث بالعنوان أو برقم الآية (مثل `2:255`)؛
- تصفية بالسورة وبحالة العنوان (أصلي أو مقترح).

## من أين جاءت البيانات

البيانات ثلاث طبقات، ومصدر كل طبقة مختلف:

| الطبقة | العدد | المصدر | الحالة `status` |
|---|---|---|---|
| **التقسيم** (من أين يبدأ كل موضوع وأين ينتهي) | ٩٦٢ موضوعًا | رسالة د. منى السويلمي «الموضوعات القرآنية» (`source/topics.csv`) | — |
| **بداية مضافة** (القلم ٤٢) | ١ | مراجعة المعدّ على ملحق الرسالة «التراكيب الواقعة في بداية الموضوعات القرآنية»، ١٦ ديسمبر ٢٠٢٦ (`source/topic-splits.csv`) | — |
| **بدايات من وسط الآية** | ١٥ موضعًا | مراجعة المعدّ، ١٦ ديسمبر ٢٠٢٦ (`source/word-boundaries.csv`) | — |
| **عناوين أصلية** | ٩ (كلها في سورة يوسف) | الملف الأصلي نفسه | `original` |
| **عناوين مقترحة** للموضوعات | ٩٥٣ | اقترحها الذكاء الاصطناعي (Claude) عند بناء تطبيق [مبين](https://mobin.app) في نوفمبر ٢٠٢٦ (`source/topic-titles.csv`) | `proposed` |
| **تقسيم الموضوعات الطويلة** وعناوين أجزائها | ٥١ موضوعًا قُسّمت إلى ١٩٦ جزءًا | اقتُرح آليًّا كذلك (`source/topic-subdivisions.csv`) | `proposed` |

الملفات في `source/` محفوظة كما وصلت، ولا يُصحَّح فيها شيء. وكل ملفات `data/` تُبنى منها.

## الأرقام

- **٩٦٣** موضوعًا في **١١٤** سورة.
- **٥١** موضوعًا طويلًا قُسّم إلى **١٩٦** جزءًا، فصار التقسيم في أدق مستوياته **١١٠٨** مقاطع.
- **٩** عناوين أصلية، و**١١٤٩** عنوانًا مقترحًا (للموضوعات ولأجزائها).
- **١٥** موضوعًا يبدأ من وسط آية، مثل البقرة ٢٠٠ من «فَمِنَ النَّاسِ مَن يَقُولُ»: فأول الآية يُختم به الموضوع السابق، وبقيتها أول الموضوع التالي. فهذه الآية في موضوعين.
- آيات لا يقع عليها موضوع: الآية الأولى في ١٨ سورة (الفاتحة، وسور تبدأ بالحروف المقطعة)، والآيتان الأوليان من الشورى، و**النجم ١–١٠** (وكذلك هي في ملحق الرسالة). انظر [DATA-ISSUES.md](DATA-ISSUES.md).

## الملفات

| الملف | ما فيه |
|---|---|
| `data/unwan.json` | البيانات كاملة: الموضوعات وأجزاؤها وحالة كل عنوان، والحقول مشروحة داخلها في `fields` |
| `data/unwan-compact.json` | أدق مستوى فقط، لكل سورة قائمة `[أول آية، آخر آية، العنوان، مقترح ١ أو ٠، كلمة البداية، كلمة النهاية (٠ = آخر الآية)]`. أول أربعة عناصر هي الصيغة التي يقرؤها تطبيق مبين |
| `data/unwan.csv` | سطر لكل موضوع ولكل جزء، و`level` ‏١ للموضوع و٢ للجزء |
| `data/unwan.sqlite` | البيانات نفسها في SQLite، بجداول مترابطة |
| `data/unwan.sql` | البيانات نفسها أوامر SQL، لأي محرك قواعد بيانات |
| `version.json` | رقم الإصدار وتاريخه، وبصمة SHA-256 لكل ملف |
| `viewer.html` | صفحة لتصفّح البيانات والبحث فيها، تُفتح في أي متصفح |

**المدى** شامل للطرفين: الموضوع `2:8-20` يبدأ بالآية ٨ من البقرة وينتهي بالآية ٢٠. وإذا بدأ الموضوع أو انتهى داخل آية ذُكرت الكلمة: `2:196-200:10` ينتهي بالكلمة العاشرة من الآية ٢٠٠، و`2:200:11-202` يبدأ بالكلمة الحادية عشرة منها. والترقيم ترقيم المصحف الكوفي (٦٢٣٦ آية)، والكلمات بترقيم quran.com بلا علامات الوقف. والصفحات في الأجزاء صفحات مصحف المدينة.

**تنبيه للمطوّر:** الآية التي يبدأ موضوع من وسطها تقع في موضوعين. فإذا بحثت عن موضوع آية فخذ كل ما يقع عليها، لا الأول وحده.

### `unwan.json`

```jsonc
{
  "name": "العنوان لموضوعات القرآن", "version": "1.0.0", "date": "2026-12-16",
  "note": "العناوين المعلَّمة «proposed» مقترحة آليًّا وتنتظر المراجعة العلمية…",
  "fields": { ... },            // شرح كل حقل
  "counts": { "topics": 962, "parts": 196, "finest": 1107, ... },
  "topics": [{
    "id": "2:49-66", "surah": 2, "from": 49, "from_word": 1, "to": 66, "to_word": null,   // to_word null: إلى آخر الآية
    "title": "نعم الله على بني إسرائيل ومقابلتهم لها بالعصيان",
    "status": "proposed",       // original | proposed | untitled
    "parts": [                  // في الموضوعات الطويلة وحدها
      { "id": "2:49-53", "surah": 2, "from": 49, "from_word": 1, "to": 53, "to_word": null, "title": "…", "status": "proposed", "page_from": 8, "page_to": 8 }, ...
    ]
  },
  { "id": "2:200:11-202", "surah": 2, "from": 200, "from_word": 11, "to": 202, "to_word": null,
    "starts_with": "فَمِنَ النَّاسِ مَن", "title": "أصناف الناس في الدعاء", "status": "proposed" }, ...],
  "uncovered": { "53": [1, 2, ...] },   // آيات لا يقع عليها موضوع في الملف الأصلي
  "skipped": [ ... ]                    // صفوف في الملف الأصلي لم تُستعمل، وسببها
}
```

### `unwan.sqlite`

```
topics(id, surah, from_ayah, from_word, to_ayah, to_word, title, status, has_parts)   -- to_word NULL: إلى آخر الآية
parts(id, topic, surah, from_ayah, to_ayah, title, status, page_from, page_to)
uncovered(surah, ayah)
finest            -- عرض (view): أجزاء الموضوع إن قُسّم، وإلا الموضوع نفسه
```

## الاستعمال وشرط التحديث

خذ الملفات من هذا المستودع مباشرة:

```
https://raw.githubusercontent.com/ashamsITQAN/unwan/main/version.json
https://raw.githubusercontent.com/ashamsITQAN/unwan/main/data/unwan.json
```

احفظ `version` من `version.json`، واقرأه من حين لآخر (عند فتح التطبيق مثلًا)، فإن تغيّر فخذ الملفات من جديد. هذا **شرط** استعمالها في المواقع والتطبيقات ([LICENSE.md](LICENSE.md))، لأن العناوين تُراجَع، فتصل المراجعة إلى المستخدمين. وإذا عرضت عنوانًا حالته `proposed` فاذكر أنه مقترح ينتظر المراجعة.

أمثلة تعرض موضوع آية وعنوانه، بلغات برمجة عدة، في [`examples/`](examples):
[Python](examples/python.py) · [JavaScript](examples/javascript.mjs) · [Swift](examples/swift.swift) · [Kotlin](examples/kotlin.main.kts) · [Dart / Flutter](examples/dart.dart) · [Go](examples/go.go) · [PHP](examples/php.php) · [C#](examples/csharp.cs) · [SQL](examples/sql.sql)

## المراجعة وإعادة البناء

العنوان الذي يُراجَع ويُعتمد يُغيَّر في `source/topic-titles.csv` (أو `source/topic-subdivisions.csv` للأجزاء). والموضوع الذي يبدأ من وسط آية يُضاف سطرًا في `source/word-boundaries.csv` (السورة، والآية، ورقم الكلمة). ثم:

```
python -I scripts/build.py <الإصدار> <التاريخ>
```

يبني كل ملفات `data/` و`version.json` و`viewer.html` (Python 3 بلا مكتبات خارجية). ويرفض البناء إن تداخل موضوعان، أو لم تغطِّ أجزاء موضوع آياته كلها.

## خلل في المصدر

ما وُجد من خلل في الملف الأصلي لا يُصلَح هنا، بل يُذكر في [DATA-ISSUES.md](DATA-ISSUES.md) ليُصلَح في مصدره.

---

# al-Unwan: topic titles for the Qur'an

A thematic division of the whole Qur'an: every surah split into consecutive runs of ayat, each run on one subject, each with a title. Open data for any website, app or database. Prepared by **Ahmad Mahmoud Shams**, Qur'an teacher in the riwayah of Hafs from Asim. **Source:** the places of the thematic division are taken, with slight changes, from the doctoral thesis of Dr. **Muna al-Suwailmi**, «al-Mawdu'at al-Qur'aniyyah»; the titles are the preparer's own effort.

> **Important:** most titles here were **proposed by AI** (Claude) and **await scholarly review**. Every title carries its `status`; show a `proposed` title as a proposal, not as an approved title.

**Where the data comes from:**
- the division itself (962 topics) and 9 titles (all in Surat Yusuf, `status: original`) come from the original file (`source/topics.csv`), after Dr. al-Suwailmi's thesis;
- 15 topics start inside an ayah, set by the author's review on 16 Dec 2026 (`source/word-boundaries.csv`). Such an ayah belongs to two topics; ids then carry the word, e.g. `2:196-200:10` and `2:200:11-202`;
- the other 953 topic titles, and the split of 51 long topics into 196 parts with their titles, were proposed by AI while building the [Mobin](https://mobin.app) app in November 2026 (`status: proposed`).

The files in `source/` are kept exactly as received; everything in `data/` is built from them.

**Files:** full JSON (`data/unwan.json`), a compact JSON of the finest level (`data/unwan-compact.json`, the format the Mobin app reads), CSV, SQLite and SQL, `version.json`, and `viewer.html` to browse and search in any browser. Ranges are inclusive; ayat are numbered as in the Kufan count (6,236).

**Use and the update condition:** take the files from this repository (raw URLs above). Store `version` from `version.json`, check it from time to time, and take the files again when it changes. This is a condition for use in websites and apps ([LICENSE.md](LICENSE.md)), so reviewed titles reach users. Examples in Python, JavaScript, Swift, Kotlin, Dart, Go, PHP, C# and SQL are in [`examples/`](examples).

**Review and rebuild:** change a reviewed title in `source/`, then run `python -I scripts/build.py <version> <date>`. Faults found in the original file are listed, not patched, in [DATA-ISSUES.md](DATA-ISSUES.md).
