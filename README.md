<div dir="rtl">

# القانون البحريني لـ Claude · Bahrain Law for Claude

مكتبة مفتوحة تضم **نصوص التشريعات البحرينية باللغة العربية** (القوانين والمراسيم بقوانين، والدستور، والمذكرة التفسيرية، وميثاق العمل الوطني)، والاستمارات الرسمية، ونماذج أوراق قانونية، ومهارة (Skill) تجعل Claude يجيب من القانون البحريني فقط ويقتبس نص المادة حرفياً بدلاً من التخمين.

**صفحة التحميل:** https://saeedserwan.github.io/bahrain-law-for-claude/

</div>

---

An open library of **Bahraini legislation in Arabic**, official forms, Arabic legal templates, and a Claude **skill** that makes Claude answer from Bahraini law only, quoting the exact article text it looks up instead of recalling it from memory.

## What's inside

| Folder | Contents |
|---|---|
| `skills/bahrain-law/` | The skill: `SKILL.md`, the `scripts/lookup.py` search tool, Markdown templates, and `data/`: every law and decree-law published by the Legislation and Legal Opinion Commission, plus the Constitution, its explanatory memorandum and the National Action Charter |
| `templates/` | Arabic Word templates: statement of claim, legal notice, lease, employment contract, special power of attorney. Each quotes the articles it is built on |
| `forms/moj/` | Ministry of Justice forms and guides |
| `forms/sio/` | Social Insurance Organisation application forms |
| `forms/lmra/` | Labour Market Regulatory Authority: the official tripartite recruitment contract for domestic workers (Arabic and English) |
| `forms/nihr/` | National Institution for Human Rights: complaint form with fillable fields |
| `decisions/` | Ministry of Labour decisions as published in the Official Gazette: 22/2013 (mandatory employment-contract data), 12/2013 (reporting work injuries, with forms), 4/2014 (construction-site safety) |
| `forms/tenderboard/` | Tender Board guide for suppliers and contractors (Arabic) |
| `contracts/` | Real Bahrain employment-agreement specimens issued by the Embassy of India in Bahrain |
| `docs/` | The download page (GitHub Pages) |

## What's included, and why it matters

| Part | What | Why |
|---|---|---|
| **Laws and decree-laws** | 1,801 laws and decree-laws listed by the Legislation and Legal Opinion Commission, with Arabic and English titles, Official Gazette number, date and source link. 1,639 have searchable Arabic text; the rest exist only as scans and are linked. | This is what stops invented citations: the skill must find a law and article here before quoting it. |
| **Lookup tool** (`lookup.py`) | Find a law by number and year, print the exact text of an article (numbered or written-out headings such as «المادة الأولى»), search a phrase across all laws, list laws that amend a given law. | Models misremember article numbers and wording. Looking up the exact text is the default, not an option. |
| **Constitution, memorandum, Charter** | Searchable text plus the official PDF editions. | The Constitution sits above every law; it matters for rights, the courts and constitutional challenges. |
| **Skill rules** (`SKILL.md`) | Bahrain only; the Arabic text is authoritative; cite type, number, year and article; check amendments; say so when no text is found; brackets instead of invented facts; confidentiality reminder. | Having the laws is not enough: the rules make Claude use them the way a careful Bahraini lawyer would. |
| **Templates** | Statement of claim, notice to pay, lease, employment contract, power of attorney, in Arabic, each quoting the articles it follows. | Lawyers need ready papers that meet the law's mandatory contents (e.g. art. 23 Procedure Law; arts. 19–20 Labour Law; art. 3 Leasing Law). |
| **Official forms** | 21 Ministry of Justice forms and guides (including step-by-step e-filing guides for 8 types of claim); 28 Social Insurance Organisation forms; the LMRA domestic-worker contract; the NIHR complaint form (fillable); the Tender Board suppliers' guide. 52 in all. |
| **Ministerial decisions** | 3 Ministry of Labour decisions from the Official Gazette; Decision 22/2013 is also transcribed as searchable text. | Mandatory contract contents are not all in the law itself. | Where the government already provides a form, Claude fills that form instead of inventing one. |
| **Real contracts** | 2 employment-agreement specimens published by the Embassy of India in Bahrain, plus the LMRA tripartite contract. | Contracts start from documents actually used in Bahrain. |
| **Court awards** | 7 Bahraini labour rulings as reported in the press, 2021–2026: court, salary, service, amounts awarded, link (`skills/bahrain-law/data/precedents/`). | Lets Claude tell a client what courts have actually awarded, clearly labelled as press reports. |

**Not yet included:** most ministerial decisions and executive regulations, royal orders, the full text of Court of Cassation and Constitutional Court judgments (only press reports of labour rulings are included). Contributions welcome.

## Use it

**Claude Code:** copy `skills/bahrain-law` into `~/.claude/skills/` (or your project's `.claude/skills/`).

**Claude.ai / Claude Desktop:** download `bahrain-law-skill.zip` from the download page and upload it under *Settings → Capabilities → Skills*.

**Try the lookup tool yourself:**
```
python skills/bahrain-law/scripts/lookup.py law 36 2012
python skills/bahrain-law/scripts/lookup.py article K3612 99
python skills/bahrain-law/scripts/lookup.py grep "مهلة الإخطار" --code K3612
```

## Important

- **The Arabic text published in the Official Gazette is the only authoritative text.** These files were downloaded from lloc.gov.bh on the date in each file's header; check the Gazette for later amendments before relying on an article.
- **Not legal advice.** Every output must be reviewed by a lawyer licensed in Bahrain.
- **Coverage:** laws and decree-laws, the Constitution and the Charter. Ministerial decisions, royal orders and court judgments are not included yet. Some older laws exist only as scans; `index.json` marks them and links to the scan.
- **Copyright:** article 4 of Bahrain's Copyright Law (Law 22 of 2006, file `K2206`) excludes legislation, judicial decisions and official documents from copyright protection. The Commission's English translations are described by the Commission as unofficial, so they are **not** redistributed here; `index.json` links to them.
- **Sources:** Legislation and Legal Opinion Commission (lloc.gov.bh), Ministry of Justice, Islamic Affairs and Waqf (moj.gov.bh), Social Insurance Organisation (sio.gov.bh), Labour Market Regulatory Authority (lmra.gov.bh), National Institution for Human Rights (nihr.org.bh), Embassy of India in Bahrain (eoibahrain.gov.in); press reports from News of Bahrain and Gulf News. This project is independent and not affiliated with any of them.

Created by Eng. Saeed Serwan Abdulsattar for Bahraini lawyers using AI.
