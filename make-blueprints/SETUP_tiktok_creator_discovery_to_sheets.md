# Make.com Setup: TikTok Creator Discovery to Google Sheets

**Blueprint file:** `make_tiktok_creator_discovery_to_sheets.json`
**Actor:** [deepmine/tiktok-search-api](https://apify.com/deepmine/tiktok-search-api)
**What it does:** searches TikTok for your keyword, keeps one high-view video per creator from the last month and adds one Google Sheets row per creator with followers, verification, public business email, bio link and their best video. It is a ready outreach list for influencer marketing.

## The scenario (3 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the results (up to 300 seconds) |
| 2 | Iterator | One bundle per creator |
| 3 | Google Sheets, Add a Row | Adds the creator and their best video |

## Before you import

1. An Apify account. Copy your API token from Apify Console, Settings, API and Integrations.
2. A Google Sheet with a tab named **Creators** and this header row (11 columns, A to K):

   Creator, Name, Followers, Verified, Email, Bio link, Best video views, Likes, Best video, Posted, Keyword

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_tiktok_creator_discovery_to_sheets.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 3, add your Google connection, then pick your spreadsheet and the **Creators** tab. Check that the 11 values line up with columns A to K.
5. Click **Run once**, then set the schedule to once a week (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "keywords": [
    "skincare routine"
  ],
  "datePosted": "thisMonth",
  "sortOrder": "mostViews",
  "minPlays": 100000,
  "uniqueAuthors": true,
  "includeAuthorProfile": true,
  "maxVideosPerKeyword": 50,
  "maxVideosTotal": 50
}
```

- `keywords`: topics or hashtags. `uniqueAuthors: true` keeps only the first video of each creator, and videos left out are not charged.
- `datePosted`: `today`, `thisWeek`, `thisMonth`, `3months`, `6months` or `allTime`. `minPlays` sets the view floor. Both are included in the price.
- `includeAuthorProfile: true` reads each creator's public profile for the bio link and a business email when one is shown. It takes longer, at no extra charge.
- For a video feed instead of a creator list, set `uniqueAuthors` to `false` and add `desc`, `comments` and `shares` to the `fields=` list in the URL.

## Cost and limits

- **Apify:** $0.24 per 1,000 videos on Free, $0.24 on Starter, $0.21 on Scale, $0.17 on Business, no start fee (list prices, December 13, 2026). The default run (up to 50 creators) costs at most $0.012 on Free.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 2 per run plus 1 per creator.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxVideosTotal` or set `includeAuthorProfile` to `false`.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/tiktok-search-api (version 1.25.1).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
