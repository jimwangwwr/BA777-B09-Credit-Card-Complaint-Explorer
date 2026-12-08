# BA777 B09 Credit Card Complaint Explorer

BA777 final project front end, Team B09 (Cohort B, Team 9).

**Live page:** https://jimwangwwr.github.io/BA777-B09-Credit-Card-Complaint-Explorer/

An interactive page built on the same BigQuery table as our notebook
(`ba777-group9.team9.complaints_clean`, 313,144 credit card complaints sent to the CFPB from 2020 to 2025).
It lets a reader pick one thing and compare it with everyone else:

| Tab | Pick | What it shows | Notebook questions |
|---|---|---|---|
| Company | a company and what to compare it with | complaints per year, money back on purchase disputes by year, issue mix, how complaints were closed | Q5 to Q8 |
| State | a state (50 states, DC and Puerto Rico) | complaints per 100,000 residents by year, issue mix, all 52 areas ranked | Q12 |
| Issue | one of the nine issues | issuer vs credit bureau complaints by year, share of all complaints, purchase dispute sub-issues, a sortable company table | Q1 to Q4, Q6 |
| Customer groups | Servicemember, Older American, or both | explanation-only share inside each issue, issue mix | Q11 |

Every chart has a "See the numbers" table under it, and hovering a mark shows its values.

## Files

| File | What it does |
|---|---|
| `index.html` | the page (plain HTML, CSS and JavaScript, charts drawn as SVG, no libraries) |
| `data.js` | the numbers the page uses, packed from `data/raw.json` |
| `build_data.py` | queries BigQuery and writes `data/raw.json` |
| `pack_data.py` | shortens names and packs `data/raw.json` into `data.js` |
| `prompts.md` | the prompts we gave Claude Code to build this |

## Definitions (same as the notebook)

- Rates about how a complaint was closed use only known responses: closed with explanation, non-monetary relief or monetary relief.
- Answered on time = timely "Yes" / (timely "Yes" + "No").
- State rates divide by the Census population estimate for each year (`team9.state_population`).
- Companies with fewer than 100 complaints are grouped as "All other companies".
- A rate based on fewer than 30 complaints is not shown.

## Run it locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8777
```

To rebuild the data (needs BigQuery access to `ba777-group9`):

```bash
python build_data.py && python pack_data.py
```

Built by Team B09 (Jim, Dhruv, Daniel, Mia, Ricardo) with Claude Code (AI-built).
