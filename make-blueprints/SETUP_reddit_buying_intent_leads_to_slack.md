# Make.com Setup: Reddit Buying-Intent Leads to Slack

**Blueprint file:** `make_reddit_buying_intent_leads_to_slack.json`
**Actor:** [deepmine/reddit-scraper](https://apify.com/deepmine/reddit-scraper)
**What it does:** every hour, searches new Reddit posts for the phrases people use when they shop for a product like yours, keeps the posts the Actor labels high or medium lead intent and posts one Slack digest with each post's community, votes, comments and link. `monitorMode` skips posts earlier runs delivered, so each lead arrives once and is charged once.

## The scenario (4 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the posts (up to 300 seconds) |
| 2 | Iterator | One bundle per post |
| 3 | Text aggregator | Joins the posts with high or medium lead intent into one digest (filter on the link) |
| 4 | Slack, Create a Message | Posts the digest to your channel |

When no post passes the filter, the aggregator has nothing to join and no Slack message is sent.

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_reddit_buying_intent_leads_to_slack.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 4, add your Slack connection and pick the channel.
5. Click **Run once**, then set the schedule to every hour (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "searches": [
    "looking for a crm",
    "crm recommendation"
  ],
  "searchType": "posts",
  "matchMode": "phrase",
  "searchSort": "new",
  "searchTime": "day",
  "maxItemsPerSource": 50,
  "maxResults": 100,
  "includeSentiment": true,
  "includeLeadIntent": true,
  "monitorMode": true
}
```

- `searches`: the phrases buyers type, such as `looking for a crm`, `alternative to <brand>` or `best tool for <job>`. `matchMode: "phrase"` keeps exact phrases only.
- `searchTime: "day"` and `searchSort: "new"` read the newest posts. `monitorMode: true` remembers what was delivered, so hourly runs bring only new posts.
- `includeLeadIntent` adds `leadIntent` (high, medium, low or none) and `includeSentiment` adds `sentiment`, both at no extra charge.
- To watch your brand instead, set `searches` to your brand name and remove the filter on module 3.

## Cost and limits

- **Apify:** $0.07 per 1,000 results on Free, $0.07 on Starter, $0.06 on Scale, $0.05 on Business, no start fee (list prices, December 13, 2026). The default run (2 phrases, up to 100 posts) costs at most $0.007 on Free.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 3 per run plus 1 per post.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxResults` or split phrases across scenarios.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Switching from another Actor

trudax/reddit-scraper-lite lists $1.80 per 1,000 results on Free and $1.00 on Business, and bills Apify platform usage on top, so the same posts cost 25.7x / 20x more before usage. The full trudax/reddit-scraper is marked deprecated on Apify Store. The [Reddit switch guide](https://github.com/DeepMine-Research/apify-drop-in-migrator/blob/main/switch-guides/reddit.md) lists which input names carry over.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/reddit-scraper (version 0.45.1).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
