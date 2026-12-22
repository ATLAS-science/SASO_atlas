"""Write the data of the workshops held together with SASO, one small atlas per workshop.

A workshop with its own organizers and its own programme committee is a meeting of its own, so it gets a
galaxy of its own in the joint atlas (and a page of its own here). A workshop that was held only together
with this conference has no repository of its own: it lives in a folder of this repository, for example
ahans/ for AHANS, with its data in ahans/data/ and its page in docs/ahans/ (build: ATLAS_SUB=ahans). Its
editions say `host: saso`, so in the joint atlas its galaxy lies inside the SASO galaxy.

Not made here: workshops that also met with other conferences (SCW, FoCAS, PerAda, DSPL, DDDAS, SISSY, eCAS,
AMGCC, DSS, SOCO), and the workshops of 2018 and 2019, when SASO met together with ICAC. They have
repositories of their own or are folders of the ACSOS (ICAC) atlas.

Where the papers come from:
- dblp (the same file as for tools/import_dblp.py): the workshop books conf/saso/<year>w and
  conf/saso/<year>fasw. One book holds all workshops of a year; it is split by its pages (BOOKS below), read in
  the tables of contents of the books and on the workshop pages (2026-12-22);
- data/sources/workshop-papers.tsv: sessions, keynotes and talks from the programmes of the workshops. Its
  column "pages" says where in the book the line belongs (a session stands before its first paper); a line
  of the kind "place" moves a paper to its place in the programme.

Run:  python3 tools/import_workshops.py --dblp dblp-saso-all.tsv
(TAB-separated: year, key, type, title, "Name#pid;...", pages, doi, book key; not kept in this repository).
It writes, for every workshop, <id>/data/atlas.yaml, workshops.yaml, programs/<id><year>.txt and the dblp
ids of its people at the end of <id>/data/people.yaml.
"""
import argparse
import collections
import html
import pathlib
import re

import yaml

from import_dblp import FRONT, SUFFIX, clean_title, code, pages_of, read_tsv

REPO = pathlib.Path(__file__).resolve().parent.parent
MARK = "# dblp ids, written by tools/import_workshops.py (do not edit by hand below this line)"
CONTACT = "ZGFuaWxhLmdvcm9kZWNreUBnbWFpbC5jb20="

# (book, first page, last page) -> (workshop id, year)
BOOKS = {
    ("conf/saso/2008w", 1, 48): ("ecosoa", 2008),
    ("conf/saso/2008w", 168, 197): ("sarc", 2008),
    ("conf/saso/2008w", 198, 283): ("dsm", 2008),
    ("conf/saso/2010w", 1, 49): ("san", 2010),
    ("conf/saso/2010w", 50, 79): ("seismyc", 2010),
    ("conf/saso/2010w", 116, 135): ("qteso", 2010),
    ("conf/saso/2010w", 159, 195): ("tsos", 2010),
    ("conf/saso/2010w", 224, 260): ("dsm", 2009),              # printed in the book of 2010
    ("conf/saso/2010w", 261, 322): ("metareasoning", 2009),    # printed in the book of 2010
    ("conf/saso/2011w", 3, 14): ("sasost", 2011),
    ("conf/saso/2011w", 17, 46): ("tsos", 2011),
    ("conf/saso/2011w", 99, 140): ("aware", 2011),
    ("conf/saso/2012w", 1, 60): ("ahans", 2012),
    ("conf/saso/2012w", 61, 88): ("toast", 2012),
    ("conf/saso/2012w", 89, 126): ("eval4saso", 2012),
    ("conf/saso/2012w", 127, 174): ("aware", 2012),
    ("conf/saso/2012w", 175, 240): ("asensis", 2012),
    ("conf/saso/2013w", 1, 6): ("sasost", 2013),
    ("conf/saso/2013w", 29, 58): ("ahans", 2013),
    ("conf/saso/2013w", 59, 112): ("aware", 2013),
    ("conf/saso/2014w", 74, 107): ("sasost", 2014),
    ("conf/saso/2014w", 108, 121): ("qa4saso", 2014),
    ("conf/saso/2015w", 1, 36): ("sasost", 2015),
    ("conf/saso/2015w", 68, 91): ("scopes", 2015),
    ("conf/saso/2015w", 92, 119): ("ahans", 2015),
    ("conf/saso/2015w", 120, 139): ("qa4saso", 2015),
    ("conf/saso/2016fasw", 18, 41): ("sasost", 2016),
    ("conf/saso/2016fasw", 96, 125): ("qa4saso", 2016),
    ("conf/saso/2016fasw", 216, 262): ("fmeciscw", 2016),
    ("conf/saso/2017fasw", 79, 108): ("sasost", 2017),
    ("conf/saso/2017fasw", 149, 190): ("acco", 2017),
    ("conf/saso/2017fasw", 191, 226): ("amlcs", 2017),
    ("conf/saso/2017fasw", 227, 250): ("asbda", 2017),
    ("conf/saso/2017fasw", 301, 347): ("acs", 2017),
}
# texts of the organizers that are printed like papers: start of the title
PREFACES = ("workshop message", "workshop preface", "second international workshop on self-adaptive",
            "quality assurance for self-adaptive, self-organising systems (message")
# start of a title -> kind
TALKS = {"on trust in the foreground: keynote": "@keynote ", "robustness of trust and reputation systems": "@invited "}
# Editions whose papers are not found yet
LISTED = {}

S = {}


def series(wid, short, name, intro, first=None, days=None, note=None):
    """first = the number of the edition by year (None: numbers not printed); days = the workshop's own day."""
    S[wid] = {"short": short, "name": name, "intro": intro, "first": first or {}, "days": days or {}, "note": note}


series("ecosoa", "ECOSOA",
       "International Workshop on Environment-Mediated Coordination in Self-Organizing and Self-Adaptive Systems",
       "a one-time workshop on programs that work together by leaving marks in their surroundings, as ants do")
series("sarc", "SARC", "Workshop on Self-Adaptation for Robustness and Cooperation in Holonic Multi-Agent Systems",
       "a one-time workshop on groups of programs built like a tree of teams, which keep working when something fails",
       {2008: 1}, None, "A second workshop was planned with SASO 2009 and cancelled.")
series("dsm", "SELFMAN",
       "Workshop on Decentralized Self Management for Grids, P2P, and User Communities (2009: Workshop on "
       "Architectures and Languages for Self-Managing Distributed Systems)",
       "a workshop on large distributed computer systems that manage themselves without a central computer",
       None, {2009: "September 15, 2009"},
       "It is not the workshop SelfMan on self-managed networks, systems and services of 2005 and 2006.")
series("san", "SAN", "Workshop on Self-Adaptive Networking", "a one-time workshop on networks that adapt themselves")
series("seismyc", "SEISMYC", "Workshop on Socio-Economics Inspiring Self-Managed Systems and Concepts",
       "a one-time workshop on using ideas about people and markets in systems that manage themselves",
       None, {2010: "September 27, 2010"})
series("qteso", "QTESO", "International Workshop on Quality in Techno-Social Systems",
       "a workshop on finding out what is good in things that many people make together, such as Wikipedia or photo sites",
       {2010: 2}, {2010: "September 28, 2010"},
       "Its call for papers counts the meeting of 2010 as the second; where the first one met is not known here.")
series("tsos", "TSOS", "Workshop on Trustworthy Self-Organizing Systems",
       "a workshop on self-organizing systems that people can trust", {2010: 1, 2011: 2}, {2011: "October 3, 2011"},
       "In 2013 it became a part of the workshop SASO^ST.")
series("metareasoning", "Metareasoning", "Workshop on Metareasoning in Self-Adaptive Systems",
       "a one-time workshop on programs that think about their own thinking: they check how well they reason and "
       "change it", None, {2009: "September 15, 2009"})
series("sasost", "SASO^ST (SocioAware)",
       "International Workshop on Self-Adaptive and Self-Organising Socio-Technical Systems",
       "a workshop on systems made of people and computers together, such as online communities and smart power grids",
       {2013: 1, 2014: 2, 2015: 3, 2016: 4, 2017: 5},
       {2011: "October 3, 2011", 2013: "September 9, 2013", 2014: "September 12, 2014", 2015: "September 25, 2015",
        2016: "September 16, 2016"},
       "In 2011 it was called SocioAware, Workshop on Socio-Aware Networked Computing Systems (the edition of 2012 "
       "was cancelled). In 2013 SocioAware was joined with two other workshops, on trust (TSOS) and on rules in "
       "self-organising systems (CA*OS), into SASO^ST, which counts its editions from 2013.")
series("aware", "AWARE (AWARENESS)", "Workshop on Challenges for Achieving Self-Awareness in Autonomic Systems",
       "a workshop on computer systems that know their own state and their surroundings",
       {2011: 1, 2012: 2, 2013: 3}, {2012: "September 10, 2012", 2013: "September 13, 2013"})
series("ahans", "AHANS", "Workshop on Adaptive Host and Network Security (2015: Diagnosing, Reacting, Evading and "
       "Maneuvering, DREAM)", "a workshop on computers and networks that defend themselves against attacks",
       {2012: 1, 2013: 2}, {2012: "September 14, 2012", 2013: "September 9, 2013", 2015: "September 25, 2015"})
series("toast", "TOAST",
       "Workshop on Technologies for the Organisation, Adaptation and Simulation of Transportation Systems",
       "a one-time workshop on traffic, buses and deliveries that organize themselves",
       None, {2012: "September 14, 2012"})
series("eval4saso", "Eval4SASO",
       "Workshop on Evaluation of Self-Adaptive and Self-Organizing Systems: Tools, Techniques and Case Studies",
       "a one-time workshop on measuring how well self-adaptive systems work", None, {2012: "September 10, 2012"})
series("asensis", "ASENSIS",
       "International Workshop on Adaptive Service Ecosystems: Nature and Socially Inspired Solutions",
       "a one-time workshop on computer services that live together like plants and animals in nature",
       {2012: 1}, {2012: "September 10, 2012"})
series("qa4saso", "QA4SASO", "Workshop on Quality Assurance for Self-Adaptive, Self-Organising Systems",
       "a workshop on testing systems that change themselves while they run", {2014: 1, 2015: 2, 2016: 3},
       {2014: "September 12, 2014", 2015: "September 21, 2015", 2016: "September 12, 2016"},
       "A fourth workshop was announced with SASO 2017; no papers of it are in the book of the workshops.")
series("scopes", "SCOPES", "Spatial and Collective Pervasive Computing Systems Workshop",
       "a one-time workshop on programming many devices spread over a place (a street, a city) as one whole",
       {2015: 1}, {2015: "September 21, 2015"})
series("fmeciscw", "FMEC/ISCW",
       "International Joint Workshops on Fog and Mobile Edge Computing, and on Information Security and Privacy for "
       "Mobile Cloud Computing, Web and Internet of Things",
       "a workshop on small computers near the user that help the big far-away cloud, and on their security",
       {2016: 1}, {2016: "September 16, 2016"})
series("acco", "ACCO", "IEEE Workshop on Automation of Cloud Configuration and Operations",
       "a workshop on clouds that set themselves up and run without people")
series("amlcs", "AMLCS", "Workshop on Autonomic Management of Large Scale Container-based Systems",
       "a workshop on running very many containers (small boxes with a program and all it needs)",
       {2017: 1}, {2017: "September 18, 2017"})
series("asbda", "ASBDA", "International Workshop on Autonomic Systems for Big Data Analytics",
       "a workshop on systems that tune themselves while they work through very large data")
series("acs", "ACS", "International Workshop on Autonomics and Cloud Security",
       "a workshop on protecting clouds with systems that react to attacks by themselves", {2017: 1})
for _w in ("acco", "amlcs", "asbda", "acs"):
    S[_w]["note"] = ("Its call for papers came from ICCAC, the International Conference on Cloud and Autonomic Computing, "
                     "which met together with SASO in 2017.")


def editions():
    """year -> (dates, place, web, name of the conference that year)"""
    ws = yaml.safe_load((REPO / "data" / "workshops.yaml").read_text(encoding="utf-8"))
    out = {}
    for w in ws:
        out[w["year"]] = (w["dates"], w["place"], w["web"], f"SASO {w['year']}")
    return out


def which(book, first, title):
    for (b, lo, hi), target in BOOKS.items():
        if b == book and lo <= first <= hi:
            return target
    return None


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", action="append", required=True)
    args = ap.parse_args()
    recs = collections.defaultdict(list)       # (workshop, year) -> [(page, kind, title, people, source)]
    seen_keys = set()
    for path in args.dblp:
        for f in read_tsv(path):
            f = f + [""] * (8 - len(f))
            if f[1] in seen_keys or f[2] == "Editorship":
                continue
            seen_keys.add(f[1])
            first = pages_of(f[5])[0]
            w = which(f[7], first, f[3])
            if w:
                t = clean_title(f[3])
                if t.count('"') == 1:           # a stray quotation mark in dblp
                    t = t.replace('"', "")
                kind = next((k for s, k in TALKS.items() if t.lower().startswith(s)), "")
                recs[w].append((first, kind, t, html.unescape(f[4]).split(";"), f[7]))
    for line in (REPO / "data" / "sources" / "workshop-papers.tsv").read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#") and not line.startswith("workshop\t"):
            wid, year, kind, title, people, pages, source = line.split("\t")
            first = float(pages) if pages else 0
            recs[wid, int(year)].append((first, "" if kind == "paper" else f"@{kind} ", title, people.split(";"),
                                         source))
    place = {}                                 # (workshop, year, start of the title) -> place in the programme
    for w in list(recs):
        for r in [r for r in recs[w] if r[1] == "@place "]:
            place[w + (r[2].lower(),)] = r[0]
            recs[w].remove(r)
        recs[w] = [(next((v for (a, b, s), v in place.items() if (a, b) == w and r[2].lower().startswith(s)), r[0]),)
                   + r[1:] for r in recs[w]]
    eds_of = editions()
    total = 0
    for wid, s in S.items():
        sub = REPO / wid / "data"
        (sub / "programs").mkdir(parents=True, exist_ok=True)
        for old in (sub / "programs").glob("*.txt"):
            old.unlink()
        spellings = collections.defaultdict(collections.Counter)
        for (w, y), rows in recs.items():
            if w == wid:
                for r in rows:
                    for a in r[3]:
                        name, _, pid = a.rpartition("#")
                        if pid:
                            spellings[pid][SUFFIX.sub("", name).strip()] += 1
        main_name = {p: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for p, c in spellings.items()}
        pid_of = {}

        def person(a):
            name, _, pid = a.rpartition("#")
            shown = SUFFIX.sub("", name).strip()
            if not pid:
                return shown
            full = f"{main_name[pid]} {code(pid)}"
            pid_of[full] = pid
            return f"{shown} {{{full}}}"

        eds = []
        for k, year in enumerate(sorted({y for (w, y) in recs if w == wid} | LISTED.get(wid, set())), start=1):
            rows = recs.get((wid, year), [])
            dates, place, web, conf = eds_of[year]
            dates = s["days"].get(year, dates)
            num = s["first"].get(year)
            left, body = [], []
            for first, kind, t, people, _ in sorted(rows, key=lambda r: (r[0], not r[1].startswith("@session"), r[2])):
                people = [person(a) for a in people if a]
                if FRONT.search(t) or t.lower().startswith(PREFACES) or (not people and not kind.startswith("@session")):
                    left.append(f"# front matter or no authors, left out: {t}")
                else:
                    body.append(f"{kind}{t} | {'; '.join(people)}")
            prog = ""
            if body:
                prog = f"{wid}{year}.txt"
                books = sorted({r[4] for r in rows if r[4].startswith("conf/")})
                other = any(not r[4].startswith("conf/") for r in rows)
                head = [f"# {s['short'].split(' (')[0]} {year}" + (f" (workshop no. {num})" if num else "")
                        + f", held with {conf}"]
                if books:
                    head.append(f"# source: https://dblp.org/ ({', '.join(books)}; dblp XML dump https://dblp.org/xml/ of"
                                " 2026-12-03, read 2026-12-21)")
                if other:
                    head.append("# source: data/sources/workshop-papers.tsv (programme pages and tables of contents, read"
                                " 2026-12-22)")
                (sub / "programs" / prog).write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
                total += len(body)
            eds.append({"n": k, "year": year, "num": num, "dates": dates, "place": place, "web": web,
                        "program": prog, "conf": conf,
                        "listed": any(not r[4].startswith("conf/") for r in rows)})
        write_meta(wid, s, eds, sub)
        write_people(sub, pid_of)
        print(f"{wid}: {sum(1 for e in eds if e['program'])} of {len(eds)} editions with papers")
    print(f"{len(S)} workshops, {total} papers and talks")


def write_meta(wid, s, eds, sub):
    short = s["short"]
    one = short.split(" (")[0]
    years = [e["year"] for e in eds]
    span = str(years[0]) if len(years) == 1 else f"{years[0]}-{years[-1]}"
    empty = [str(e["year"]) for e in eds if not e["program"]]
    bare = [str(e["year"]) for e in eds if e["program"] and not e["listed"]]
    gaps = ("the programme (sessions, session chairs, keynotes)" + (f" of {', '.join(bare)}." if len(years) > 1 else ".")
            if bare else "the names of the session chairs.")
    if empty:
        gaps = f"the papers of {', '.join(empty)}; {gaps}"
    note = f"  {s['note']}\n" if s["note"] else ""
    atlas = (
        f"# Settings of the {short} atlas. The workshop was held only together with SASO, so it has no\n"
        f"# repository of its own: it lives in the folder {wid}/ of the SASO atlas, and its page is docs/{wid}/\n"
        f"# (build: ATLAS_SUB={wid}). Made by tools/import_workshops.py.\n"
        f"id: {wid}\n"
        f"short: {yaml.safe_dump(short, default_style='\"').strip()}\n"
        f"name: {yaml.safe_dump(s['name'], default_style='\"', width=1000).strip()}\n"
        "edition_word: workshop\n"
        "repo: https://github.com/ATLAS-science/SASO_atlas\n"
        f"site: https://atlas-science.github.io/SASO_atlas/{wid}/\n"
        "intro: >-\n"
        f"  Every circle is a person who gave a paper or a talk at {one}, the {s['name']}:\n"
        f"  {s['intro']}.\n"
        + note +
        "  It was held together with SASO, the International Conference on Self-Adaptive and Self-Organizing\n"
        f"  Systems, in {span}, and had its own organizers and programme committee.\n"
        "  A line joins two people who wrote a paper together; a thicker line means more joint papers.\n"
        "  The authors have the ids of dblp, the computer science bibliography, where dblp knows them.\n"
        "# e-mail for suggestions and corrections, coded (base64) so that robots do not collect it;\n"
        "# the page shows it only when the button \"Suggestions & corrections\" is pressed\n"
        f"contact_code: {CONTACT}\n"
        "gaps: >-\n"
        f"  Not complete yet: {gaps}\n"
        "talks_note: >-\n"
        "  Keynotes and invited talks are shown with a label and counted apart from the papers; turn them off\n"
        "  with the box “talks, panels and session chairs”.\n")
    (sub / "atlas.yaml").write_text(atlas, encoding="utf-8")
    lines = [f"# All {short} workshops, held together with SASO, at the same place, in the same week.",
             "#",
             "# n        entry number here (1, 2, 3...); the workshop's own number, where known, is in the comment",
             "# year     year it took place",
             "# dates    the workshop's own day where known, else the days of the conference",
             "# place    city and country: the place of the conference that year",
             "# web      the page of the conference or of the proceedings",
             "# program  the file in data/programs/ with its papers (\"\" = not in yet)",
             "# checked  true when dates and papers were read in the proceedings or the programme",
             "# host     the conference it was held together with: always SASO (saso), so in the joint atlas",
             "#          its galaxy lies inside the SASO galaxy",
             ""]
    for e in eds:
        lines.append("- {n: %d, year: %d, dates: \"%s\", place: \"%s\", web: \"%s\", program: \"%s\", checked: %s, host: saso}"
                     % (e["n"], e["year"], e["dates"], e["place"], e["web"], e["program"],
                        str(bool(e["program"])).lower())
                     + f"   # {ordinal(e['num']) + ' ' + one + ', ' if e['num'] else ''}with {e['conf']}")
    (sub / "workshops.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_people(sub, pid_of):
    from atlas_lib import name_key
    path = sub / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else (
        "# Our own checked decisions about people. Read by tools/build_atlas.py.\n"
        "# Almost every person here is a dblp person (tools/import_workshops.py writes the dblp id of every\n"
        "# author), so write here only what dblp gets wrong.\n#\n"
        "# same:      these ids are ONE person\n# different: these ids are DIFFERENT people\n"
        "# info:      extra facts for one person\n\nsame: []\ndifferent: []\ninfo:\n")
    head = text.split(MARK)[0].rstrip() + "\n"
    used = set()
    for p in (sub / "programs").glob("*.txt"):
        for m in re.finditer(r"\{([^}]+)\}", p.read_text(encoding="utf-8")):
            used.add(m.group(1))
    body = [f"  - {{id: {name_key(full)}, dblp: \"{pid}\"}}"
            for full, pid in sorted(pid_of.items(), key=lambda x: name_key(x[0])) if full in used]
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
