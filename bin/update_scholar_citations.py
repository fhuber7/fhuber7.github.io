"""Refresh the Google Scholar citation counts shown next to the Bib button on /publications/, plus the profile
totals (citations, h-index, i10-index, citations per year) behind the overview line on /publications/ and the
Scholar tiles on /cv/.

Usage (from the repository root):
    python3 bin/update_scholar_citations.py            # refresh _data/citations.yml
    python3 bin/update_scholar_citations.py --add-ids  # also add google_scholar_id to new bib entries

The counts come from the public Scholar profile in _data/socials.yml (scholar_userid). Each entry of
_bibliography/papers.bib carries google_scholar_id = {<paper id>}; _layouts/bib.liquid looks the count up in
_data/citations.yml under "<user id>:<paper id>". New bib entries without an id are matched to the profile by
title (exact, then close matches); entries that match nothing are listed and simply show no count. If Scholar
answers with a CAPTCHA page, stop and try again later; do not work around it.
"""
import datetime, difflib, html, re, subprocess, sys, time, unicodedata
from collections import defaultdict

BIB, OUT, SOCIALS = "_bibliography/papers.bib", "_data/citations.yml", "_data/socials.yml"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = re.sub(r"\\[a-zA-Z]+|[{}]", "", s)
    return re.sub(r"[^a-z0-9]", "", s.lower())


def parse_totals(page):
    """Citation table (all / recent) and the citations-per-year histogram of the profile's first page."""
    out = {}
    since = re.findall(r'<th class="gsc_rsb_sth">Since (\d{4})</th>', page)
    for key, label in (("citations", "Citations"), ("h_index", "h-index"), ("i10_index", "i10-index")):
        m = re.search(r'>' + label + r'</a></td><td class="gsc_rsb_std">(\d+)</td><td class="gsc_rsb_std">(\d+)</td>', page)
        if m:
            out[key], out[key + "_recent"] = int(m.group(1)), int(m.group(2))
    if since:
        out["recent_since"] = int(since[0])
    years = {r: y for r, y in re.findall(r'<span class="gsc_g_t"[^>]*style="right:(\d+)px[^"]*">(\d{4})</span>', page)}
    bars = {str(int(r) - 5): int(c) for r, c in
            re.findall(r'class="gsc_g_a"[^>]*style="right:(\d+)px[^"]*"[^>]*><span class="gsc_g_al">(\d+)</span>', page)}
    out["by_year"] = sorted(((int(y), bars.get(r, 0)) for r, y in years.items()))
    return out


def fetch_profile(user):
    rows, totals = [], {}
    for start in range(0, 1000, 100):
        url = f"https://scholar.google.com/citations?user={user}&hl=en&cstart={start}&pagesize=100"
        page = subprocess.run(["curl", "-s", "-A", UA, url], capture_output=True, text=True).stdout
        if re.search(r"captcha|unusual traffic", page, re.I):
            sys.exit("Google Scholar returned a CAPTCHA page; nothing changed. Try again later.")
        if start == 0:
            totals = parse_totals(page)
        found = 0
        for tr in re.findall(r'<tr class="gsc_a_tr">(.*?)</tr>', page, re.S):
            m = re.search(r'citation_for_view=([^"&]+)"[^>]*class="gsc_a_at">(.*?)</a>', tr)
            if not m:
                continue
            c = re.search(r'class="gsc_a_ac gs_ibl">(\d*)<', tr)
            y = re.search(r'class="gsc_a_h gsc_a_hc gs_ibl">(\d*)<', tr)
            gray = re.findall(r'<div class="gs_gray">(.*?)</div>', tr)
            rows.append(dict(id=m.group(1), title=html.unescape(re.sub("<[^>]+>", "", m.group(2))),
                             cites=int(c.group(1)) if c and c.group(1) else 0, year=y.group(1) if y else "",
                             venue=html.unescape(re.sub("<[^>]+>", "", gray[1])) if len(gray) > 1 else ""))
            found += 1
        if found < 100:
            break
        time.sleep(4)
    return rows, totals


def yq(s):
    return "'" + str(s).replace("'", "''") + "'"


def main():
    user = re.search(r"^scholar_userid:\s*(\S+)", open(SOCIALS, encoding="utf-8").read(), re.M).group(1)
    rows, totals = fetch_profile(user)
    if not rows or "citations" not in totals:
        sys.exit("No publications or citation totals parsed from the Scholar profile; nothing changed.")
    today = datetime.date.today().isoformat()
    lines = ["# Google Scholar citation counts, written by bin/update_scholar_citations.py.",
             "# metadata.profile feeds the overview line on /publications/ and the Scholar tiles on /cv/.",
             "metadata:", f"  last_updated: {yq(today)}", "  profile:"]
    for key in ("citations", "citations_recent", "h_index", "h_index_recent", "i10_index", "i10_index_recent", "recent_since"):
        if key in totals:
            lines.append(f"    {key}: {totals[key]}")
    lines.append(f"    citations_display: {yq(format(totals['citations'], ','))}")
    if "citations_recent" in totals:
        lines.append(f"    citations_recent_display: {yq(format(totals['citations_recent'], ','))}")
    lines.append("    by_year:")
    lines += [f"      - {{ year: {y}, citations: {c} }}" for y, c in totals["by_year"]]
    lines.append("papers:")
    for r in sorted(rows, key=lambda r: r["id"]):
        lines += [f"  {yq(r['id'])}:", f"    title: {yq(r['title'])}", f"    year: {yq(r['year'])}", f"    citations: {r['cites']}"]
    open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{OUT}: {len(rows)} papers, {sum(r['cites'] for r in rows)} citations, as of {today}")

    bib = open(BIB, encoding="utf-8").read()
    chunks = re.split(r"\n(?=@)", bib)
    by_title = defaultdict(list)
    for r in rows:
        by_title[norm(r["title"])].append(r)
    missing, changed = [], False
    for i, chunk in enumerate(chunks):
        head = re.match(r"\s*@\w+\{([^,]+),", chunk)
        if not head or "google_scholar_id" in chunk:
            continue
        t = re.search(r"\btitle\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", chunk)
        y = re.search(r"\byear\s*=\s*\{(\d+)\}", chunk)
        n = norm(t.group(1)) if t else ""
        cands = by_title.get(n, [])
        if not cands and n:
            score = {k: difflib.SequenceMatcher(None, n, k).ratio() for k in by_title}
            best = max(score, key=score.get)
            if score[best] > 0.85:
                cands = by_title[best]
        if not cands:
            missing.append(head.group(1))
            continue
        r = sorted(cands, key=lambda r: (y is not None and r["year"] == y.group(1), r["cites"]), reverse=True)[0]
        print(f"  {head.group(1)} -> {r['id']} ({r['cites']} citations): {r['title'][:70]}")
        if "--add-ids" in sys.argv:
            first, rest = chunk.split("\n", 1)
            chunks[i] = f"{first}\n  google_scholar_id = {{{r['id'].split(':', 1)[1]}}},\n{rest}"
            changed = True
    if changed:
        open(BIB, "w", encoding="utf-8").write("\n".join(chunks))
        print(f"{BIB}: google_scholar_id added to the entries listed above")
    if missing:
        print("No Scholar match (no count shown):", ", ".join(missing))


if __name__ == "__main__":
    main()
