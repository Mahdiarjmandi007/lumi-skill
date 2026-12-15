<div align="center">

<img src="assets/banner.png" alt="لومی — دستیار هوشمند یادگیری و مطالعه" width="100%" />

<h1>لومی — دستیار هوشمند یادگیری و مطالعه</h1>

<p>یک مهارت هوش مصنوعی منبع‌محور (Agent Skill) برای دانشجویان و توسعه‌دهندگان که کتاب‌های درسی، جزوه‌ها و فایل‌های آموزشی را به آموزش تعاملی، فلش‌کارت، آزمون، برنامهٔ مطالعه و جزوه‌های مستند تبدیل می‌کند.</p>

<p><a href="README.md">English</a> · <strong>فارسی</strong> · <a href="README.ar.md">العربية</a></p>

![Version](https://img.shields.io/badge/version-v1.1.0-00A8FF?style=for-the-badge)
![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-0EA5E9?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-00A8FF?style=for-the-badge&logo=python&logoColor=white)
![Commands](https://img.shields.io/badge/Commands-18_%2Flumi--*-0EA5E9?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-00A8FF?style=for-the-badge)

<p>
  <a href="#why-lumi">چرا لومی؟</a> ·
  <a href="#features">امکانات</a> ·
  <a href="#commands">دستورها</a> ·
  <a href="#quick-start">شروع سریع</a> ·
  <a href="#scripts-capabilities">اسکریپت‌ها و قابلیت‌ها</a> ·
  <a href="#project-structure">ساختار پروژه</a> ·
  <a href="#contributing">مشارکت</a> ·
  <a href="#license">مجوز</a>
</p>

</div>

---

<a id="why-lumi"></a>
## چرا لومی؟

بیشتر دستیارهای هوش مصنوعی عجله دارند سریع جواب نهایی را تحویلتان بدهند. **لومی ساخته شده تا واقعاً یاد بگیرید.**

لومی که به‌صورت یک [Agent Skill](https://agentskills.io/) مستقل در [SKILL.md](./SKILL.md) بسته‌بندی شده است، بر سه اصل کلیدی تکیه دارد:

- **یادگیری به‌جای پاسخ آماده**: به‌جای لو دادن جواب، با پرسش‌های سقراطی، راهنمایی‌های مرحله‌به‌مرحله و مرور با فاصلهٔ زمانی (Spaced Repetition) همراهی‌تان می‌کند.
- **استناد دقیق به منبع**: هر نکته به منابع مطالعاتی خودتان مستند می‌شود (`SOURCE_SUPPORTED`، `DERIVED`، `SUPPLEMENTARY`، `UNVERIFIED` یا `UNCERTAIN`)—هرگز ارجاع جعلی یا شماره صفحهٔ ساختگی تولید نمی‌کند.
- **صداقت و دقت به‌جای کامل‌نمایی**: اگر صفحه‌ای اسکن‌شده، تار یا ناخوانا باشد، لومی به‌جای حدس زدن، مکان دقیق و وضعیت استخراج آن را گزارش می‌دهد.

---

<a id="features"></a>
## امکانات

- **آموزش تعاملی و مطالعهٔ تطبیقی**
  - جلسات یادگیری سقراطی (`/lumi-learn`) و توضیح مفاهیم از زاویه‌های مختلف (`/lumi-explain` — ساده، فنی، تشبیه یا مثال حل‌شده).
  - حل مسئلهٔ گام‌به‌گام (`/lumi-practice`) با راهنمایی‌های تدریجی و ثبت ماندگار پیشرفت (`/lumi-progress`).
  - برنامه‌ریزی مطالعهٔ شخصی‌سازی‌شده (`/lumi-plan`)، ارزیابی آمادگی امتحان (`/lumi-exam`) و مرور هوشمند با الگوریتم مشابه SM-2 (`/lumi-review`).

- **جزوه‌ها و ترجمهٔ مبتنی بر منبع**
  - بررسی و استخراج صفحه‌به‌صفحهٔ منابع (`/lumi-analyze`) پیش از تولید هر محتوای آموزشی.
  - خلاصه‌های چندسطحی (`/lumi-summary`)، ترکیب و سازمان‌دهی جزوه از چند منبع (`/lumi-notes`) و تولید کتاب درسی، کارپوشه یا راهنمای مرور (`/lumi-create`).
  - ترجمهٔ آموزشی (`/lumi-translate`) با پشتیبانی درجه‌یک از **تایپوگرافی راست‌به‌چین (RTL) فارسی** و خروجی HTML، PDF و DOCX.

- **بازیابی فعال، آزمون و نمودار**
  - ساخت فلش‌کارت‌های آمادهٔ Anki (`/lumi-cards`) با خروجی `.tsv`، `.csv`، `.txt`، `.json` یا `.apkg`.
  - طراحی آزمون‌های تشخیصی و ارزیابی (`/lumi-quiz`) برای شناسایی نقاط ضعف.
  - تولید نقشه‌های مفهومی و نمودارهای SVG استاندارد (`/lumi-map`) با بررسی خودکار ابعاد و ساختار XML.

- **ممیزی پوشش و گزارش‌دهی شفاف**
  - ممیزی قطعی پوشش منبع در سطح بخش‌ها (`/lumi-audit`) با برچسب‌گذاری `FULLY_COVERED`، `PARTIALLY_COVERED`، `OMITTED` یا `UNREADABLE`.
  - تولید گزارش ساختاریافته (`/lumi-report` ← `generation-report.md`) برای ثبت دقیق بخش‌های پوشش‌داده‌شده، جاافتاده یا راستی‌آزمایی‌شده.

---

<a id="commands"></a>
## دستورها

هر **۱۸ دستور** لومی پیاده‌سازی شده و از طریق [SKILL.md](./SKILL.md) مسیریابی می‌شوند:

### آموزش و یادگیری

| دستور | کاربرد | راهنما |
|---|---|---|
| `/lumi-help` | نمایش فهرست دستورها، نحوهٔ استفاده و قابلیت‌های فعال محیط | [commands/help.md](./commands/help.md) |
| `/lumi-learn` | شروع یک جلسهٔ یادگیری تعاملی و تطبیقی | [commands/learn.md](./commands/learn.md) |
| `/lumi-explain` | توضیح مفاهیم دشوار (ساده، فنی، تشبیهی یا همراه با مثال حل‌شده) | [commands/explain.md](./commands/explain.md) |
| `/lumi-practice` | حل تمرین تعاملی با راهنمایی‌های مرحله‌به‌مرحله | [commands/practice.md](./commands/practice.md) |
| `/lumi-plan` | ساخت برنامهٔ مطالعهٔ شخصی‌سازی‌شده و منعطف | [commands/plan.md](./commands/plan.md) |
| `/lumi-exam` | آمادگی برای امتحان و تخمین سطح آمادگی | [commands/exam.md](./commands/exam.md) |
| `/lumi-progress` | مرور پیشرفت ثبت‌شده و برآورد تسلط بر مباحث | [commands/progress.md](./commands/progress.md) |
| `/lumi-review` | برگزاری جلسات مرور با فاصلهٔ زمانی (Spaced Repetition) | [commands/review.md](./commands/review.md) |

### تولید محتوا، مرور و راستی‌آزمایی

| دستور | کاربرد | راهنما |
|---|---|---|
| `/lumi-analyze` | بررسی و استخراج منابع آموزشی با گزارش وضعیت هر صفحه | [commands/analyze.md](./commands/analyze.md) |
| `/lumi-summary` | تولید خلاصه‌های چندسطحی و مستند به منبع | [commands/summary.md](./commands/summary.md) |
| `/lumi-notes` | ترکیب و یکپارچه‌سازی جزوه‌های چندمنبعی | [commands/notes.md](./commands/notes.md) |
| `/lumi-create` | تولید کتاب درسی، جزوهٔ مرور، کارپوشه و راهنمای مطالعه | [commands/create.md](./commands/create.md) |
| `/lumi-translate` | ترجمهٔ محتوای آموزشی (با پشتیبانی کامل از RTL فارسی) | [commands/translate.md](./commands/translate.md) |
| `/lumi-cards` | ساخت فلش‌کارت‌های بازیابی فعال و بسته‌های Anki | [commands/cards.md](./commands/cards.md) |
| `/lumi-quiz` | طراحی آزمون‌های تشخیصی و ارزیابی | [commands/quiz.md](./commands/quiz.md) |
| `/lumi-map` | ساخت و اعتبارسنجی نقشه‌های مفهومی و نمودارهای SVG | [commands/map.md](./commands/map.md) |
| `/lumi-audit` | ممیزی پوشش منبع و راستی‌آزمایی ارجاع‌ها | [commands/audit.md](./commands/audit.md) |
| `/lumi-report` | تولید گزارش ساختاریافته در فایل `generation-report.md` | [commands/report.md](./commands/report.md) |

---

<a id="quick-start"></a>
## شروع سریع

### ۱. پیش‌نیازها

- **Python 3.10+** (تمامی اسکریپت‌های هسته و اعتبارسنجی تنها با کتابخانهٔ استاندارد پایتون اجرا می‌شوند)

### ۲. نصب به‌عنوان Agent Skill

ریشهٔ مخزن **خودش** بستهٔ مهارت (`SKILL.md` در ریشه) است:

- **رابط خط فرمان Skills (پیشنهادی — Claude Code، Cursor، Antigravity، Gemini CLI و سایر ابزارها)**:
  ```bash
  npx skills add itsnyxdev/lumi-skill
  ```
- **Antigravity (مخزن محلی)**: با باز کردن این مخزن، به‌صورت خودکار از مسیر `.agents/skills/lumi -> ../..` شناسایی می‌شود.
- **نصب دستی (Symlink / کپی)**: ریشهٔ مخزن را به پوشهٔ مهارت‌های ابزار خود پیوند (symlink) بزنید یا کپی کنید:
  ```bash
  # نمونه: ایجاد symlink برای Claude Code یا Gemini CLI
  ln -s /path/to/lumi-skill ~/.claude/skills/lumi
  # یا
  ln -s /path/to/lumi-skill ~/.gemini/skills/lumi
  ```

### ۳. شروع مطالعه

پس از بارگذاری لومی در دستیار هوشمند خود، هر یک از دستورهای `/lumi-*` را امتحان کنید:

```text
/lumi-help
/lumi-analyze ./notes/lecture-01.pdf
/lumi-learn "Eigenvalues and Eigenvectors"
/lumi-cards ./chapters/chapter-03.md
```

### ۴. بررسی صحت نصب

اعتبارسنجی مهارت و مجموعهٔ آزمون‌های خودکار را اجرا کنید:

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

---

<a id="scripts-capabilities"></a>
## اسکریپت‌ها و قابلیت‌ها

لومی ابزارهای قطعی پایتون را در پوشهٔ `scripts/` قرار داده تا استخراج متن، خروجی گرفتن، مرور با فاصله و ممیزی پوشش بر پایهٔ کد دقیق انجام شوند نه حدس:

| اسکریپت | کاربرد | نمونهٔ اجرا |
|---|---|---|
| `scripts/validate_skill.py` | اعتبارسنجی `SKILL.md` و ساختار ریشهٔ Agent Skills | `python3 scripts/validate_skill.py` |
| `scripts/extract_source.py` | استخراج `.md`، `.txt`، `.html`، `.pdf`، `.docx` یا `.pptx` با وضعیت صفحه‌به‌صفحه | `python3 scripts/extract_source.py --check-capabilities` |
| `scripts/export_document.py` | خروجی جزوه‌ها در قالب `.md`، HTML راست‌به‌چین/چپ‌به‌چین، `.pdf` یا `.docx` | `python3 scripts/export_document.py --check-capabilities` |
| `scripts/generate_anki.py` | خروجی فلش‌کارت در قالب `.tsv`، `.csv`، `.txt`، `.json` یا `.apkg` | `python3 scripts/generate_anki.py --check-capabilities` |
| `scripts/validate_svg.py` | بررسی صحت XML و ابعاد نمودارهای مفهومی SVG | `python3 scripts/validate_svg.py diagram.svg` |
| `scripts/learning_state.py` | مدیریت `.lumi-state.json` (تسلط، بدفهمی‌ها و زمان‌بندی SM-2) | `python3 scripts/learning_state.py --help` |
| `scripts/audit_coverage.py` | اجرای ممیزی قطعی پوشش منبع در سطح بخش‌ها | `python3 scripts/audit_coverage.py --help` |
| `scripts/generate_report.py` | ساخت خلاصهٔ ساختاریافتهٔ `generation-report.md` | `python3 scripts/generate_report.py --help` |

<details>
<summary>ماتریس قابلیت‌ها و بسته‌های اختیاری (بررسی خودکار در زمان اجرا)</summary>

لومی به‌صورت پیش‌فرض تنها با کتابخانهٔ استاندارد پایتون کار می‌کند و در صورت نصب بودن بسته‌های اختیاری، آن‌ها را به‌طور خودکار به کار می‌گیرد:

| قابلیت | پیش‌فرض (Stdlib) | بسته‌های اختیاری (تشخیص خودکار در اجرا) |
|---|---|---|
| استخراج ورودی | `.md`، `.txt`، `.html` | `.pdf` (`pymupdf` / `pdfplumber` / `pypdf`)، `.docx` (`python-docx`)، `.pptx` (`python-pptx`) |
| خروجی سند | `.md`، `.html` (RTL/LTR) | `.pdf` (`weasyprint`)، `.docx` (`python-docx`) |
| خروجی فلش‌کارت / Anki | `.tsv`، `.csv`، `.txt`، `.json` | `.apkg` (`genanki`) |
| نمودار و اعتبارسنجی | بررسی XML و ابعاد SVG | — |
| وضعیت یادگیری | ذخیره‌سازی JSON (`.lumi-state.json`) و الگوریتم SM-2 | — |

برای بررسی قابلیت‌های فعال در محیط خود:

```bash
python3 scripts/extract_source.py --check-capabilities
python3 scripts/export_document.py --check-capabilities
python3 scripts/generate_anki.py --check-capabilities
```

</details>

---

<a id="project-structure"></a>
## ساختار پروژه

```text
lumi-skill/
├── SKILL.md                  # نقطهٔ ورود Agent Skills و مسیریاب دستورهای /lumi-*
├── README.md                 # معرفی پروژه، راهنمای شروع سریع و مرجع (انگلیسی)
├── README.fa.md              # معرفی پروژه، راهنمای شروع سریع و مرجع (فارسی)
├── README.ar.md              # معرفی پروژه، راهنمای شروع سریع و مرجع (عربی)
├── CHANGELOG.md              # تاریخچهٔ نسخه‌ها (Keep a Changelog)
├── CONTRIBUTING.md           # قوانین مشارکت و قالب کامیت‌ها
├── LICENSE                   # مجوز MIT
├── assets/                   # دارایی‌های بصری (banner.png)
├── commands/                 # راهنمای تمام ۱۸ دستور /lumi-*
├── workflows/                # گردش‌کارهای ماژولار (آموزش، تحلیل، ممیزی، خروجی و...)
├── references/               # قواعد استناد، روش‌های آموزشی، مشخصات RTL، Anki و SVG
├── scripts/                  # ابزارها و اعتبارسنج‌های پایتون (مبتنی بر stdlib)
├── tests/                    # آزمون‌های خودکار واحد و سرتاسری (v0.1.0–v1.1.0)
├── .github/workflows/        # خودکارسازی انتشار (ساخت بستهٔ lumi-skill.skill)
└── .agents/skills/lumi       # پیوند نمادین به ریشهٔ مخزن برای شناسایی در Antigravity
```

---

<a id="contributing"></a>
## مشارکت

از مشارکت شما استقبال می‌کنیم! پیش از ثبت Pull Request، حتماً [CONTRIBUTING.md](./CONTRIBUTING.md) را بخوانید:

- **قانون معماری**: فایل `SKILL.md` را فقط در ریشهٔ مخزن نگه دارید—هرگز آن را داخل `.agents/skills/lumi/` تکرار نکنید.
- **اعتبارسنجی پیش از ادغام**:
  ```bash
  python3 scripts/validate_skill.py
  python3 -m unittest discover -s tests -v
  ```

---

<a id="license"></a>
## مجوز

این پروژه تحت **مجوز MIT** منتشر شده است — برای جزئیات بیشتر [LICENSE](./LICENSE) را ببینید.
