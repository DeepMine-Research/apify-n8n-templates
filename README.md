# Apify n8n Drop-In Templates

Thirteen ready-to-import n8n workflows, ten Make.com blueprints and two switch guides that move Google Maps leads, Meta Ads, LinkedIn jobs and profiles, YouTube videos and transcripts, YouTube comments, TikTok, Instagram Reels and profiles, Facebook, Reddit and Google rank tracking onto `deepmine/*` Actors on Apify. Keep your Apify account, your token and the input JSON you already use. On the same Apify plan, the list price is lower on every workflow: from **1.5x** on Google results pages to **114x** on Google Maps leads.

- **30-second switch in code:** change one Actor ID. The field names of the Actor you use today keep working.
- **5-minute setup in n8n or Make:** import a JSON file, paste your input, pick your credentials, activate.
- **Safe by default:** every workflow imports inactive, holds no tokens, and caps each run's spend.

**All-in prices, checked December 15, 2026** (USD per 1,000 results, no start fees):

| Actor | Use it for | Free | Business |
| --- | --- | ---: | ---: |
| [Google Maps Scraper](https://apify.com/deepmine/google-maps-scraper) | Places with emails and phones | $0.07 | $0.05 |
| [TikTok Scraper](https://apify.com/deepmine/tiktok-scraper) | Videos with transcripts | $0.25 | $0.19 |
| [YouTube Scraper](https://apify.com/deepmine/youtube-scraper) | Videos with subtitles | $0.25 | $0.19 |
| [LinkedIn Jobs Scraper](https://apify.com/deepmine/linkedin-jobs-search) | Jobs with job and company details | $0.06 | $0.049 |
| [Meta Ad Library](https://apify.com/deepmine/meta-ad-library) | Ads with details and EU reach | $0.13 | $0.10 |
| [Instagram Scraper](https://apify.com/deepmine/instagram-scraper) | Posts, reels and profiles | $0.14 | $0.09 |
| [Reddit Scraper](https://apify.com/deepmine/reddit-scraper) | Posts, comments and users | $0.07 | $0.05 |

For comparison, `compass/crawler-google-places` lists $4.00 on Free and $1.50 on Business per 1,000 places, and `clockworks/tiktok-scraper` lists $3.70 and $1.70 per 1,000 results.

> **Running 100k+ rows a month?** Email [enterprise@preternix.com](mailto:enterprise@preternix.com) for a free 1,000-row side-by-side test and a Business plan cost projection.

## Copy-paste quickstart

Each snippet runs [Google Maps Scraper](https://apify.com/deepmine/google-maps-scraper) by its permanent Actor ID, `tCSAxbHnQ5BBxJOFK`, which stays the same even if the Actor is renamed. `maxTotalChargeUsd` stops the run at $0.05, well above what this small test costs at the price above.

Copy your `APIFY_TOKEN` from the [Apify integrations settings](https://console.apify.com/settings/integrations) first.

**Python** (`pip install "apify-client>=3"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("tCSAxbHnQ5BBxJOFK").call(  # Google Maps Scraper
    run_input={
        "searchStringsArray": ["coffee shops"],
        "locationQuery": "Austin, TX",
        "maxCrawledPlacesPerSearch": 10,
    },
    max_total_charge_usd=Decimal("0.05"),
)
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item)
```

**Node.js or TypeScript** (`npm install apify-client`, save as `quickstart.mjs` or `quickstart.ts`)

```typescript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('tCSAxbHnQ5BBxJOFK').call( // Google Maps Scraper
  {
    searchStringsArray: ['coffee shops'],
    locationQuery: 'Austin, TX',
    maxCrawledPlacesPerSearch: 10,
  },
  { maxTotalChargeUsd: 0.05 },
);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**cURL** (waits for the run, then prints the dataset as JSON)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchStringsArray":["coffee shops"],"locationQuery":"Austin, TX","maxCrawledPlacesPerSearch":10}'
```

Ready inputs in [examples/presets](examples/presets), each checked against the Actor's input schema on December 15, 2026:

- [`quickstart.json`](examples/presets/quickstart.json): the input above, 10 coffee shops in Austin.
- [`dentist-leads-with-email.json`](examples/presets/dentist-leads-with-email.json): up to 50 Chicago dentists that publish an email address.
- [`restaurant-reviews.json`](examples/presets/restaurant-reviews.json): 10 Boston restaurants with their 15 newest reviews each.

The same ID is on the Actor's **API** tab in Apify Console. The name `deepmine/google-maps-scraper` works too (`deepmine~google-maps-scraper` in REST URLs).

## What you save

List prices per 1,000 results on Apify Store, checked December 13, 2026. Your Apify plan sets the tier.

| Workflow | Actor you use today, Free / Business | Drop-in Actor, Free / Business | Lower by, Free / Business |
|---|---|---|---:|
| [TikTok monitor](n8n/tiktok-clockworks-dropin-monitor.json) | clockworks/tiktok-scraper: $3.70 / $1.70, plus $1.30 / $0.60 for each date or popularity filter | [deepmine/tiktok-scraper](https://apify.com/deepmine/tiktok-scraper): **$0.25 / $0.19**, filters included | **15x / 9x** before filter add-ons |
| [Google Maps leads](n8n/google-maps-lead-enrichment-crm.json) | compass/crawler-google-places with place details and company contacts: $8.00 / $3.60 | [deepmine/google-maps-scraper](https://apify.com/deepmine/google-maps-scraper): **$0.07 / $0.05**, details and website contacts included | **114x / 72x** |
| [Facebook posts monitor](n8n/facebook-posts-competitor-monitor.json) | apify/facebook-posts-scraper: $5.00 / $2.00, plus $2.00 / $0.60 for the date filter | [deepmine/facebook-posts-scraper](https://apify.com/deepmine/facebook-posts-scraper): **$0.89 / $0.49**, date filter included | **5.6x / 4.1x** before the date filter |
| [YouTube comment sentiment](n8n/youtube-comments-brand-sentiment.json) | streamers/youtube-comments-scraper: $2.00 / $0.90 | [deepmine/youtube-comments-scraper](https://apify.com/deepmine/youtube-comments-scraper): **$0.12 / $0.06** | **16.7x / 15x** |
| [Reddit brand alerts](n8n/reddit-brand-alert-monitor.json) and [buying-intent leads](make-blueprints/make_reddit_buying_intent_leads_to_slack.json) | trudax/reddit-scraper-lite: $1.80 / $1.00, plus Apify platform usage | [deepmine/reddit-scraper](https://apify.com/deepmine/reddit-scraper): **$0.07 / $0.05**, sentiment and lead-intent labels included | **25.7x / 20x** before usage |
| [Meta Ads competitor alerts](n8n/meta-ads-competitor-ad-alerts.json) | apify/facebook-ads-scraper: $5.80 / $3.40 | [deepmine/meta-ad-library](https://apify.com/deepmine/meta-ad-library): **$0.13 / $0.10** | **44.6x / 34x** |
| [LinkedIn jobs hiring feed](n8n/linkedin-jobs-hiring-feed-airtable.json) | curious_coder/linkedin-jobs-scraper: $2.00 / $1.00 | [deepmine/linkedin-jobs-search](https://apify.com/deepmine/linkedin-jobs-search): **$0.06 / $0.049**, job details included | **33.3x / 20.4x** |
| [YouTube transcript research](n8n/youtube-transcripts-ai-research.json) | streamers/youtube-scraper: $4.00 / $2.40, plus $1.30 / $0.60 for the date filter | [deepmine/youtube-scraper](https://apify.com/deepmine/youtube-scraper): **$0.25 / $0.19**, subtitles and date filter included | **16x / 12.6x** before the date filter |
| [TikTok viral and creator discovery](n8n/tiktok-viral-creator-discovery.json) | clockworks/tiktok-scraper: $3.70 / $1.70, plus $1.30 / $0.60 for each date or popularity filter | [deepmine/tiktok-search-api](https://apify.com/deepmine/tiktok-search-api): **$0.24 / $0.17**, filters included | **15.4x / 10x** before filter add-ons |
| [Instagram Reels tracker](n8n/instagram-reels-viral-keyword-tracker.json) | apify/instagram-reel-scraper: $2.60 / $1.00 | [deepmine/instagram-reels-search](https://apify.com/deepmine/instagram-reels-search): **$0.65 / $0.49** | **4x / 2x** |
| [Instagram influencer enrichment](n8n/instagram-influencer-profile-enrichment.json) | apify/instagram-profile-scraper: $2.60 / $1.60 | [deepmine/instagram-profile-scraper](https://apify.com/deepmine/instagram-profile-scraper): **$0.59 / $0.45**, engagement stats included | **4.4x / 3.6x** |
| [LinkedIn profile enrichment](n8n/linkedin-profile-b2b-enrichment.json) | harvestapi/linkedin-profile-scraper: $4.00 / $3.20 | [deepmine/linkedin-profile-scraper](https://apify.com/deepmine/linkedin-profile-scraper): **$1.49 / $0.99**, no login or cookies | **2.7x / 3.2x** |
| [Google rank tracker](n8n/google-serp-rank-monitor.json) | apify/google-search-scraper: $4.50 / $1.80 per 1,000 results pages | [deepmine/google-search-scraper](https://apify.com/deepmine/google-search-scraper): **$0.18 / $0.12** per 1,000 results, about $1.80 / $1.20 per 1,000 pages of 10, AI Overview included | **2.5x / 1.5x** per page |

None of the drop-in Actors charge a start fee. Start fees on the other Actors are left out of every number above. Free is the Apify Free plan, Business is the Business plan list price.

**At 1,000,000 results a month on the Business tier:**

| Switch | Today | After | Saved per year |
|---|---:|---:|---:|
| clockworks/tiktok-scraper to deepmine/tiktok-scraper | $1,700 | **$190** | $18,120 |
| compass/crawler-google-places (details and contacts) to deepmine/google-maps-scraper | $3,600 | **$50** | $42,600 |
| apify/facebook-posts-scraper to deepmine/facebook-posts-scraper | $2,000 | **$490** | $18,120 |
| streamers/youtube-comments-scraper to deepmine/youtube-comments-scraper | $900 | **$60** | $10,080 |
| apify/facebook-ads-scraper to deepmine/meta-ad-library | $3,400 | **$100** | $39,600 |
| curious_coder/linkedin-jobs-scraper to deepmine/linkedin-jobs-search | $1,000 | **$49** | $11,412 |
| streamers/youtube-scraper to deepmine/youtube-scraper | $2,400 | **$190** | $26,520 |

## Switch in 30 seconds (code you already run)

Python:

```diff
 client = ApifyClient(os.environ["APIFY_TOKEN"])
-run = client.actor("clockworks/tiktok-scraper").call(run_input=run_input)
+run = client.actor("deepmine/tiktok-scraper").call(run_input=run_input)
```

REST API, n8n HTTP Request, Make or Zapier: change the Actor ID in the URL, and add `maxTotalChargeUsd` for a hard spending cap.

```bash
curl -X POST "https://api.apify.com/v2/acts/deepmine~tiktok-scraper/runs?maxTotalChargeUsd=1" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" -d @input.json
```

Input names that keep working, output names that carry over, and what each Actor does not do are in [docs/migrate-from-incumbents.md](docs/migrate-from-incumbents.md). It covers TikTok, Google Maps, Facebook, YouTube and Instagram.

Full switch guides with same-plan price tables (Free, Starter, Scale and Business) for Google Maps, Meta Ads, LinkedIn and Indeed jobs, TikTok, Instagram, Reddit and YouTube are in [apify-drop-in-migrator/switch-guides](https://github.com/DeepMine-Research/apify-drop-in-migrator/tree/main/switch-guides).

## Set up a workflow in 5 minutes

1. In n8n, open **Workflows**, choose **Import from File** and pick a file from [`n8n/`](n8n/).
2. Open the **Settings** node and paste the input JSON you already use. `maxChargeUsd` is the hard spending cap for each run.
3. Create an n8n **HTTP Bearer Auth** credential with your Apify API token (Apify Console, Settings, API and Integrations). Select it on **Start Actor Run**, **Get Run Status** and **Read Dataset**.
4. Connect your own Google Sheets, Airtable or Slack credentials and replace each `REPLACE_WITH_...` value. Each sheet or table needs a header row (or fields) with the column names the workflow writes. The overview note lists them.
5. Click **Execute workflow** once to test, then activate it.

Each file also carries these steps in a yellow overview note on the canvas, with a short note over each section of the workflow.

## The thirteen workflows

| File | Runs | What it does | Spend cap per run |
|---|---|---|---:|
| [tiktok-clockworks-dropin-monitor.json](n8n/tiktok-clockworks-dropin-monitor.json) | Every 6 hours | Takes your clockworks/tiktok-scraper input as-is, upserts videos posted since yesterday into Sheets by `video_id`, and sends new videos above a play threshold to Slack once. Reads clockworks output keys or the Actor's own names. | $0.50 |
| [google-maps-lead-enrichment-crm.json](n8n/google-maps-lead-enrichment-crm.json) | Mondays | Takes Compass input names, keeps places with a public email or phone from their own website, upserts them into Sheets by `place_id`. An optional CRM webhook (HubSpot, Clay, Zapier, Make or your own) ships disabled and sends each new lead once. | $0.50 |
| [facebook-posts-competitor-monitor.json](n8n/facebook-posts-competitor-monitor.json) | Daily | Reads the last 2 days of posts from the pages you list, upserts them into Sheets by `post_id`, and sends breakout posts (engagement at least 2x the page's median) to Slack once. | $0.50 |
| [youtube-comments-brand-sentiment.json](n8n/youtube-comments-brand-sentiment.json) | Daily | Reads the last 7 days of comments on your videos, scores each one with a built-in word list (no AI key needed), upserts them into Sheets by `comment_id`, and alerts Slack when negative comments pass your threshold. | $0.25 |
| [reddit-brand-alert-monitor.json](n8n/reddit-brand-alert-monitor.json) | Every 2 hours | Searches posts and comments from the last day for your brand phrase, upserts matches into Sheets by `reddit_id`, and sends new ones to Slack grouped as needs reply, lead or mention. | $0.25, two runs |
| [meta-ads-competitor-ad-alerts.json](n8n/meta-ads-competitor-ad-alerts.json) | Daily | Checks the Meta Ad Library for new ads from the brands you watch, upserts each ad into Sheets by `ad_id` with its text, button, landing page and days running, and posts one Slack digest per day. Ads running 30 days or more are marked proven. | $0.25 |
| [linkedin-jobs-hiring-feed-airtable.json](n8n/linkedin-jobs-hiring-feed-airtable.json) | Weekdays | Collects LinkedIn jobs from the last 24 hours, upserts them into Airtable by `job_id` with pay, seniority, applicants and the hiring contact, and sends Slack the new jobs that name a hiring contact. | $0.25 |
| [youtube-transcripts-ai-research.json](n8n/youtube-transcripts-ai-research.json) | Mondays | Finds the week's most viewed videos for your topics and upserts each one with its plain-text transcript into Sheets by `video_id`. An optional webhook to your AI tool or vector store ships disabled. | $0.25 |
| [tiktok-viral-creator-discovery.json](n8n/tiktok-viral-creator-discovery.json) | Daily | Searches TikTok for your keywords, upserts this week's high-view videos into a Videos tab and a creator list (followers, engagement, bio link, public business email) into a Creators tab, and sends new viral videos to Slack once. | $0.25 |
| [instagram-reels-viral-keyword-tracker.json](n8n/instagram-reels-viral-keyword-tracker.json) | Daily | Searches Reels for your keywords, upserts the last 7 days' most viewed reels into Sheets by `reel_id` with growth since the last run, and sends breakout reels to Slack once. | $0.25 |
| [instagram-influencer-profile-enrichment.json](n8n/instagram-influencer-profile-enrichment.json) | Mondays | Reads usernames from your sheet and writes back followers, engagement rate, average likes and reel views, posting rate, category, public email and phone, plus a shortlist flag. An optional CRM webhook ships disabled. | $0.25 |
| [linkedin-profile-b2b-enrichment.json](n8n/linkedin-profile-b2b-enrichment.json) | Mondays | Reads LinkedIn profile links from your Leads sheet and writes back name, headline, job title, company, seniority, location, followers and top skills. Rows enriched in the last 30 days are skipped. An optional CRM webhook ships disabled. | $0.50 |
| [google-serp-rank-monitor.json](n8n/google-serp-rank-monitor.json) | Daily | Searches Google for your keywords, upserts the best organic position of each tracked domain into a rank history sheet, and sends rank moves, new entries and drop-outs to Slack. | $0.25 |

**Built the same way, all thirteen:**

- Standard HTTP Request, Code, Google Sheets, Airtable and Slack nodes, so they import on current n8n versions with no community nodes.
- The run is polled until it finishes. A timed-out run still hands over the rows it saved; a failed or aborted run stops the workflow with a link to its Apify log.
- Runs use 512 MB, and every Apify call sets `maxTotalChargeUsd`.
- Alerts go out once per item. Only-new tracking uses n8n workflow static data, which n8n saves on active runs, not on manual test runs.

## Make.com blueprints

Prefer Make? [`make-blueprints/`](make-blueprints/README.md) has ten scenarios, each with a setup guide:

| Blueprint | Actor | What it does | Spend cap per run |
|---|---|---|---:|
| [Google Maps B2B leads to Sheets](make-blueprints/make_google_maps_b2b_leads_to_sheets.json) ([setup](make-blueprints/SETUP_google_maps_b2b_leads_to_sheets.md)) | deepmine/google-maps-scraper | One Google Sheets row per business with a website and an email or a phone | $0.50 |
| [Meta Ads competitor spy to Slack](make-blueprints/make_meta_ads_competitor_spy_to_slack.json) ([setup](make-blueprints/SETUP_meta_ads_competitor_spy_to_slack.md)) | deepmine/meta-ad-library | Daily Slack digest of new ads from the competitors you list | $0.25 |
| [Daily remote jobs feed to Airtable](make-blueprints/make_daily_remote_jobs_feed_to_airtable.json) ([setup](make-blueprints/SETUP_daily_remote_jobs_feed_to_airtable.md)) | deepmine/linkedin-jobs-search and deepmine/indeed-jobs | Remote jobs from the last 24 hours on LinkedIn and Indeed, one Airtable record per job | $0.25 per Actor call |
| [Reddit buying-intent leads to Slack](make-blueprints/make_reddit_buying_intent_leads_to_slack.json) ([setup](make-blueprints/SETUP_reddit_buying_intent_leads_to_slack.md)) | deepmine/reddit-scraper | Hourly Slack digest of new posts the Actor labels high or medium lead intent | $0.25 |
| [YouTube videos with transcripts to Sheets](make-blueprints/make_youtube_transcripts_to_sheets.json) ([setup](make-blueprints/SETUP_youtube_transcripts_to_sheets.md)) | deepmine/youtube-scraper | One row per video with its full plain-text transcript | $0.25 |
| [TikTok creator discovery to Sheets](make-blueprints/make_tiktok_creator_discovery_to_sheets.json) ([setup](make-blueprints/SETUP_tiktok_creator_discovery_to_sheets.md)) | deepmine/tiktok-search-api | One row per creator with followers, public business email, bio link and best video | $0.25 |
| [Instagram Reels viral tracker to Slack](make-blueprints/make_instagram_reels_viral_tracker_to_slack.json) ([setup](make-blueprints/SETUP_instagram_reels_viral_tracker_to_slack.md)) | deepmine/instagram-reels-search | Daily Slack digest of new high-play reels for your keyword | $0.25 |
| [Instagram profile enrichment to Sheets](make-blueprints/make_instagram_profile_enrichment_to_sheets.json) ([setup](make-blueprints/SETUP_instagram_profile_enrichment_to_sheets.md)) | deepmine/instagram-profile-scraper | One row per profile with followers, engagement, reel views and contacts | $0.25 |
| [LinkedIn profile enrichment to Sheets](make-blueprints/make_linkedin_profile_enrichment_to_sheets.json) ([setup](make-blueprints/SETUP_linkedin_profile_enrichment_to_sheets.md)) | deepmine/linkedin-profile-scraper | One row per profile with name, headline, job title, company and seniority, no login | $0.50 |
| [Google rank tracker to Sheets](make-blueprints/make_google_serp_rank_tracker_to_sheets.json) ([setup](make-blueprints/SETUP_google_serp_rank_tracker_to_sheets.md)) | deepmine/google-search-scraper | One row per day for each organic result on your domain | $0.25 |

They use Make's standard HTTP module with your Apify API token, run at 512 MB and cap every Apify call with `maxTotalChargeUsd`. They are checked offline by the tests below but have not been import-tested in a Make account yet, so tell us in an issue if one does not import cleanly.

## Use the same Actors from an AI assistant

[docs/mcp-quickstart.md](docs/mcp-quickstart.md) has one Apify MCP URL for Claude, Cursor and the OpenAI Responses API, a short instruction block for your assistant, and ready tool calls for Google Maps, TikTok, Instagram, YouTube, YouTube comments, Facebook and Reddit.

## Check the files yourself

```bash
python3 -m unittest discover -s tests -v
node scripts/check-code-nodes.mjs
```

The tests confirm each n8n workflow is valid JSON, imports inactive, holds no tokens or credential IDs, connects only to nodes that exist, and caps spend on every Apify call. For the Make blueprints they check valid JSON, unique module IDs, references only to modules that exist, no stored connections or IDs, and a spend cap on every Apify call. The script compiles every n8n Code node.

## FAQ

**Do I need a TikTok, Google, Facebook, Instagram, LinkedIn, YouTube or Reddit login?** No. These Actors read public data only. You only need an Apify account.

**Will my downstream steps break?** Usually not. TikTok rows carry the clockworks output keys when your input uses clockworks names (set `outputFormat: "clockworks"` on deepmine/tiktok-search-api). Facebook rows follow the apify/facebook-posts-scraper shape when you set `apifyCompatible: true`. Google Maps rows keep the common Compass column names. Run one small test with the same input and compare the columns you read before you switch production.

**What if prices change?** The numbers here are list prices checked December 13, 2026 (UTC). Each Actor's Pricing tab on Apify Store has the current rates.

**Found a problem?** Open an issue in this repository.

## License

[MIT](LICENSE)
