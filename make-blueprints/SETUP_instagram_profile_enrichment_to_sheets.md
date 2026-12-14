# Make.com Setup: Instagram Profile Enrichment to Google Sheets

**Blueprint file:** `make_instagram_profile_enrichment_to_sheets.json`
**Actor:** [deepmine/instagram-profile-scraper](https://apify.com/deepmine/instagram-profile-scraper)
**What it does:** reads the Instagram profiles you list and adds one Google Sheets row per profile with followers, following, posts, engagement rate, average likes, average reel views, posting rate, follower tier, verification, business category, public business email and phone, website and last post date. Use it to vet influencers or enrich a creator list.

## The scenario (3 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the profiles (up to 300 seconds) |
| 2 | Iterator | One bundle per profile |
| 3 | Google Sheets, Add a Row | Adds the profile |

## Before you import

1. An Apify account. Copy your API token from Apify Console, Settings, API and Integrations.
2. A Google Sheet with a tab named **Profiles** and this header row (18 columns, A to R):

   Username, Name, Followers, Following, Posts, Engagement %, Avg likes, Reels avg views, Posts per week, Tier, Verified, Business, Category, Email, Phone, Website, Last post, Profile

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_instagram_profile_enrichment_to_sheets.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 3, add your Google connection, then pick your spreadsheet and the **Profiles** tab. Check that the 18 values line up with columns A to R.
5. Click **Run once**, then set the schedule to once a week, or run it by hand when your list changes (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "usernames": [
    "natgeo",
    "nasa",
    "levainbakery"
  ],
  "includeStats": true,
  "includeReels": true,
  "includeLatestPosts": true
}
```

- `usernames`: usernames, @handles, profile links or numeric user IDs. Profiles that are not found are not charged.
- `includeStats` adds average likes and comments, engagement rate and last post date. `includeReels` adds average and median reel views.
- To read the list from a sheet, put **Google Sheets, Search Rows** and an **Array aggregator** in front of module 1 and map the aggregated usernames into `usernames`.

## Cost and limits

- **Apify:** $0.59 per 1,000 profiles on Free, $0.59 on Starter, $0.52 on Scale, $0.45 on Business, no start fee (list prices, December 13, 2026). The default run (3 profiles) costs at most $0.0018 on Free.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 2 per run plus 1 per profile.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Split long lists into batches of about 200 usernames.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/instagram-profile-scraper (version 0.21.3).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
