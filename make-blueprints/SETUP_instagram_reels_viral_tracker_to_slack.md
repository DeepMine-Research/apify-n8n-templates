# Make.com Setup: Instagram Reels Viral Tracker to Slack

**Blueprint file:** `make_instagram_reels_viral_tracker_to_slack.json`
**Actor:** [deepmine/instagram-reels-search](https://apify.com/deepmine/instagram-reels-search)
**What it does:** once a day, searches Instagram Reels for your keyword, keeps reels from the last 7 days with at least 50,000 plays that no earlier run delivered, and posts one Slack digest with each reel's creator, followers, plays, likes, comments, sound and link.

## The scenario (4 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for new reels (up to 300 seconds) |
| 2 | Iterator | One bundle per new reel |
| 3 | Text aggregator | Joins the reels into one digest |
| 4 | Slack, Create a Message | Posts the digest to your channel |

When there are no new reels, the iterator has nothing to pass on and no Slack message is sent.

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_instagram_reels_viral_tracker_to_slack.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 4, add your Slack connection and pick the channel.
5. Click **Run once**, then set the schedule to once a day (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "keywords": [
    "home workout"
  ],
  "maxResultsPerKeyword": 30,
  "maxAgeDays": 7,
  "sortBy": "most_viewed",
  "minPlays": 50000,
  "historyStore": "make-reels-tracker",
  "onlyNew": true,
  "maxResults": 60
}
```

- `keywords`: topics or hashtags. Reels older than `maxAgeDays` or under `minPlays` are left out and not charged.
- `historyStore` with `onlyNew: true` returns only reels that no earlier run with the same history delivered. Reels left out are not charged.
- `sortBy`: `relevance`, `newest`, `most_viewed` or `most_liked`.
- To watch creators instead, replace `keywords` with `"profiles": ["natgeo"]`.

## Cost and limits

- **Apify:** $0.65 per 1,000 reels on Free, $0.65 on Starter, $0.55 on Scale, $0.49 on Business, no start fee (list prices, December 13, 2026). The default run (up to 60 reels) costs at most $0.039 on Free.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 4 per run.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxResultsPerKeyword` or split keywords across scenarios.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/instagram-reels-search (version 0.20.5).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
