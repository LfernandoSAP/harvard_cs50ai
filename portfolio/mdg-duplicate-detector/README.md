# MDG Duplicate Detector

A small tool that flags likely duplicate Business Partner records in SAP
Master Data Governance, and tells you exactly why it flagged them instead of
just spitting out a score.

## Why I built this

I was poking around SAP's MDG100 training system (Master Data Governance on
S/4HANA) and ran into something interesting in the demo data. Two Business
Partners, 1000013 and 1000014, both named "Claire Cooper", same address
("Main Street 1, 69190 Walldorf, Germany") — but one is listed as `Ms.` /
Female and the other as `Mr.` / Male.

![MDG "Search Business Partners" app](assets/business_partners_search.jpg)

![Result list with the demo Business Partners, including Claire Cooper](assets/claire_cooper_duplicate.jpg)

Here's the pair side by side:

| 1000013 | 1000014 |
|---|---|
| ![1000013, Claire Cooper, Ms., Female](assets/1000013_claire_cooper.jpg) | ![1000014, Claire Cooper, Mr., Male](assets/1000014_claire_cooper.jpg) |

And for contrast, a record that's genuinely unrelated (1000012, Eva Lovely —
different name, different address entirely):

![1000012, Eva Lovely, unrelated record](assets/1000012_eva_lovely.jpg)

That one conflicting field is the whole problem in a nutshell. A rule that
says "flag if name and address match" catches this pair correctly. A rule
that says "flag only if *every* field matches" misses it, because one field
genuinely doesn't. Most of the actual difficulty in deduplicating master
data lives in that gap — and it's exactly the kind of thing a data steward
has to eyeball before merging two records, not something you want a model
to silently decide on its own.

## How it works

`detector.py` scores every pair of records on a few features and combines
them into a single number, but — and this is the part I cared about most —
it never hides the reasoning behind that number:

| Feature | Weight | How |
|---|---|---|
| Name similarity | 0.40 | Jaro-Winkler (hand-rolled, no libraries) |
| Street similarity | 0.30 | Jaro-Winkler |
| City match | 0.15 | Exact |
| Postal code match | 0.15 | Exact |
| Phone/email corroboration | +0.10 bonus | Exact match on either |

Anything scoring 0.82 or above gets flagged. If `Title` or `Sex` disagree
between the two records, I don't let that single field kill an otherwise
strong match — instead the tool flags the pair *and* prints a warning so
whoever's reviewing it knows precisely what to double-check. That's the
same idea I leaned on in the logic-based projects earlier in CS50 AI
(Knights, Crossword): show your work, don't just hand back a verdict.

## The data

There's no way to pull real production data for this, obviously, so
`data/business_partners.csv` is a synthetic set of 22 records built to match
the actual field structure I saw in MDG100 (ID, Title, First/Last Name, Sex,
Street, Postal Code, City, Country, Region, Phone, Email). It mixes in:

- The real Claire Cooper case as the anchor example
- A few typo-style duplicates ("Cooper" → "Coopr", "Fischer" → "Fisher")
- Some exact duplicates
- A handful of records that share a name or a city *on purpose*, so the
  detector has a chance to get it wrong (two unrelated "Frank Mayer"s in
  different cities, for instance)

`data/ground_truth_pairs.csv` labels eleven of these pairs by hand so I could
actually measure how the thing performs instead of eyeballing it.

## Results

```
python detector.py data/business_partners.csv --ground-truth data/ground_truth_pairs.csv
```

```
Evaluated 11 labeled pairs at threshold 0.82
True Positives:  7
False Negatives: 0
True Negatives:  4
False Positives: 0
Sensitivity (recall on real duplicates): 100.00%
Specificity (recall on real distincts):  100.00%
```

100% on both metrics, which sounds great but I want to be honest about what
it actually means here: this is a tiny, hand-built test set that I designed
to be solvable by this exact approach. It's not evidence the thing would
nail every case on a real MDG table, where you'd run into messier stuff —
married couples sharing an address, fathers and sons with the same name, that
sort of thing — that would need either a higher bar of evidence or just a
human in the loop. Which, again, is the point of MDG's own Cleansing Case
workflow: this tool is meant to *suggest*, not auto-merge.

## Running it

```
python detector.py data/business_partners.csv
```

Prints every pair above the threshold along with the field-by-field
breakdown of why it got flagged.

## Dashboard

Wanted something a non-technical reviewer could actually look at, so there's
also a Streamlit UI (`dashboard.py`) — a table of flagged pairs with the
same explanation you'd get from the CLI, but expandable and with a slider to
play with the threshold live.

```
pip install -r requirements.txt
streamlit run dashboard.py
```

You can drop in your own CSV (same columns as the sample data) or just use
what's bundled.

## REST API

`api.py` puts the same logic behind a small FastAPI service —
`/v1/duplicates/check` for a single pair, `/v1/duplicates/scan` for a batch,
plus a `/health` endpoint. The idea being: this is the shape a real
integration would take if it were called from an MDG-side extension (a BAdI,
or a side-by-side UI extension) right before a "Create Cleansing Case"
action goes through.

```
pip install -r requirements.txt
uvicorn api:app --reload
```

Swagger docs land at `http://127.0.0.1:8000/docs`.

There's also a `manifest.yml` for pushing it to Cloud Foundry on SAP BTP
(`cf push`) — it deploys as a standalone microservice, not as anything
running inside an actual MDG system.

## What this isn't

To be clear about scope: this doesn't touch any real SAP API, and there's no
MDG-side trigger actually wired up anywhere — that part's still just a "this
is how it would connect" description in this README, not working code. The
detection logic itself, though, has zero SAP dependency; it'll run on any
CSV shaped like a Business Partner table.
