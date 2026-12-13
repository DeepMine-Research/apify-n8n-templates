# Make.com Setup: Google Maps B2B Leads to Google Sheets

**Blueprint file:** `make_google_maps_b2b_leads_to_sheets.json`
**Actor:** [deepmine/google-maps-scraper](https://apify.com/deepmine/google-maps-scraper)
**What it does:** searches Google Maps for your terms in one location, keeps businesses that have a website and show an email or a phone, and adds one row per lead to a Google Sheet. Website emails, phones, social links and place details are part of the place price.

## The scenario (3 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the places (Apify's `run-sync-get-dataset-items` endpoint, up to 300 seconds) |
| 2 | Iterator | Turns the list of places into one bundle per place |
| 3 | Google Sheets, Add a Row | Adds the place, only if it has an email or a phone (filter on the link) |

## Before you import

1. An Apify account. Copy your API token from Apify Console, Settings, API and Integrations.
2. A Google Sheet with a tab named **Leads** and this header row (19 columns, A to S):

   Place ID, Name, Category, Email, All emails, Email domain OK, Phone, Website, Address, City, State, Country, Rating, Reviews, Facebook, Instagram, LinkedIn, Maps link, Search

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_google_maps_b2b_leads_to_sheets.json` and save.
3. Open module 1 (**Run Google Maps Scraper and get places**). In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your token, keeping the word `Bearer` and the space in front.
4. Open module 3, add your Google connection, then pick your spreadsheet and the **Leads** tab. Check that the 19 values line up with columns A to S.
5. Click **Run once**. The first run takes about a minute.

## Change the search

Edit the **Request content** of module 1. The input uses the same names as the Compass Google Maps Scraper:

```json
{
  "searchStringsArray": ["dentist", "orthodontist"],
  "locationQuery": "Austin, TX, USA",
  "maxCrawledPlacesPerSearch": 50,
  "scrapeContacts": true,
  "scrapePlaceDetailPage": false,
  "website": "withWebsite",
  "skipClosedPlaces": true,
  "maxReviews": 0,
  "maxImages": 0,
  "language": "en"
}
```

- `searchStringsArray`: what you would type in Google Maps. Each term is searched in the location.
- `maxCrawledPlacesPerSearch`: places per term. Keep runs under about 300 places so they finish inside Make's 300-second wait. In our recent runs, 100 places took 22 to 43 seconds.
- `website`: `withWebsite` for lead lists, `allPlaces` for everything.
- `scrapePlaceDetailPage: false` keeps rows light and fast. Set it to `true` for Popular Times, the star breakdown and menus (same price).

## Cost and limits

- **Apify:** $0.07 per 1,000 places on Free, $0.07 on Starter, $0.06 on Scale, $0.05 on Business, no start fee (list prices, December 11, 2026). Places your filters leave out are not charged. The default run (2 terms, 50 places each) costs at most $0.009 on Free and $0.005 on Business.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.50`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 2 per run plus 1 per lead row.
- **Duplicates:** running the same search again adds the same places again. Use it for one list per search and location, or add Make's Data store (Check existence, then Add a record, keyed by Place ID) between modules 2 and 3.

## If something fails

- **HTTP 401:** the token is missing or the word `Bearer` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxCrawledPlacesPerSearch` or split terms into separate scenarios. The run keeps going on Apify, and its places stay in your Apify account under Storage, Datasets.
- **A module shows as unknown after import:** re-add it from the table above (HTTP, Iterator, Google Sheets Add a Row) and copy the settings from this guide. It takes about 2 minutes.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/google-maps-scraper (version 1.35.6).
- Every field the sheet reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
