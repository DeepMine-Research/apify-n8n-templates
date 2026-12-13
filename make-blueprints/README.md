# Make.com blueprints

Three Make.com scenarios that run `deepmine/*` Actors on Apify. They call Apify with Make's standard HTTP module, so you only need your Apify API token, not an Apify app connection in Make. Each blueprint has a setup guide with the import steps, the input to edit, the cost per run and fixes for common errors.

| Blueprint | Actor | What it does | Setup guide | Spend cap per run |
|---|---|---|---|---:|
| [Google Maps B2B leads to Sheets](make_google_maps_b2b_leads_to_sheets.json) | [deepmine/google-maps-scraper](https://apify.com/deepmine/google-maps-scraper) | Searches Google Maps for your terms in one location and adds one Google Sheets row per business that has a website and shows an email or a phone. | [Setup](SETUP_google_maps_b2b_leads_to_sheets.md) | $0.50 |
| [Meta Ads competitor spy to Slack](make_meta_ads_competitor_spy_to_slack.json) | [deepmine/meta-ad-library](https://apify.com/deepmine/meta-ad-library) | Once a day, posts one Slack digest of new ads from the competitors you list. After the first run, only new ads are delivered and charged. | [Setup](SETUP_meta_ads_competitor_spy_to_slack.md) | $0.25 |
| [Daily remote jobs feed to Airtable](make_daily_remote_jobs_feed_to_airtable.json) | [deepmine/linkedin-jobs-search](https://apify.com/deepmine/linkedin-jobs-search) and [deepmine/indeed-jobs](https://apify.com/deepmine/indeed-jobs) | Every morning, adds remote jobs posted in the last 24 hours on LinkedIn and Indeed for your job title, one Airtable record per job. No LinkedIn or Indeed login. | [Setup](SETUP_daily_remote_jobs_feed_to_airtable.md) | $0.25 per Actor call |

## Import in 5 minutes

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor, choose **Import Blueprint** and pick a file from this folder.
3. In each HTTP module, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` in the `Authorization` header with your Apify API token (Apify Console, Settings, API and Integrations). Keep `Bearer ` in front.
4. Add your Google Sheets, Slack or Airtable connection and pick the sheet, channel or table.
5. Click **Run once** to test, then set the schedule.

## Built the same way, all three

- Each Actor call uses Apify's `run-sync-get-dataset-items` endpoint and waits up to 300 seconds for the results.
- Runs use 512 MB, and every Apify call sets `maxTotalChargeUsd`, the most one run can cost.
- The files hold no tokens, spreadsheet IDs, channel IDs or connection IDs. Every value you fill in starts with `REPLACE_WITH_`.
- Input names match each Actor's live input form, and every field a scenario reads appears in the Actor's live output rows.

## Status

The tests in this repository check each blueprint offline: valid JSON, unique module IDs, references only to modules that exist, no stored connections, and a spend cap on every Apify call. The blueprints have not been import-tested in a Make account yet. If a module shows as unknown after import, re-add it from the module table in its setup guide. Found a problem? Open an issue in this repository.
