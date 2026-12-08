#!/usr/bin/env python3
"""Translation tracking + validation tool for the Arabic Odin Project curriculum.

Commands:
  list [--pending] [--limit N]
  flag PATH REASON               mark for human review with a reason
  review PATH --by NAME          record that a human reviewed the file
  coverage                       compare seed paths with curriculum files   ordered list of eligible files (lesson order from upstream fixtures)
  finalize PATH [PATH...]        inject English-derived heading ids, validate, update state
  validate PATH [PATH...]        validate only (no writes)
  status                         print counts and regenerate TRANSLATION_PROGRESS.md
  sync                           mark files whose English source hash changed as 'outdated'

PATH is relative to curriculum/en (e.g. foundations/introduction/asking_for_help.md).
Never modifies curriculum/en. Writes only curriculum/ar/** and i18n-pipeline/state.json.
"""
import hashlib, json, os, re, sys, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EN = os.path.join(ROOT, "curriculum", "en")
AR = os.path.join(ROOT, "curriculum", "ar")
STATE = os.path.join(ROOT, "i18n-pipeline", "state.json")
ORDER = os.path.join(ROOT, "i18n-pipeline", "lesson_order.txt")  # one github_path per line, upstream fixture order
PROGRESS = os.path.join(ROOT, "TRANSLATION_PROGRESS.md")

COURSE_DIRS = ["foundations", "intermediate_html_css", "advanced_html_css", "javascript", "nodeJS",
               "react", "databases", "ruby", "ruby_on_rails", "git", "getting_hired", "shared"]
# Legal documents are intentionally NOT eligible (owner decision: no authoritative machine translation).
EXCLUDED_NAMES = {"legal_terms_of_use.md", "license.md"}


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()


def eligible_files():
    out = []
    for d in COURSE_DIRS:
        base = os.path.join(EN, d)
        for dp, _, fns in os.walk(base):
            for fn in fns:
                if fn.endswith(".md") and fn not in EXCLUDED_NAMES:
                    out.append(os.path.relpath(os.path.join(dp, fn), EN))
    out = sorted(set(out))
    ordered = []
    if os.path.exists(ORDER):
        with open(ORDER) as f:
            for line in f:
                p = line.strip().lstrip("/")
                if p in out and p not in ordered:
                    ordered.append(p)
    rest = [p for p in out if p not in ordered]
    return ordered + rest


def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return json.load(f)
    return {"upstream_commit": open(os.path.join(EN, ".upstream-commit")).read().strip(), "files": {}}


def save_state(st):
    with open(STATE, "w") as f:
        json.dump(st, f, ensure_ascii=False, indent=1, sort_keys=True)


# ---------- markdown helpers ----------
FENCE = re.compile(r"^(\s*)(```+|~~~+)(.*)$")


def split_code(text):
    """Return (prose_lines, fenced_blocks). Fenced blocks are exact text incl. fence lines."""
    lines = text.split("\n")
    prose, blocks, i = [], [], 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if m:
            fence_char = m.group(2)[0]
            fence_len = len(m.group(2))
            j = i + 1
            while j < len(lines):
                m2 = FENCE.match(lines[j])
                if m2 and m2.group(2)[0] == fence_char and len(m2.group(2)) >= fence_len and m2.group(3).strip() == "":
                    break
                j += 1
            blocks.append("\n".join(lines[i:j + 1]))
            prose.append("")  # keep a placeholder line
            i = j + 1
        else:
            prose.append(lines[i])
            i += 1
    return prose, blocks


# Indented headings and headings that start a list item ("1. #### Title", "- ### Title") are real headings for kramdown.
HEADING = re.compile(r"^([ \t]*(?:(?:[-*+]|\d+\.)[ \t]+)?)(#{1,6})\s+(.*?)\s*$")
IAL_ID = re.compile(r"\s*\{#[A-Za-z0-9_-]+\}\s*$")


def strip_ial(s):
    return IAL_ID.sub("", s)


def kramdown_ids(heading_texts):
    """Approximate Kramdown basic_generate_id + dedupe, then ActiveSupport parameterize."""
    used, ids = {}, []
    for t in heading_texts:
        # Kramdown parses entities (e.g. &#178;) into entity elements that add no text to the id
        t = re.sub(r"&(#\d+|#x[0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);", "", t)
        g = re.sub(r"^[^a-zA-Z]+", "", t)
        g = re.sub(r"[^a-zA-Z0-9 -]", "", g).replace(" ", "-").lower()
        if not g:
            g = "section"
        if g in used:
            used[g] += 1
            g = f"{g}-{used[g]}"
        else:
            used[g] = 0
        # ActiveSupport parameterize: non-alnum runs -> "-", collapse repeated separators, trim
        pid = re.sub(r"[^a-z0-9\-_]+", "-", g)
        pid = re.sub(r"-{2,}", "-", pid).strip("-")
        ids.append(pid or "section")
    return ids


def headings_of(prose):
    return [(len(m.group(2)), m.group(3)) for l in prose if (m := HEADING.match(l))]


def inject_ids(en_text, ar_text):
    en_prose, _ = split_code(en_text)
    en_heads = headings_of(en_prose)
    ids = kramdown_ids([strip_ial(t) for _, t in en_heads])
    id_by_index = {i: ids[i] for i, (lvl, _) in enumerate(en_heads) if lvl in (3, 4)}
    lines = ar_text.split("\n")
    out, in_code, fence, idx = [], False, None, 0
    for l in lines:
        m = FENCE.match(l)
        if m:
            if not in_code:
                in_code, fence = True, (m.group(2)[0], len(m.group(2)))
            elif m.group(2)[0] == fence[0] and len(m.group(2)) >= fence[1] and m.group(3).strip() == "":
                in_code = False
            out.append(l)
            continue
        if not in_code:
            h = HEADING.match(l)
            if h:
                lvl = len(h.group(2))
                if idx in id_by_index and lvl in (3, 4):
                    l = f"{h.group(1)}{h.group(2)} {strip_ial(h.group(3))} {{#{id_by_index[idx]}}}"
                idx += 1
        out.append(l)
    return "\n".join(out)


INLINE_CODE = re.compile(r"(`+)(.+?)\1")
LINK_TARGETS = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)|^\s*\[[^\]]+\]:\s*(\S+)|(?:href|src)=\"([^\"]*)\"|<(https?://[^>]+)>", re.M)
TAG = re.compile(r"</?[a-zA-Z][^>]*>")
LISTITEM = re.compile(r"^\s*([-*+]|\d+\.)\s")
ARABIC = re.compile(r"[؀-ۿ]")
LATIN = re.compile(r"[A-Za-z]")


def norm_tag(t):
    return re.sub(r"\s(alt|title|aria-label)=\"[^\"]*\"", "", t)


def validate(rel):
    errs = []
    en_p, ar_p = os.path.join(EN, rel), os.path.join(AR, rel)
    if not os.path.exists(ar_p):
        return ["missing translation file"]
    en = open(en_p, encoding="utf-8").read().replace("\r\n", "\n")
    ar = open(ar_p, encoding="utf-8").read().replace("\r\n", "\n")
    if not ar.strip():
        return ["empty translation"]
    if "⟦" in ar or ar.count("TODO") > en.count("TODO"):
        errs.append("placeholder/TODO leak")
    ep, eb = split_code(en)
    ap, ab = split_code(ar)
    if eb != ab:
        errs.append(f"code blocks differ (en={len(eb)} ar={len(ab)})" if len(eb) != len(ab) else "code block content differs")
    # strip fenced regions for the other checks (placeholders are empty lines)
    et, at = "\n".join(ep), "\n".join(ap)
    ec = [m.group(2) for m in INLINE_CODE.finditer(et)]
    ac = [m.group(2) for m in INLINE_CODE.finditer(at)]
    if ec != ac:
        missing = [c for c in ec if c not in ac][:3]
        extra = [c for c in ac if c not in ec][:3]
        errs.append(f"inline code differs (en={len(ec)} ar={len(ac)}) missing={missing} extra={extra}")
    el = [next(g for g in m.groups() if g) for m in LINK_TARGETS.finditer(et)]
    al = [next(g for g in m.groups() if g) for m in LINK_TARGETS.finditer(at)]
    if el != al:
        errs.append(f"link/src targets differ (en={len(el)} ar={len(al)}) first-diff={next(((a, b) for a, b in zip(el, al) if a != b), None)}")
    etg = [norm_tag(t) for t in TAG.findall(et)]
    atg = [norm_tag(t) for t in TAG.findall(at)]
    if etg != atg:
        errs.append(f"html tags differ (en={len(etg)} ar={len(atg)})")
    eh = [l for l, _ in headings_of(ep)]
    ah = [l for l, _ in headings_of(ap)]
    if eh != ah:
        errs.append(f"heading levels differ (en={len(eh)} ar={len(ah)})")
    else:
        want = kramdown_ids([strip_ial(t) for _, t in headings_of(ep)])
        got = [re.search(r"\{#([A-Za-z0-9_-]+)\}\s*$", t) for _, t in headings_of(ap)]
        for i, (lvl, _) in enumerate(headings_of(ap)):
            if lvl in (3, 4) and (got[i] is None or got[i].group(1) != want[i]):
                errs.append(f"heading #{i} id mismatch (run finalize)")
                break
    for name, rx in (("list items", LISTITEM), ("blockquote lines", re.compile(r"^\s*>")), ("table rows", re.compile(r"^\s*\|"))):
        a = sum(1 for l in ep if rx.match(l))
        b = sum(1 for l in ap if rx.match(l))
        if a != b:
            errs.append(f"{name} count differs (en={a} ar={b})")
    ar_letters = len(ARABIC.findall(at))
    lat_letters = len(LATIN.findall(INLINE_CODE.sub("", re.sub(r"\]\([^)]*\)", "]", re.sub(TAG, "", at)))))
    if ar_letters + lat_letters > 200 and ar_letters / (ar_letters + lat_letters) < 0.5:
        errs.append(f"low Arabic ratio {ar_letters/(ar_letters+lat_letters):.2f} (possible untranslated prose)")
    ew = len(re.findall(r"\w+", INLINE_CODE.sub("", et)))
    aw = len(re.findall(r"\w+", INLINE_CODE.sub("", at)))
    if ew > 80 and not (0.55 <= aw / ew <= 1.6):
        errs.append(f"length ratio suspicious ar/en={aw/ew:.2f} (truncation or additions?)")
    if not ar.endswith("\n"):
        errs.append("missing trailing newline")
    return errs


STAGES = ["pending", "translated", "auto_validated", "needs_human_review", "reviewed", "error", "outdated"]
STAGE_AR = {"pending": "لم تُترجم بعد", "translated": "مترجمة (لم تُفحص)", "auto_validated": "اجتازت الفحص الآلي",
            "needs_human_review": "تحتاج مراجعة بشرية (موسومة)", "reviewed": "تمت مراجعتها بشريًا",
            "error": "فاشلة (لم تُعتمد)", "outdated": "قديمة (تغيّر المصدر)"}
LATIN_RUN = re.compile(r"(?:[A-Za-z][A-Za-z'’-]*\s+){7,}[A-Za-z][A-Za-z'’-]*")
SENT_OK_BRANDS = ()


def stage_of(rec):
    s = rec.get("stage") or rec.get("status") or "pending"
    return {"validated": "auto_validated"}.get(s, s)


def warnings_of(rel):
    """Non-blocking heuristics; shown in the report so a human can look at them."""
    ar = open(os.path.join(AR, rel), encoding="utf-8").read()
    prose, _ = split_code(ar)
    text = "\n".join(prose)
    text = INLINE_CODE.sub(" ", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = TAG.sub(" ", text)
    text = re.sub(r"https?://\S+", " ", text)
    w = []
    for m in LATIN_RUN.finditer(text):
        w.append("long Latin run (untranslated sentence?): " + m.group(0)[:70])
    if re.search(r"[ \t]{2,}\S", re.sub(r"^\s+", "", text, flags=re.M)):
        pass
    return w[:5]


def cmd_finalize(paths, write=True, flags=None):
    st = load_state()
    failed = 0
    for rel in paths:
        rel = rel.lstrip("/")
        rec = st["files"].setdefault(rel, {})
        rec["source_hash"] = sha(os.path.join(EN, rel))
        ar_p = os.path.join(AR, rel)
        if not os.path.exists(ar_p):
            rec.update(stage="error", status="error", errors=["missing translation file"])
            print(f"FAIL {rel}: missing translation file")
            failed += 1
            continue
        if write:
            en = open(os.path.join(EN, rel), encoding="utf-8").read().replace("\r\n", "\n")
            ar = open(ar_p, encoding="utf-8").read().replace("\r\n", "\n")
            if not ar.endswith("\n"):
                ar += "\n"
            fixed = inject_ids(en, ar)
            if fixed != ar or not open(ar_p, encoding="utf-8").read().endswith("\n"):
                open(ar_p, "w", encoding="utf-8").write(fixed)
        errs = validate(rel)
        new_hash = sha(ar_p)
        prev_hash = rec.get("translation_hash")
        rec["translated_at"] = rec.get("translated_at") or now()
        rec["translation_hash"] = new_hash
        if errs:
            rec.update(stage="error", status="error", errors=errs)
            failed += 1
            print(f"FAIL {rel}")
            for e in errs:
                print("   -", e)
            continue
        warns = warnings_of(rel)
        rec["warnings"] = warns
        old = stage_of(rec)
        if flags:
            rec["flags"] = sorted(set(rec.get("flags", []) + flags))
        if old == "reviewed" and prev_hash == new_hash:
            stage = "reviewed"
        elif rec.get("flags"):
            stage = "needs_human_review"
        else:
            stage = "auto_validated"
        rec.update(stage=stage, status=stage, errors=[], validated_at=now())
        rec.pop("review_status", None)
        print(f"OK   {rel}  [{stage}]" + ("".join(f"\n   ! {w}" for w in warns)))
    save_state(st)
    return failed


def cmd_flag(rel, reason):
    st = load_state()
    rec = st["files"][rel.lstrip("/")]
    rec["flags"] = sorted(set(rec.get("flags", []) + [reason]))
    if stage_of(rec) in ("auto_validated", "reviewed"):
        rec["stage"] = rec["status"] = "needs_human_review"
    save_state(st)


def cmd_review(rel, by):
    st = load_state()
    rec = st["files"][rel.lstrip("/")]
    if stage_of(rec) not in ("auto_validated", "needs_human_review", "reviewed"):
        print("cannot review a file that has not passed validation")
        return
    rec.update(stage="reviewed", status="reviewed", reviewer=by, reviewed_at=now(), reviewed_hash=rec.get("translation_hash"))
    save_state(st)


def cmd_sync():
    st = load_state()
    n = 0
    for rel, rec in st["files"].items():
        p = os.path.join(EN, rel)
        if os.path.exists(p) and rec.get("source_hash") != sha(p) and stage_of(rec) not in ("pending", "outdated"):
            rec["stage"] = rec["status"] = "outdated"
            n += 1
    save_state(st)
    print(f"outdated: {n}")


def coverage():
    """Compare seed github_paths with files in the snapshot (both directions)."""
    seeds = [l.strip().lstrip("/") for l in open(ORDER) if l.strip()] if os.path.exists(ORDER) else []
    elig = eligible_files()
    all_md = {}
    for rel in elig:
        all_md[rel] = open(os.path.join(EN, rel), encoding="utf-8").read()
    missing = [s for s in seeds if not os.path.exists(os.path.join(EN, s))]
    unseeded = [e for e in elig if e not in set(seeds)]
    linked, orphan = {}, []
    for u in unseeded:
        refs = [o for o, t in all_md.items() if o != u and u in t]
        (linked.__setitem__(u, refs[:2]) if refs else orphan.append(u))
    return seeds, missing, unseeded, linked, orphan


def cmd_status():
    st = load_state()
    files = eligible_files()
    counts = {s: 0 for s in STAGES}
    by_dir = {}
    for rel in files:
        s = stage_of(st["files"].get(rel, {}))
        counts[s] = counts.get(s, 0) + 1
        d = by_dir.setdefault(rel.split("/")[0], {x: 0 for x in STAGES})
        d[s] = d.get(s, 0) + 1
    total = len(files)
    done_stages = ("auto_validated", "needs_human_review", "reviewed")
    wc = lambda r: len(re.findall(r"\w+", open(os.path.join(EN, r), encoding="utf-8").read()))
    words_done = sum(wc(r) for r in files if stage_of(st["files"].get(r, {})) in done_stages)
    words_all = sum(wc(r) for r in files)
    lines = ["# تقدّم الترجمة (TRANSLATION_PROGRESS)", "",
             f"> يُولَّد آليًا بواسطة `i18n-pipeline/odin_i18n.py status` — آخر تحديث: {now()}",
             f"> نسخة المنهج الإنجليزي المثبّتة: `{st['upstream_commit']}`", "",
             "> **تنبيه:** اجتياز الفحص الآلي لا يعني أن الترجمة صحيحة لغويًا أو تقنيًا؛ هو يتحقق فقط من سلامة البنية (الشيفرة، الروابط، العناوين...). المراجعة اللغوية والتقنية البشرية منفصلة.", "",
             "## الملخص", "", f"- إجمالي الملفات المؤهلة: **{total}**"]
    for s in STAGES:
        lines.append(f"- {STAGE_AR[s]}: **{counts[s]}**")
    lines += [f"- الكلمات المترجمة (اجتازت الفحص) تقريبًا: {words_done:,} من {words_all:,} (العدّ يشمل الشيفرة)", "",
              "## حسب المقرر", "", "| المقرر | لم تُترجم | اجتازت الفحص | موسومة للمراجعة | روجعت | فاشلة | قديمة |", "|---|---|---|---|---|---|---|"]
    for k in COURSE_DIRS:
        if k in by_dir:
            d = by_dir[k]
            lines.append(f"| `{k}` | {d['pending'] + d['translated']} | {d['auto_validated']} | {d['needs_human_review']} | {d['reviewed']} | {d['error']} | {d['outdated']} |")
    errs = [(r, st['files'][r].get('errors')) for r in files if stage_of(st['files'].get(r, {})) == 'error']
    if errs:
        lines += ["", "## الملفات الفاشلة", ""]
        lines += [f"- `{r}`: {'; '.join(e)}" for r, e in errs]
    flagged = [(r, st['files'][r].get('flags')) for r in files if st['files'].get(r, {}).get('flags')]
    if flagged:
        lines += ["", "## ملفات موسومة للمراجعة البشرية وأسبابها", ""]
        lines += [f"- `{r}`: {'؛ '.join(f)}" for r, f in flagged]
    warned = [(r, st['files'][r].get('warnings')) for r in files if st['files'].get(r, {}).get('warnings')]
    if warned:
        lines += ["", "## تحذيرات آلية غير حاجبة (تحتاج نظرة بشرية)", ""]
        lines += [f"- `{r}`: {' | '.join(w)}" for r, w in warned]
    lines += ["", "## ملاحظات", "",
              "- الوثائق القانونية (`legal_terms_of_use.md`, `license.md`) مستبعدة عمدًا من الترجمة الآلية.",
              "- ملفات الدليل الأصلي في `curriculum/en` لا تُعدَّل أبدًا.",
              "- تفاصيل مقارنة المنهج بملفات البذور في `i18n-pipeline/COVERAGE.md`."]
    open(PROGRESS, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(json.dumps({"total": total, **counts, "words_done": words_done, "words_all": words_all}, ensure_ascii=False))


def cmd_list(pending_only, limit):
    st = load_state()
    n = 0
    for rel in eligible_files():
        s = stage_of(st["files"].get(rel, {}))
        if pending_only and s not in ("pending", "translated", "error", "outdated"):
            continue
        w = len(re.findall(r"\w+", open(os.path.join(EN, rel), encoding="utf-8").read()))
        print(f"{s:9} {w:5} {rel}")
        n += 1
        if limit and n >= limit:
            break


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        sys.exit(1)
    c = a[0]
    if c == "list":
        cmd_list("--pending" in a, int(a[a.index("--limit") + 1]) if "--limit" in a else 0)
    elif c == "finalize":
        fl, ps, i = [], [], 1
        while i < len(a):
            if a[i] == "--flag":
                fl.append(a[i + 1]); i += 2
            else:
                ps.append(a[i]); i += 1
        sys.exit(1 if cmd_finalize(ps, flags=fl) else 0)
    elif c == "flag":
        cmd_flag(a[1], a[2])
    elif c == "review":
        cmd_review(a[1], a[a.index("--by") + 1] if "--by" in a else "unknown")
    elif c == "coverage":
        seeds, missing, unseeded, linked, orphan = coverage()
        print(json.dumps({"seeds": len(seeds), "missing": missing, "unseeded": len(unseeded), "github_linked": len(linked), "orphan": orphan}, ensure_ascii=False, indent=1))
    elif c == "validate":
        bad = 0
        for p in a[1:]:
            e = validate(p.lstrip("/"))
            print(("OK   " if not e else "FAIL ") + p)
            for x in e:
                print("   -", x)
            bad += bool(e)
        sys.exit(1 if bad else 0)
    elif c == "status":
        cmd_status()
    elif c == "sync":
        cmd_sync()
    else:
        print(__doc__)
