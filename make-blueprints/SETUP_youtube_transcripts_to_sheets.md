# Make.com Setup: YouTube Videos With Transcripts to Google Sheets

**Blueprint file:** `make_youtube_transcripts_to_sheets.json`
**Actor:** [deepmine/youtube-scraper](https://apify.com/deepmine/youtube-scraper)
**What it does:** once a week, finds this week's most viewed YouTube videos for your topic and adds one Google Sheets row per video with views, likes, comments, length and the full plain-text transcript, ready to paste into an AI tool, a summary prompt or a vector index. Subtitles are part of the video price.

## The scenario (3 modules)

| # | Module | What it does |
|---|---|---|
| 1 | HTTP, Make a request | Runs the Actor on Apify and waits for the videos (up to 300 seconds) |
| 2 | Iterator | One bundle per video |
| 3 | Google Sheets, Add a Row | Adds the video with its transcript, cut at 45,000 characters to fit a Sheets cell |

## Before you import

1. An Apify account. Copy your API token from Apify Console, Settings, API and Integrations.
2. A Google Sheet with a tab named **Videos** and this header row (12 columns, A to L):

   Video ID, Title, Channel, Views, Likes, Comments, Published, Length (s), Transcript status, Transcript, Video link, Search

## Import and connect (about 5 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_youtube_transcripts_to_sheets.json` and save.
3. Open module 1. In the header `Authorization`, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` with your Apify API token, keeping `Bearer ` in front.
4. Open module 3, add your Google connection, then pick your spreadsheet and the **Videos** tab. Check that the 12 values line up with columns A to L.
5. Click **Run once**, then set the schedule to once a week (scenario settings, clock icon).

## Change the input

Edit the **Request content** of module 1:

```json
{
  "searchQueries": [
    "ai agents tutorial"
  ],
  "maxResults": 10,
  "dateFilter": "week",
  "sortingOrder": "views",
  "subtitlesMode": "ALWAYS_SUBTITLES",
  "subtitlesFormat": "plaintext",
  "subtitlesLanguage": "en"
}
```

- `searchQueries`: your topics. To follow channels instead, replace it with `"startUrls": [{"url": "https://www.youtube.com/@TED"}]`.
- `dateFilter`: `hour`, `today`, `week`, `month` or `year`. `sortingOrder`: `relevance`, `date`, `views` or `rating`.
- `subtitlesMode: "ALWAYS_SUBTITLES"` with `subtitlesFormat: "plaintext"` gives text with no timestamps. Use `srt` or `vtt` for timed captions. A video without subtitles in your language is still saved, with `subtitlesStatus` saying why.
- Keep `maxResults` near 10 to 30 per term so the run finishes inside Make's 300-second wait.

## Cost and limits

- **Apify:** $0.25 per 1,000 videos on Free, $0.25 on Starter, $0.22 on Scale, $0.19 on Business, no start fee (list prices, December 13, 2026). The default run (10 videos) costs at most $0.0025 on Free.
- **Spending cap:** the URL sets `maxTotalChargeUsd=0.25`, the most one run can cost. Raise it for bigger runs.
- **Make operations:** about 2 per run plus 1 per video.

## If something fails

- **HTTP 401:** the token is missing or `Bearer ` was removed.
- **HTTP 408:** the run needed more than 300 seconds. Lower `maxResults` or split terms across scenarios.
- **Empty transcript column:** the video has no subtitles in `subtitlesLanguage`. Check the Transcript status column.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input form of deepmine/youtube-scraper (version 0.14.2).
- Every field the scenario reads appears in the Actor's live output rows.
- No tokens, spreadsheet IDs, channel IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
