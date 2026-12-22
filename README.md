# SASO Authors Atlas

**Open the atlas: https://atlas-science.github.io/SASO_atlas/**

A map of the people of **SASO, the IEEE International Conference on Self-Adaptive and Self-Organizing Systems**: the
meeting on systems that change themselves when the world around them changes (self-adaptive) and in which order
grows from many simple parts without a chief (self-organizing), like an ant hill or a flock of birds.

- Every circle is a person who wrote a paper at the conference.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's papers and co-authors.
Type a name or a word of a title in the search box.

## From SASO to ACSOS

SASO met 13 times, from 2007 (Cambridge, Massachusetts) to 2019 (Umeå). In 2020 it was joined with ICAC, the International
Conference on Autonomic Computing, into **ACSOS**. ICAC and ACSOS have an atlas of their own:
[ACSOS (ICAC)](https://atlas-science.github.io/ICAC_atlas/).

## What is inside

The atlas has the papers of every meeting from 2007 to 2019.
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

- **Papers**: the papers of the proceedings, also the short papers, the work-in-progress papers of 2007 and the
  papers of the doctoral symposium (printed in the books of the workshops).
- **Posters and demonstrations**: the short texts of the poster and demo sessions are counted apart from the papers;
  where one session held both, they are counted as posters.
- **Talks**: keynotes, invited talks, tutorials and panels are shown with a label and counted apart from the papers.
  In 2018 and 2019 the keynotes were shared with ICAC.
- **Workshops**: they had their own organizers and programme committees, so they are not counted here; see below.

## Where the data come from

- **Papers and authors**: from **dblp**, the computer science bibliography: https://dblp.org/db/conf/saso/, read from
  the dblp XML dump (https://dblp.org/xml/). `tools/import_dblp.py` turns this into one text file per year in
  [`data/programs/`](data/programs/).
- **Completeness check**: every year was compared once with Crossref (https://www.crossref.org/, the IEEE records of the
  proceedings). dblp lists every paper.
- **Programmes**: sessions, session chairs, keynotes, tutorials and panels from the programme pages of each year or from
  the tables of contents of the proceedings, one file per year in [`data/programme/`](data/programme/), added to the
  year files by `tools/add_programme.py`.
- **Dates and places**: the web sites of the conferences and the calls for papers. They are in
  [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

dblp gives every author an id of their own and keeps people with the same name apart
("Gang Li 0001", "Gang Li 0015"). The atlas follows dblp exactly: one dblp person is one circle,
and the circle links to the person's dblp page. If dblp is wrong (one person split in two, or two
people joined), the fix is a line in [`data/people.yaml`](data/people.yaml). Even better, tell dblp,
so that every user of dblp gets the fix.

## Workshops held together with the conference

Every workshop with its own organizers and programme committee that was held only together with SASO
has a small atlas of its own, in a folder of this repository (data in `<folder>/data/`, page in
`docs/<folder>/`, built with `ATLAS_SUB=<folder> python3 tools/build_atlas.py`). The data are written by
`tools/import_workshops.py` from dblp (one book holds all workshops of a year; it is split by its pages) and from
`data/sources/workshop-papers.tsv` (sessions and talks from the programmes of the workshops). In the joint atlas of all
conferences each workshop is a galaxy of its own inside the SASO galaxy.
Workshops that also met with other conferences (Spatial Computing, FoCAS, PerAda, DSPL, DDDAS, SISSY, eCAS, AMGCC, DSS,
SOCO) have atlases of their own in other repositories. The workshops of 2018 and 2019, when SASO met together with
ICAC, are in the ACSOS (ICAC) atlas.

| Workshop | Full name | Years | Folder |
|---|---|---|---|
| [SELFMAN](https://atlas-science.github.io/SASO_atlas/dsm/) | Workshop on Decentralized Self Management for Grids, P2P, and User Communities (2009: Workshop on Architectures and Languages for Self-Managing Distributed Systems) | 2008, 2009 | [`dsm/`](dsm/) |
| [ECOSOA](https://atlas-science.github.io/SASO_atlas/ecosoa/) | International Workshop on Environment-Mediated Coordination in Self-Organizing and Self-Adaptive Systems | 2008 | [`ecosoa/`](ecosoa/) |
| [SARC](https://atlas-science.github.io/SASO_atlas/sarc/) | Workshop on Self-Adaptation for Robustness and Cooperation in Holonic Multi-Agent Systems | 2008 | [`sarc/`](sarc/) |
| [Metareasoning](https://atlas-science.github.io/SASO_atlas/metareasoning/) | Workshop on Metareasoning in Self-Adaptive Systems | 2009 | [`metareasoning/`](metareasoning/) |
| [QTESO](https://atlas-science.github.io/SASO_atlas/qteso/) | International Workshop on Quality in Techno-Social Systems | 2010 | [`qteso/`](qteso/) |
| [SAN](https://atlas-science.github.io/SASO_atlas/san/) | Workshop on Self-Adaptive Networking | 2010 | [`san/`](san/) |
| [SEISMYC](https://atlas-science.github.io/SASO_atlas/seismyc/) | Workshop on Socio-Economics Inspiring Self-Managed Systems and Concepts | 2010 | [`seismyc/`](seismyc/) |
| [TSOS](https://atlas-science.github.io/SASO_atlas/tsos/) | Workshop on Trustworthy Self-Organizing Systems | 2010, 2011 | [`tsos/`](tsos/) |
| [AWARE (AWARENESS)](https://atlas-science.github.io/SASO_atlas/aware/) | Workshop on Challenges for Achieving Self-Awareness in Autonomic Systems | 2011, 2012, 2013 | [`aware/`](aware/) |
| [SASO^ST (SocioAware)](https://atlas-science.github.io/SASO_atlas/sasost/) | International Workshop on Self-Adaptive and Self-Organising Socio-Technical Systems | 2011, 2013, 2014, 2015, 2016, 2017 | [`sasost/`](sasost/) |
| [AHANS](https://atlas-science.github.io/SASO_atlas/ahans/) | Workshop on Adaptive Host and Network Security (2015: Diagnosing, Reacting, Evading and Maneuvering, DREAM) | 2012, 2013, 2015 | [`ahans/`](ahans/) |
| [ASENSIS](https://atlas-science.github.io/SASO_atlas/asensis/) | International Workshop on Adaptive Service Ecosystems: Nature and Socially Inspired Solutions | 2012 | [`asensis/`](asensis/) |
| [Eval4SASO](https://atlas-science.github.io/SASO_atlas/eval4saso/) | Workshop on Evaluation of Self-Adaptive and Self-Organizing Systems: Tools, Techniques and Case Studies | 2012 | [`eval4saso/`](eval4saso/) |
| [TOAST](https://atlas-science.github.io/SASO_atlas/toast/) | Workshop on Technologies for the Organisation, Adaptation and Simulation of Transportation Systems | 2012 | [`toast/`](toast/) |
| [QA4SASO](https://atlas-science.github.io/SASO_atlas/qa4saso/) | Workshop on Quality Assurance for Self-Adaptive, Self-Organising Systems | 2014, 2015, 2016 | [`qa4saso/`](qa4saso/) |
| [SCOPES](https://atlas-science.github.io/SASO_atlas/scopes/) | Spatial and Collective Pervasive Computing Systems Workshop | 2015 | [`scopes/`](scopes/) |
| [FMEC/ISCW](https://atlas-science.github.io/SASO_atlas/fmeciscw/) | International Joint Workshops on Fog and Mobile Edge Computing, and on Information Security and Privacy for Mobile Cloud Computing, Web and Internet of Things | 2016 | [`fmeciscw/`](fmeciscw/) |
| [ACCO](https://atlas-science.github.io/SASO_atlas/acco/) | IEEE Workshop on Automation of Cloud Configuration and Operations | 2017 | [`acco/`](acco/) |
| [ACS](https://atlas-science.github.io/SASO_atlas/acs/) | International Workshop on Autonomics and Cloud Security | 2017 | [`acs/`](acs/) |
| [AMLCS](https://atlas-science.github.io/SASO_atlas/amlcs/) | Workshop on Autonomic Management of Large Scale Container-based Systems | 2017 | [`amlcs/`](amlcs/) |
| [ASBDA](https://atlas-science.github.io/SASO_atlas/asbda/) | International Workshop on Autonomic Systems for Big Data Analytics | 2017 | [`asbda/`](asbda/) |

## Not in yet

- The programme of 2011, the keynotes of 2014, the titles of the keynotes of 2015.
- The session chairs of 2007-2009, 2012, 2014, 2015 and 2018.
- The programmes of most workshops.
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ATLAS-science/IWLS_ATLAS)). Every build also writes
[`docs/exchange.json`](docs/exchange.json) in the shared format described in
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md), so that a combined atlas can follow one person
across conferences.

## Files

| File | What it is |
|---|---|
| `data/atlas.yaml` | settings of this atlas: name, links, texts of the page |
| `data/programs/saso<year>.txt` | the papers of one conference ([format](data/programs/README.md)) |
| `data/programme/saso<year>.json` | sessions, chairs, keynotes, tutorials and panels read from the programme of one conference |
| `data/workshops.yaml` | number, year, dates and place of every meeting |
| `data/people.yaml` | fixes to dblp, and the dblp id of every person |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_dblp.py --dblp dblp-saso-all.tsv
                                       # the papers (see the top of the script for the input file)
python3 tools/add_programme.py         # the sessions, chairs, keynotes, tutorials and panels
python3 tools/import_workshops.py --dblp dblp-saso-all.tsv
                                       # the workshops
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
