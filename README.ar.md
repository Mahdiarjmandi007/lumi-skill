<div align="center">

<img src="assets/banner.png" alt="لومي — وكيلك الشخصي للتعلّم والدراسة" width="100%" />

<h1>لومي — وكيل ذكي للتعلّم والدراسة</h1>

<p>مهارة ذكاء اصطناعي موثّقة بالمصادر (Agent Skill) للطلبة والمطوّرين، تحوّل الكتب الدراسية والملخصات والمحاضرات إلى جلسات تعليمية تفاعلية وبطاقات مراجعة واختبارات وخطط دراسية ومواد علمية مدقّقة.</p>

<p><a href="README.md">English</a> · <a href="README.fa.md">فارسی</a> · <strong>العربية</strong></p>

![Version](https://img.shields.io/badge/version-v1.1.0-00A8FF?style=for-the-badge)
![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-0EA5E9?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-00A8FF?style=for-the-badge&logo=python&logoColor=white)
![Commands](https://img.shields.io/badge/Commands-18_%2Flumi--*-0EA5E9?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-00A8FF?style=for-the-badge)

<p>
  <a href="#why-lumi">لماذا لومي؟</a> ·
  <a href="#features">الميزات</a> ·
  <a href="#commands">الأوامر</a> ·
  <a href="#quick-start">البدء السريع</a> ·
  <a href="#scripts-capabilities">السكربتات والقدرات</a> ·
  <a href="#project-structure">بنية المشروع</a> ·
  <a href="#contributing">المساهمة</a> ·
  <a href="#license">الترخيص</a>
</p>

</div>

---

<a id="why-lumi"></a>
## لماذا لومي؟

تتعجّل معظم مساعدات الذكاء الاصطناعي في إعطائك الإجابة الجاهزة. **أمّا لومي، فصُمّم ليعينك على الفهم الحقيقي.**

يُحزَم لومي بوصفه مهارةً مستقلةً ([Agent Skill](https://agentskills.io/)) في [SKILL.md](./SKILL.md)، ويرتكز على ثلاثة مبادئ أساسية:

- **التعلّم قبل التلقين**: يرافقك بأسئلة سقراطية وتلميحات متدرّجة وتكرار متباعد بدل حرق الإجابات عليك.
- **الاستناد إلى المصدر**: يربط كل معلومة بموادك الدراسية الفعلية (`SOURCE_SUPPORTED` أو `DERIVED` أو `SUPPLEMENTARY` أو `UNVERIFIED` أو `UNCERTAIN`)، فلا يختلق إحالاتٍ ولا يلفّق أرقام صفحات.
- **الدقة قبل الشمولية الشكلية**: إذا كانت الصفحة ممسوحةً ضوئيًا أو ضبابيةً أو غير مقروءة، أبلغك لومي بموضعها الدقيق وحالة استخراجها بدل التخمين.

---

<a id="features"></a>
## الميزات

- **تعليم تفاعلي ودراسة متكيّفة**
  - جلسات تعلّم سقراطية (`/lumi-learn`) وشرح للمفاهيم من زوايا متعدّدة (`/lumi-explain` — شرح مبسّط أو تقني أو تشبيه أو مثال محلول).
  - حلّ مسائل خطوةً بخطوة (`/lumi-practice`) مع تلميحات متدرّجة وتتبع مستمر للتقدّم (`/lumi-progress`).
  - خطط دراسية مخصّصة (`/lumi-plan`)، وتقييم للجاهزية للامتحان (`/lumi-exam`)، ومراجعات وفق التكرار المتباعد بأسلوب SM-2 (`/lumi-review`).

- **مواد دراسية وترجمة موثّقة بالمصادر**
  - فحص المصادر واستخراجها صفحةً بصفحة (`/lumi-analyze`) قبل إنتاج أي مادة تعليمية.
  - ملخصات متعدّدة المستويات (`/lumi-summary`)، ودمج الملاحظات من عدّة مصادر وتنظيمها (`/lumi-notes`)، وإعداد الكتب الدراسية ودفاتر التمارين وأدلة المراجعة (`/lumi-create`).
  - ترجمة تعليمية (`/lumi-translate`) تدعم الطباعة العربية والفارسية من اليمين إلى اليسار (RTL) بصورةٍ أصيلة مع التصدير إلى HTML وPDF وDOCX.

- **استرجاع نشط واختبارات ورسوم توضيحية**
  - بطاقات استذكار جاهزة لبرنامج Anki (`/lumi-cards`) تُصدَّر بصيغ `.tsv` و`.csv` و`.txt` و`.json` و`.apkg`.
  - اختبارات تشخيصية وتقييمات (`/lumi-quiz`) لكشف مواطن الضعف بدقة.
  - خرائط مفاهيم ورسوم بيانية بصيغة SVG (`/lumi-map`) مفحوصة الأبعاد وسليمة البنية من حيث XML.

- **تدقيق التغطية وتقارير واضحة**
  - تدقيق حتمي لتغطية المصدر على مستوى المقاطع (`/lumi-audit`) يصنّف كل قسم إلى `FULLY_COVERED` أو `PARTIALLY_COVERED` أو `OMITTED` أو `UNREADABLE`.
  - تقارير إنتاج مهيكلة (`/lumi-report` ← `generation-report.md`) توثّق ما غُطّي وما تُرك وما جرى التحقق منه.

---

<a id="commands"></a>
## الأوامر

جميع الأوامر **الـ 18** منفّذةٌ وموجّهةٌ عبر [SKILL.md](./SKILL.md):

### التعلّم والتدريس

| الأمر | الوظيفة | الدليل |
|---|---|---|
| `/lumi-help` | عرض الأوامر المتاحة وطريقة الاستخدام وقدرات البيئة الحالية | [commands/help.md](./commands/help.md) |
| `/lumi-learn` | بدء جلسة تعلّم تفاعلية متكيّفة | [commands/learn.md](./commands/learn.md) |
| `/lumi-explain` | شرح المفاهيم الصعبة (بأسلوب مبسّط أو تقني أو تشبيهي أو بمثال محلول) | [commands/explain.md](./commands/explain.md) |
| `/lumi-practice` | تدريب تفاعلي على حل المسائل مع تلميحات متدرّجة | [commands/practice.md](./commands/practice.md) |
| `/lumi-plan` | إعداد خطة دراسية مخصّصة وقابلة للتعديل | [commands/plan.md](./commands/plan.md) |
| `/lumi-exam` | الاستعداد للامتحان وتقدير مستوى الجاهزية | [commands/exam.md](./commands/exam.md) |
| `/lumi-progress` | مراجعة التقدّم المحفوظ وتقديرات الإتقان | [commands/progress.md](./commands/progress.md) |
| `/lumi-review` | إجراء جلسات مراجعة بالتكرار المتباعد | [commands/review.md](./commands/review.md) |

### المواد الدراسية والاسترجاع والتحقق

| الأمر | الوظيفة | الدليل |
|---|---|---|
| `/lumi-analyze` | فحص المصادر التعليمية واستخراجها مع بيان حالة كل صفحة | [commands/analyze.md](./commands/analyze.md) |
| `/lumi-summary` | إعداد ملخصات متعدّدة المستويات موثّقة بالمصدر | [commands/summary.md](./commands/summary.md) |
| `/lumi-notes` | جمع الملاحظات الدراسية من عدّة مصادر وتنظيمها | [commands/notes.md](./commands/notes.md) |
| `/lumi-create` | إنشاء كتب دراسية ومذكرات مراجعة ودفاتر تمارين وأدلة دراسة | [commands/create.md](./commands/create.md) |
| `/lumi-translate` | ترجمة المحتوى التعليمي (مع دعمٍ أصيلٍ للاتجاه RTL) | [commands/translate.md](./commands/translate.md) |
| `/lumi-cards` | توليد بطاقات استرجاع نشط وحزم Anki | [commands/cards.md](./commands/cards.md) |
| `/lumi-quiz` | إعداد اختبارات تشخيصية وتقييمية | [commands/quiz.md](./commands/quiz.md) |
| `/lumi-map` | توليد خرائط مفاهيم ورسوم بيانية بصيغة SVG والتحقق منها | [commands/map.md](./commands/map.md) |
| `/lumi-audit` | تدقيق تغطية المصدر والتحقق من توثيق الادعاءات | [commands/audit.md](./commands/audit.md) |
| `/lumi-report` | إنشاء تقرير مهيكل في الملف `generation-report.md` | [commands/report.md](./commands/report.md) |

---

<a id="quick-start"></a>
## البدء السريع

### 1. المتطلبات الأساسية

- **Python 3.10+** (تعتمد جميع السكربتات الأساسية وسكربتات التحقق على مكتبة بايثون القياسية)

### 2. التثبيت بوصفه Agent Skill

جذر المستودع **نفسه** هو حزمة المهارة (`SKILL.md` في الجذر):

- **أداة سطر الأوامر Skills (موصى به — Claude Code وCursor وAntigravity وGemini CLI وغيرها)**:
  ```bash
  npx skills add itsnyxdev/lumi-skill
  ```
- **Antigravity (نسخة محلية)**: يتعرّف عليه تلقائيًا عبر `.agents/skills/lumi -> ../..` بمجرّد فتح المستودع.
- **التثبيت اليدوي (Symlink / نسخ)**: اربط جذر المستودع رمزيًا (symlink) أو انسخه إلى مجلد المهارات في أداتك:
  ```bash
  # مثال: إنشاء رابط رمزي لـ Claude Code أو Gemini CLI
  ln -s /path/to/lumi-skill ~/.claude/skills/lumi
  # أو
  ln -s /path/to/lumi-skill ~/.gemini/skills/lumi
  ```

### 3. ابدأ الدراسة

بعد تحميل لومي في مساعدك الذكي، جرّب أيًّا من أوامر `/lumi-*`:

```text
/lumi-help
/lumi-analyze ./notes/lecture-01.pdf
/lumi-learn "Eigenvalues and Eigenvectors"
/lumi-cards ./chapters/chapter-03.md
```

### 4. تحقّق من سلامة الإعداد

شغّل مدقّق المهارة المدمج ومجموعة الاختبارات:

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

---

<a id="scripts-capabilities"></a>
## السكربتات والقدرات

يضمّ لومي أدوات بايثون حتميةً في مجلد `scripts/` حتى يعتمد الاستخراج والتصدير والتكرار المتباعد والتدقيق على تنفيذٍ برمجيٍّ مضبوط لا على التخمين:

| السكربت | الوظيفة | مثال |
|---|---|---|
| `scripts/validate_skill.py` | التحقق من ترويسة `SKILL.md` وبنية جذر Agent Skills | `python3 scripts/validate_skill.py` |
| `scripts/extract_source.py` | استخراج `.md` و`.txt` و`.html` و`.pdf` و`.docx` و`.pptx` مع حالة كل صفحة | `python3 scripts/extract_source.py --check-capabilities` |
| `scripts/export_document.py` | تصدير أدلة الدراسة إلى `.md` و`.html` (RTL/LTR) و`.pdf` و`.docx` | `python3 scripts/export_document.py --check-capabilities` |
| `scripts/generate_anki.py` | تصدير البطاقات إلى `.tsv` و`.csv` و`.txt` و`.json` و`.apkg` | `python3 scripts/generate_anki.py --check-capabilities` |
| `scripts/validate_svg.py` | فحص خرائط المفاهيم SVG من حيث سلامة XML والأبعاد | `python3 scripts/validate_svg.py diagram.svg` |
| `scripts/learning_state.py` | إدارة `.lumi-state.json` للإتقان والأخطاء الشائعة ومراجعات SM-2 | `python3 scripts/learning_state.py --help` |
| `scripts/audit_coverage.py` | إجراء تدقيقٍ حتميٍّ لتغطية المصدر على مستوى المقاطع | `python3 scripts/audit_coverage.py --help` |
| `scripts/generate_report.py` | بناء ملخصات مهيكلة في `generation-report.md` | `python3 scripts/generate_report.py --help` |

<details>
<summary>مصفوفة القدرات والحزم الاختيارية (تُفحَص تلقائيًا عند التشغيل)</summary>

يعمل لومي مباشرةً بمكتبة بايثون القياسية، ويكتشف الحزم الاختيارية تلقائيًا متى ما توفّرت:

| القدرة | المدمج (Stdlib) | الحزم الاختيارية (تُكتشَف عند التشغيل) |
|---|---|---|
| استخراج المدخلات | `.md`، `.txt`، `.html` | `.pdf` (`pymupdf` / `pdfplumber` / `pypdf`)، `.docx` (`python-docx`)، `.pptx` (`python-pptx`) |
| تصدير المستندات | `.md`، `.html` (RTL/LTR) | `.pdf` (`weasyprint`)، `.docx` (`python-docx`) |
| تصدير البطاقات / Anki | `.tsv`، `.csv`، `.txt`، `.json` | `.apkg` (`genanki`) |
| الرسوم والتحقق | فحص XML وأبعاد SVG | — |
| حالة التعلّم | حفظ JSON (`.lumi-state.json`) وتكرار متباعد بأسلوب SM-2 | — |

افحص قدرات بيئتك النشطة في أي وقت:

```bash
python3 scripts/extract_source.py --check-capabilities
python3 scripts/export_document.py --check-capabilities
python3 scripts/generate_anki.py --check-capabilities
```

</details>

---

<a id="project-structure"></a>
## بنية المشروع

```text
lumi-skill/
├── SKILL.md                  # نقطة دخول Agent Skills وموجّه أوامر /lumi-*
├── README.md                 # نظرة عامة ودليل البدء السريع والمرجع (بالإنجليزية)
├── README.fa.md              # ملف README بالفارسية (فارسی)
├── README.ar.md              # ملف README بالعربية (العربية)
├── CHANGELOG.md              # سجل الإصدارات (Keep a Changelog)
├── CONTRIBUTING.md           # قواعد المساهمة وصيغة الالتزامات
├── LICENSE                   # رخصة MIT
├── assets/                   # الأصول المرئية (banner.png)
├── commands/                 # أدلة الأوامر لجميع أوامر /lumi-* الـ 18
├── workflows/                # مسارات عمل معيارية (التعلّم، التحليل، التدقيق، التصدير...)
├── references/               # قواعد التوثيق وأساليب التعليم ومواصفات RTL وAnki وSVG
├── scripts/                  # أدوات سطر أوامر ومدقّقات بلغة بايثون (Stdlib-first)
├── tests/                    # اختبارات آلية للوحدات والتكامل (v0.1.0–v1.1.0)
├── .github/workflows/        # أتمتة الإصدارات (تغليف حزمة lumi-skill.skill)
└── .agents/skills/lumi       # رابط رمزي لجذر المستودع لاكتشافه في Antigravity
```

---

<a id="contributing"></a>
## المساهمة

نرحّب بمساهماتكم! يُرجى قراءة [CONTRIBUTING.md](./CONTRIBUTING.md) قبل فتح طلب سحب (Pull Request):

- **قاعدة البنية**: أبقِ `SKILL.md` في جذر المستودع، ولا تنسخه داخل `.agents/skills/lumi/`.
- **التحقق قبل الدمج**:
  ```bash
  python3 scripts/validate_skill.py
  python3 -m unittest discover -s tests -v
  ```

---

<a id="license"></a>
## الترخيص

هذا المشروع مرخّصٌ بموجب **رخصة MIT** — راجع [LICENSE](./LICENSE) للتفاصيل.
