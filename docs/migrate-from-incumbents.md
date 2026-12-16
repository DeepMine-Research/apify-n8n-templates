# Switch Scrapers in One Line: Migration Cheatsheet

Move a TikTok, Google Maps, Facebook, YouTube or Instagram pipeline to a lower bill by changing one Actor ID. Your saved input JSON keeps working, because each Actor below reads the input names of the scraper you use today.

All prices are Apify Store list prices per 1,000 results as of December 13, 2026. Your Apify plan sets the tier (Free, Starter, Scale, Business). Check each Pricing tab before you switch.

## Monthly bill at 1,000,000 results

| You use today | Switch to | Business tier: today | Business tier: after | Starter tier: today | Starter tier: after |
|---|---|---:|---:|---:|---:|
| clockworks/tiktok-scraper | deepmine/tiktok-scraper | $1,700 | **$190** | $3,000 | **$250** |
| compass/crawler-google-places, with place details and website contacts | deepmine/google-maps-scraper | $3,600 | **$50** | $7,000 | **$70** |
| apify/facebook-posts-scraper | deepmine/facebook-posts-scraper | $2,000 | **$490** | $4,000 | **$690** |
| streamers/youtube-scraper | deepmine/youtube-scraper | $2,400 | **$190** | $3,000 | **$250** |
| apify/instagram-scraper | deepmine/instagram-scraper | $1,500 | **$90** | $2,300 | **$120** |

How the "today" column is built: the primary result price times 1,000. The Google Maps row adds the place details and contacts add-ons that the switch includes for free. Optional add-ons you may also pay today are listed under each section and make the gap larger. Start fees are left out of every row.

**A five-platform stack at 1M results each on Business:** $11,200 per month today, $1,010 per month after the switch.

## The change

Python ([apify-client](https://pypi.org/project/apify-client/)):

```diff
 client = ApifyClient(os.environ["APIFY_TOKEN"])
-run = client.actor("clockworks/tiktok-scraper").call(run_input=run_input)
+run = client.actor("deepmine/tiktok-scraper").call(run_input=run_input)
 items = client.dataset(run["defaultDatasetId"]).list_items().items
```

Node.js ([apify-client](https://www.npmjs.com/package/apify-client)):

```diff
 const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
-const run = await client.actor('clockworks/tiktok-scraper').call(input);
+const run = await client.actor('deepmine/tiktok-scraper').call(input);
 const { items } = await client.dataset(run.defaultDatasetId).listItems();
```

REST API, n8n HTTP Request, Make HTTP module or Zapier webhook: replace the Actor ID in the URL (`/v2/acts/clockworks~tiktok-scraper/` becomes `/v2/acts/deepmine~tiktok-scraper/`). Add `maxTotalChargeUsd` to the run URL for a hard spending cap:

```bash
curl -X POST "https://api.apify.com/v2/acts/deepmine~tiktok-scraper/runs?maxTotalChargeUsd=1" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" -d @input.json
```

Apify tasks and schedules: create a task on the new Actor, paste the same input JSON and save it. Then point your schedule at the new task.

## 1. TikTok: clockworks/tiktok-scraper to deepmine/tiktok-scraper

```diff
-run = client.actor("clockworks/tiktok-scraper").call(run_input=run_input)
+run = client.actor("deepmine/tiktok-scraper").call(run_input=run_input)
```

**Input that keeps working:** `profiles`, `hashtags`, `searchQueries`, `postURLs`, `resultsPerPage`, `profileScrapeSections`, `oldestPostDateUnified`, `newestPostDate`, `leastDiggs`, `mostDiggs`, `videoSearchSorting`, `videoSearchDateFilter` and the download flags. Example:

```json
{
  "profiles": ["nasa"],
  "hashtags": ["booktok"],
  "searchQueries": ["street food"],
  "resultsPerPage": 30,
  "profileScrapeSections": ["videos"],
  "oldestPostDateUnified": "2026-12-01",
  "shouldDownloadVideos": false
}
```

**Output:** when your input uses those names, every row also carries the clockworks output keys your parsers read: `id`, `text`, `createTimeISO`, `webVideoUrl`, `authorMeta.name`, `playCount`, `diggCount`, `commentCount`, `shareCount`, `collectCount`, `musicMeta` and `videoMeta`. They sit next to this Actor's own fields (`url`, `creator`, `plays`, `likes`, `country` and more). Set `outputFormat` to `native` to leave them out.

**Bill at 1M videos per month:**

| | Free | Starter | Scale | Business |
|---|---:|---:|---:|---:|
| clockworks result price | $3,700 | $3,000 | $2,300 | $1,700 |
| plus clockworks date filter add-on | +$1,300 | +$1,000 | +$800 | +$600 |
| plus clockworks popularity filter add-on | +$1,300 | +$1,000 | +$800 | +$600 |
| deepmine/tiktok-scraper, filters included | **$250** | **$250** | **$220** | **$190** |

No start fee and no minimum run budget.

**Not in this Actor:** follower and following lists, video file downloads to storage, audio transcripts and AI summaries. Top comments per video are available with `maxCommentsPerVideo`, and subtitle tracks with `includeSubtitles`. For full comment threads, use [deepmine/tiktok-comments-scraper](https://apify.com/deepmine/tiktok-comments-scraper).

## 2. Google Maps: compass/crawler-google-places to deepmine/google-maps-scraper

```diff
-run = client.actor("compass/crawler-google-places").call(run_input=run_input)
+run = client.actor("deepmine/google-maps-scraper").call(run_input=run_input)
```

**Input that keeps working:** `searchStringsArray`, `locationQuery`, `maxCrawledPlacesPerSearch`, `scrapeContacts`, `scrapePlaceDetailPage`, `language`, `categoryFilterWords`, `placeMinimumStars`, `website`, `skipClosedPlaces`, `startUrls`, `placeIds`, `countryCode`, `city`, `state`, `postalCode`, `customGeolocation`, `maxReviews`, `reviewsSort`, `reviewsStartDate`, `maxImages`. Example:

```json
{
  "searchStringsArray": ["dentist"],
  "locationQuery": "Austin, TX, USA",
  "maxCrawledPlacesPerSearch": 100,
  "scrapeContacts": true,
  "scrapePlaceDetailPage": true,
  "maxReviews": 5
}
```

**Output:** rows keep the common column names (`title`, `placeId`, `totalScore`, `reviewsCount`, `phone`, `website`, `emails`, `url`), and add `primaryEmail`, `allEmailsCsv`, `emailMxValid`, social profile links and booking links.

**Bill at 1M places per month:**

| | Free | Starter | Scale | Business |
|---|---:|---:|---:|---:|
| compass place price | $4,000 | $3,000 | $2,000 | $1,500 |
| plus place details add-on | +$2,000 | +$2,000 | +$1,500 | +$1,050 |
| plus company contacts add-on | +$2,000 | +$2,000 | +$1,500 | +$1,050 |
| plus 5 reviews per place | +$2,500 | +$2,500 | +$1,850 | +$1,300 |
| deepmine/google-maps-scraper, details, contacts and reviews in the place price | **$70** | **$70** | **$60** | **$50** |

The reviews are embedded in each place row (`maxReviews`), so they add no event. Measured on the same input in the Actor's README (50 Austin dentists with contacts and 5 reviews each, December 9, 2026, Starter prices): $0.0035 for this Actor and $0.45 for compass.

**Not in this Actor:** the compass business leads database (employee names and job titles), follower counts from social profiles and AI competitor analysis. Social profile links are included. For review-level rows with their own dates, use [deepmine/google-maps-reviews-scraper](https://apify.com/deepmine/google-maps-reviews-scraper).

## 3. Facebook: apify/facebook-posts-scraper to deepmine/facebook-posts-scraper

```diff
-run = client.actor("apify/facebook-posts-scraper").call(run_input=run_input)
+run = client.actor("deepmine/facebook-posts-scraper").call(run_input=run_input)
```

**Input that keeps working:** `startUrls`, `resultsLimit`, `onlyPostsNewerThan`, `onlyPostsOlderThan`, `captionText`. Example:

```json
{
  "startUrls": [{ "url": "https://www.facebook.com/humansofnewyork" }],
  "resultsLimit": 50,
  "onlyPostsNewerThan": "2026-12-01",
  "apifyCompatible": true
}
```

**Output:** set `apifyCompatible: true` and rows are shaped like apify/facebook-posts-scraper rows, so existing parsers keep working. Without it you get the fuller row: the reaction breakdown by type, shared-post author and text, collaborators, link previews, paid partnership flags and top comments.

**Bill at 1M posts per month:**

| | Free | Starter | Scale | Business |
|---|---:|---:|---:|---:|
| apify/facebook-posts-scraper post price | $5,000 | $4,000 | $2,500 | $2,000 |
| plus date filter add-on | +$2,000 | +$1,000 | +$800 | +$600 |
| deepmine/facebook-posts-scraper, date filter included | **$890** | **$690** | **$590** | **$490** |

Video transcripts (`captionText`) cost nothing extra. Comments are optional at $0.24 per 1,000 (`includeComments`).

**Not in this Actor:** group posts. Some pages rate-limit reads; a run that stops early keeps the posts it saved and says so in the run log.

## 4. YouTube: streamers/youtube-scraper to deepmine/youtube-scraper

```diff
-run = client.actor("streamers/youtube-scraper").call(run_input=run_input)
+run = client.actor("deepmine/youtube-scraper").call(run_input=run_input)
```

**Input that keeps working:** `startUrls`, `searchQueries`, `maxResults`, `maxResultsShorts`, `maxResultStreams`, `oldestPostDate`, `sortVideosBy`, `sortingOrder`, `dateFilter`, `lengthFilter`, `subtitlesLanguage`, `subtitlesFormat`. Channel `@handle`, `youtu.be`, playlist and `/hashtag/` links are read. Example:

```json
{
  "startUrls": [{ "url": "https://www.youtube.com/@TED" }],
  "maxResults": 50,
  "maxResultsShorts": 0,
  "maxResultStreams": 0,
  "oldestPostDate": "2026-12-01",
  "subtitlesMode": "ALWAYS_SUBTITLES"
}
```

**Output:** rows include `title`, `url`, `viewCount`, `likes`, `channelName`, `channelUrl`, `numberOfSubscribers`, `date`, `duration`, `commentsCount`, `text` and `subtitles`. Compare field names on one test run before you switch a parser. `outputFormat: "rag_markdown"` returns rows ready for a model.

**Bill at 1M videos per month:**

| | Free | Starter | Scale | Business |
|---|---:|---:|---:|---:|
| streamers video price | $4,000 | $3,000 | $2,600 | $2,400 |
| plus date range add-on | +$1,300 | +$1,000 | +$800 | +$600 |
| deepmine/youtube-scraper, date filter and subtitles included | **$250** | **$250** | **$220** | **$190** |

**Not in this Actor:** speech-to-text for videos without captions, AI descriptions and summaries (those inputs are accepted so saved tasks still run, but return no AI text), results in a language or country other than English (US), and a "published before" date bound. For comments, use [deepmine/youtube-comments-scraper](https://apify.com/deepmine/youtube-comments-scraper) at $0.12 per 1,000 on Free and $0.06 on Business.

## 5. Instagram: apify/instagram-scraper to deepmine/instagram-scraper

```diff
-run = client.actor("apify/instagram-scraper").call(run_input=run_input)
+run = client.actor("deepmine/instagram-scraper").call(run_input=run_input)
```

**Input that keeps working:** `directUrls`, `resultsType` (`posts`, `reels`, `details`, `comments`), `resultsLimit`, `onlyPostsNewerThan`, `search`, `searchType`, `searchLimit`, `addParentData`. Example:

```json
{
  "directUrls": ["https://www.instagram.com/natgeo/"],
  "resultsType": "posts",
  "resultsLimit": 50,
  "onlyPostsNewerThan": "2026-12-01"
}
```

**Output:** rows keep the common field names (`url`, `shortCode`, `type`, `caption`, `likesCount`, `commentsCount`, `ownerUsername`, `timestamp`, `videoViewCount`, `displayUrl`, `childPosts`), and add `aiLabel`, `isPaidPartnership` and `sponsors`.

**Bill at 1M results per month:**

| | Free | Starter | Scale | Business |
|---|---:|---:|---:|---:|
| apify/instagram-scraper result price | $2,700 | $2,300 | $1,900 | $1,500 |
| deepmine/instagram-scraper | **$140** | **$120** | **$100** | **$90** |

Profile details rows cost the same flat rate, with no add-on. For profile rows, [deepmine/instagram-profile-scraper](https://apify.com/deepmine/instagram-profile-scraper) is $0.59 per 1,000 on Free and $0.45 on Business. For comments, [deepmine/instagram-comments-scraper](https://apify.com/deepmine/instagram-comments-scraper) is $0.25 and $0.15.

**Not in this Actor:** stories and mentions modes, comment replies (top-level comments only), video file downloads (rows carry video links, which expire) and an "older than" date bound.

## Before you switch a production pipeline

1. Run the new Actor on one saved input with a small limit and the same date window.
2. Compare row counts and the fields your pipeline reads. Map any renamed field once.
3. Set `maxTotalChargeUsd` on the run or a maximum cost in the task's run options.
4. Switch the task, schedule or workflow. Keep the old Actor ID in a comment for a week.
5. Watch the first scheduled runs: row count, run time and cost per 1,000 results in the run's billing view.

All five Actors run at 512 MB, so a Free account can run many at once.
