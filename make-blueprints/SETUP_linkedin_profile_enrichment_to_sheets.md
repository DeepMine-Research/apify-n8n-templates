# Make.com Setup: LinkedIn Profile Enrichment to Google Sheets

**Blueprint file:** `make_linkedin_profile_enrichment_to_sheets.json`
**Actor:** [deepmine/linkedin-profile-scraper](https://apify.com/deepmine/linkedin-profile-scraper)
**What it does:** reads the LinkedIn profile links you paste and adds one Google Sheets row per profile with full name, headline, job title, current company, seniority, job function, location and followers. It needs no LinkedIn login or cookies, so no account is put at risk.

## The scenario (3 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the profiles (up to 300 seconds) |
| 2 | Iterator | One bundle per profile |
| 3 | Google Sheets, Add a Row | Adds the enriched profile |

## Before you import

1. An Apify account. Copy your API token from Apify Console, Settings, API and Integrations.
2. A Google Sheet with a tab named **Enriched** and this header row (10 columns, A to J):

   Profile link sent, Full name, Headline, Job title, Company, Seniority, Job function, Location, Followers, LinkedIn URL

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_linkedin_profile_enrichment_to_sheets.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 3, add your Google connection, then pick your spreadsheet and the **Enriched** tab. Check that the 10 values line up with columns A to J.
5. Click **Run once**, then set the schedule to by hand when you have a new list, or once a week (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "profileUrls": [
    "REPLACE_WITH_LINKEDIN_PROFILE_URL"
  ],
  "includeSkills": true,
  "googleLookup": true
}
```

- `profileUrls`: replace the placeholder with your profile links, one per entry, such as `https://www.linkedin.com/in/<profile>`, or just the last part of the link. Repeats are read once.
- Links that are not profiles, removed profiles and profiles LinkedIn does not open are not charged, so the placeholder alone returns no rows and costs nothing.
- `includeSkills` and `googleLookup` fill in job titles and companies that the public page leaves out, at no extra charge.
- To read the links from a sheet, put **Google Sheets, Search Rows** and an **Array aggregator** in front of module 1 and map the aggregated links into `profileUrls`.

## Cost and limits

- **Apify:** $1.49 per 1,000 profiles on Free, $1.29 on Starter, $1.09 on Scale, $0.99 on Business, no start fee (list prices, December 13, 2026). 100 profiles cost at most $0.149 on Free and $0.099 on Business.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.50`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 2 per run plus 1 per profile.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Split long lists into batches of about 100 links.
- **No rows:** the list still holds the placeholder, or none of the links are LinkedIn profiles.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/linkedin-profile-scraper (version 0.3.4).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
