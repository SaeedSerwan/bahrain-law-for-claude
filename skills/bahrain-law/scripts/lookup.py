#!/usr/bin/env python3
"""Look up Bahraini legislation in the local corpus. Never guess: if it isn't here, it isn't cited.

Usage (run from anywhere; paths are relative to this script):
  python lookup.py find   <words...>            search law titles (Arabic or English)
  python lookup.py law    <number> <year>       find a law/decree-law by number and year
  python lookup.py article <CODE> <n>           print the exact text of article n of law CODE
  python lookup.py text   <CODE> [--head N]     print a law's full text (or first N lines)
  python lookup.py grep   <phrase> [--code CODE] [--max 30]   find a phrase inside law texts
  python lookup.py amendments <CODE>            list later laws whose titles amend CODE
CODE looks like K3612 (law 36/2012) or L1901 (decree-law 19/2001), as listed by find/law.
"""
import sys, os, re, json, glob

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
INDEX = json.load(open(os.path.join(DATA, "index.json"), encoding="utf-8"))
BY_CODE = {r["code"]: r for r in INDEX}

AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def norm(s):
    s = s.translate(AR_DIGITS)
    s = re.sub(r"[ً-ْـ‎‏‌]", "", s)  # harakat, tatweel, bidi marks
    s = re.sub(r"[إأآ]", "ا", s).replace("ة", "ه").replace("ى", "ي")
    return re.sub(r"\s+", " ", s).strip().lower()


def text_of(code):
    r = BY_CODE.get(code)
    if not r or not r.get("text"):
        return None
    return open(os.path.join(DATA, r["text"]), encoding="utf-8").read()


def show(r):
    src = r.get("source", "")
    print(f"{r['code']} | {r['ar']}\n       {r.get('en','')}\n       gazette {r.get('og','')} | {r.get('date','')} | text: {'yes' if r.get('text') else 'NO (scan only)'} | {src}")


# article headings: "مادة (12)", "المادة (12)", "مادة - 23 -", "مـــادة ( 644 )", "مادة 5", "(12)" alone after مادة line
ART = re.compile(r"^\s*(?:ال)?ماده\s*(?:رقم)?\s*[-–(\[]?\s*(\d+)\s*(?:مكررا?\s*(?:\(?\s*\w+\s*\)?)?)?\s*[-–)\]]?", re.M)


UNITS = {"الاولي": 1, "الحاديه": 1, "الثانيه": 2, "الثالثه": 3, "الرابعه": 4, "الخامسه": 5, "السادسه": 6,
         "السابعه": 7, "الثامنه": 8, "التاسعه": 9, "العاشره": 10}
TENS = {"العشرون": 20, "الثلاثون": 30, "الاربعون": 40, "الخمسون": 50, "الستون": 60, "السبعون": 70, "الثمانون": 80, "التسعون": 90}


def ordinal(s):
    """'الاولي' -> 1, 'الحاديه عشره' -> 11, 'الثالثه والعشرون' -> 23, '(12)' / '12' / '- 12 -' -> 12."""
    s = s.strip()
    m = re.match(r"^[-–(\[]?\s*(\d+)\s*(?:مكرر\w*\s*(?:\(?\s*\w+\s*\)?)?)?\s*[-–)\]]?\s*$", s)
    if m:
        return int(m.group(1))
    w = [x[1:] if x.startswith("وال") else x for x in s.split()]  # 'والعشرون' -> 'العشرون'
    if not w:
        return None
    if len(w) == 1 and w[0] in UNITS and w[0] != "الحاديه":
        return UNITS[w[0]]
    if len(w) == 1 and w[0] in TENS:
        return TENS[w[0]]
    if len(w) == 2 and w[0] in UNITS and w[1] == "عشره":
        return 10 + UNITS[w[0]]
    if len(w) == 2 and w[0] in UNITS and w[1] in TENS:
        return TENS[w[1]] + UNITS[w[0]]
    return None


def articles(text):
    """Return (lines, heads) where heads = [(line_index, article_number, heading)].
    Handles 'مادة (5)', 'المادة 5', 'مادة - 5 -', 'المادة الأولى', 'المادة الحادية عشرة',
    and headings split across lines ('المادة' then 'الأولى' / '(5)' on the next non-empty line)."""
    lines = text.split("\n")
    nl = [norm(l) for l in lines]
    nonempty = [i for i, l in enumerate(nl) if l]
    heads = []
    for k, i in enumerate(nonempty):
        l = nl[i]
        if len(l) > 45:
            continue
        m = re.match(r"^(?:ال)?ماده\s*(?:رقم)?\s*(.*)$", l)
        if not m:
            continue
        rest = m.group(1).strip(" :.")
        n = ordinal(rest) if rest else None
        if n is None and not rest and k + 1 < len(nonempty):
            nxt = nl[nonempty[k + 1]].strip(" :.")
            n = ordinal(nxt) if len(nxt) < 30 else None
        if n is not None:
            heads.append((i, n, l))
    return lines, heads


def cmd_find(words):
    q = [norm(w) for w in words]
    hits = [r for r in INDEX if all(w in norm(r["ar"] + " " + r.get("en", "")) for w in q)]
    for r in hits[:60]:
        show(r)
    print(f"-- {len(hits)} match(es)" + (" (first 60 shown)" if len(hits) > 60 else ""))


def cmd_law(num, year):
    hits = [r for r in INDEX if r.get("number") == int(num) and r.get("year") == int(year)]
    for r in hits:
        show(r)
    if not hits:
        print(f"NOT FOUND: no law or decree-law No. {num} of {year} in the corpus. Do not cite it.")


def cmd_article(code, n):
    t = text_of(code)
    if t is None:
        print(f"NO TEXT for {code}. " + (f"Only a scan exists: {BY_CODE[code].get('source')}" if code in BY_CODE else "Unknown code."))
        return
    lines, heads = articles(t)
    n = int(n)
    found = False
    for k, (i, num, _) in enumerate(heads):
        if num == n:
            end = heads[k + 1][0] if k + 1 < len(heads) else min(len(lines), i + 60)
            print(f"[{code}] {BY_CODE[code]['ar']}\n")
            print("\n".join(lines[i:end]).strip())
            print("\n" + "-" * 40)
            found = True
    if not found:
        nums = sorted({h[1] for h in heads})
        print(f"Article {n} not found in {code}. Articles detected: {nums[:5]}...{nums[-5:] if nums else ''} ({len(nums)} total). "
              "Use `grep` or `text` to check manually; do not invent the text.")


def cmd_text(code, head=None):
    t = text_of(code)
    if t is None:
        print(f"NO TEXT for {code}.")
        return
    lines = t.split("\n")
    print("\n".join(lines[: int(head)] if head else lines))


def cmd_grep(phrase, code=None, mx=30):
    q = norm(phrase)
    n = 0
    for r in INDEX:
        if code and r["code"] != code:
            continue
        t = text_of(r["code"])
        if not t:
            continue
        lines, heads = articles(t)
        for i, l in enumerate(lines):
            if q in norm(l):
                art = max((h for h in heads if h[0] <= i), default=None, key=lambda h: h[0])
                print(f"{r['code']} art.{art[1] if art else '?'} | {r['ar'][:70]}\n    {l.strip()[:300]}")
                n += 1
                if n >= mx:
                    print(f"-- stopped at {mx}; narrow with --code")
                    return
    print(f"-- {n} line(s)")


def cmd_amendments(code):
    r = BY_CODE.get(code)
    if not r:
        print("Unknown code.")
        return
    pat = re.compile(rf"رقم\s*\(?\s*{r['number']}\s*\)?\s*لسنه\s*{r['year']}")
    hits = [x for x in INDEX if x["code"] != code and x.get("year", 0) >= r["year"]
            and pat.search(norm(x["ar"])) and "تعديل" in norm(x["ar"])]
    show(r)
    print("\nAmended by (title search; also check the Official Gazette):")
    for x in sorted(hits, key=lambda x: (x["year"], x["number"])):
        show(x)
    if not hits:
        print("  none found in titles")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(0)
    opt = lambda name, default=None: a[a.index(name) + 1] if name in a else default
    c = a[0]
    if c == "find":
        cmd_find([w for w in a[1:]])
    elif c == "law":
        cmd_law(a[1], a[2])
    elif c == "article":
        cmd_article(a[1].upper(), a[2])
    elif c == "text":
        cmd_text(a[1].upper(), opt("--head"))
    elif c == "grep":
        cmd_grep(a[1], opt("--code"), int(opt("--max", 30)))
    elif c == "amendments":
        cmd_amendments(a[1].upper())
    else:
        print(__doc__)
