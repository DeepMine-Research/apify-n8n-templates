# Make.com Setup: Meta Ads Competitor Spy to Slack

**Blueprint file:** `make_meta_ads_competitor_spy_to_slack.json`
**Actor:** [deepmine/meta-ad-library](https://apify.com/deepmine/meta-ad-library)
**What it does:** once a day, checks the Meta Ad Library for new ads from the competitors you list and posts one Slack digest with each new ad's headline, text, format, platforms, button, landing page and Ad Library link. Only new ads are delivered and charged after the first run.

## The scenario (4 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify with only-new monitoring and waits for the ads (up to 300 seconds) |
| 2 | Iterator | One bundle per new ad |
| 3 | Text aggregator | Joins the new ads into one digest |
| 4 | Slack, Create a Message | Posts the digest to your channel |

When there are no new ads, the iterator has nothing to pass on and no Slack message is sent.

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_meta_ads_competitor_spy_to_slack.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token (Apify Console, Settings, API and Integrations), keeping `Bearer ` in front.
4. Open module 4, add your Slack connection and pick the channel.
5. Click **Run once**, then set the schedule to once a day (scenario settings, clock icon).

## Pick your competitors

Edit the **Request content** of module 1:

```json
{
  "advertisers": ["https://www.facebook.com/nike", "https://www.facebook.com/adidas"],
  "country": "US",
  "activeStatus": "active",
  "sortBy": "recent",
  "onlyNewAds": true,
  "maxAdsPerQuery": 30
}
```

- `advertisers`: Facebook page links, page names, page IDs, their Ad Library links, or Instagram profile links.
- `onlyNewAds: true`: for the same advertisers and filters, ads already delivered by earlier runs are skipped and not charged. The first run has no history, so it sends up to `maxAdsPerQuery` ads per advertiser.
- `country`: two letters, or `ALL`. For several countries at once, use `"countries": ["US", "GB"]` instead.
- To track a keyword instead of brands, replace `advertisers` with `"searchQueries": ["protein powder"]`.
- Optional, same price: `"includeAdDetails": true` (EU and UK reach and targeting, advertiser verification) and `"enrichStores": true` (store platform, currency, tracking tools and public contacts from each landing page). Add their fields to the `fields=` list in the URL if you want them in the digest.

Input names from apify/facebook-ads-scraper and curious_coder/facebook-ads-library-scraper (`startUrls`, `urls`, `resultsLimit`, `count`) are read too, so an existing input can be pasted as-is.

## Send to Notion instead (or as well)

Add **Notion, Create a Database Item** after module 2 (before the aggregator, or on a Router branch), pick your database and map: Name = `{{2.headline}}`, Advertiser = `{{2.pageName}}`, Started = `{{2.startedAt}}`, Landing page = `{{2.landingUrl}}`, Ad Library = `{{2.adLibraryUrl}}`, Text = `{{2.adTextSnippet}}`. Each new ad becomes one page.

## Cost and limits

- **Apify:** $0.13 per 1,000 ads on Free, $0.13 on Starter, $0.11 on Scale, $0.10 on Business, no start fee (list prices, December 11, 2026). The first run (2 advertisers, 30 ads each) costs at most $0.0078 on Free; daily runs after that pay only for new ads.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25` per run.
- **Speed:** in our recent runs, 30 ads took 8 to 17 seconds.
- **Make operations:** about 4 per run.

## If something fails

- **HTTP 401:** token missing, or `Bearer ` removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxAdsPerQuery` or split advertisers across scenarios.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/meta-ad-library (version 0.11.3).
- Every field the digest reads appears in the Actor's live output rows.
- No tokens, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
