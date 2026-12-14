# Make.com Setup: Google Rank Tracker to Google Sheets

**Blueprint file:** `make_google_serp_rank_tracker_to_sheets.json`
**Actor:** [deepmine/google-search-scraper](https://apify.com/deepmine/google-search-scraper)
**What it does:** once a day, searches Google for your keywords and adds one Google Sheets row for each organic result that belongs to your domain, with the date, keyword, country, position, URL and title. Over time the sheet becomes your rank history, ready for a chart.

## The scenario (3 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the results (up to 300 seconds) |
| 2 | Iterator | One bundle per result |
| 3 | Google Sheets, Add a Row | Adds the result only if it is organic and on your domain (filter on the link) |

## Before you import

1. An Apify account. Copy your API token from Apify Console, Settings, API and Integrations.
2. A Google Sheet with a tab named **Rankings** and this header row (8 columns, A to H):

   Date, Keyword, Country, Position, Domain, URL, Title, Page

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_google_serp_rank_tracker_to_sheets.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 3, add your Google connection, then pick your spreadsheet and the **Rankings** tab. Check that the 8 values line up with columns A to H. Open the filter on the link before module 3 and replace `hubspot.com` with your domain.
5. Click **Run once**, then set the schedule to once a day (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "queries": [
    "crm software",
    "email marketing software"
  ],
  "countryCode": "us",
  "languageCode": "en",
  "maxPagesPerQuery": 3
}
```

- `queries`: the keywords you rank for. Each page holds about 10 organic results, so `maxPagesPerQuery: 3` tracks the top 30.
- `countryCode` and `languageCode`: Google's two-letter country (`us`, `gb`, `de`, ...) and interface language (`en`, `de`, `pt-BR`, ...).
- To track several domains, add more conditions with OR to the filter, or remove the filter to save the full top 30 for competitor research.
- AI Overview, People also ask and related searches come with each run. Add `aiOverview`, `peopleAlsoAsk` or `relatedQueries` to the `fields=` list to use them.

## Cost and limits

- **Apify:** $0.18 per 1,000 results on Free, $0.15 on Starter, $0.13 on Scale, $0.12 on Business, no start fee (list prices, December 13, 2026). The default run (2 keywords, 3 pages, about 60 results) costs about $0.011 on Free.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 2 per run plus 1 per matching row.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxPagesPerQuery` or split keywords across scenarios.
- **No rows:** your domain is not in the pages read, or the filter still holds `hubspot.com`.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/google-search-scraper (version 0.12.37).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
