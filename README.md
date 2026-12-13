# Apify n8n Drop-In Templates

Five ready-to-import n8n workflows, three Make.com blueprints and two switch guides that move TikTok, Google Maps, Facebook, YouTube comments, Reddit, Meta Ads and job feed monitoring onto `deepmine/*` Actors on Apify. Keep your Apify account, your token and the input JSON you already use. On the same Apify plan, the list price per result is **4x to 89x lower** than the Actors these workflows replace.

- **30-second switch in code:** change one Actor ID. The field names of the Actor you use today keep working.
- **5-minute setup in n8n or Make:** import a JSON file, paste your input, pick your credentials, activate.
- **Safe by default:** every workflow imports inactive, holds no tokens, and caps each run's spend.

## What you save

List prices per 1,000 results on Apify Store, checked December 13, 2026. Your Apify plan sets the tier.

| Workflow | Actor you use today, Free / Business | Drop-in Actor, Free / Business | Lower by, Free / Business |
|---|---|---|---:|
| [TikTok monitor](n8n/tiktok-clockworks-dropin-monitor.json) | clockworks/tiktok-scraper: $3.70 / $1.70, plus $1.30 / $0.60 for each date or popularity filter | [deepmine/tiktok-scraper](https://apify.com/deepmine/tiktok-scraper): **$0.25 / $0.19**, filters included | **15x / 9x** before filter add-ons |
| [Google Maps leads](n8n/google-maps-lead-enrichment-crm.json) | compass/crawler-google-places with place details and company contacts: $8.00 / $3.60 | [deepmine/google-maps-scraper](https://apify.com/deepmine/google-maps-scraper): **$0.07 / $0.05**, details and website contacts included | **114x / 72x** |
| [Facebook posts monitor](n8n/facebook-posts-competitor-monitor.json) | apify/facebook-posts-scraper: $5.00 / $2.00, plus $2.00 / $0.60 for the date filter | [deepmine/facebook-posts-scraper](https://apify.com/deepmine/facebook-posts-scraper): **$0.89 / $0.49**, date filter included | **5.6x / 4.1x** before the date filter |
| [YouTube comment sentiment](n8n/youtube-comments-brand-sentiment.json) | streamers/youtube-comments-scraper: $2.00 / $0.90 | [deepmine/youtube-comments-scraper](https://apify.com/deepmine/youtube-comments-scraper): **$0.12 / $0.06** | **16.7x / 15x** |
| [Reddit brand alerts](n8n/reddit-brand-alert-monitor.json) | Any Reddit Actor | [deepmine/reddit-scraper](https://apify.com/deepmine/reddit-scraper): **$0.07 / $0.05**, sentiment and lead-intent labels included | Check your current bill |

None of the drop-in Actors charge a start fee. Start fees on the other Actors are left out of every number above.

**At 1,000,000 results a month on the Business tier:**

| Switch | Today | After | Saved per year |
|---|---:|---:|---:|
| clockworks/tiktok-scraper to deepmine/tiktok-scraper | $1,700 | **$190** | $18,120 |
| compass/crawler-google-places (details and contacts) to deepmine/google-maps-scraper | $3,600 | **$50** | $42,600 |
| apify/facebook-posts-scraper to deepmine/facebook-posts-scraper | $2,000 | **$490** | $18,120 |
| streamers/youtube-comments-scraper to deepmine/youtube-comments-scraper | $900 | **$60** | $10,080 |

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
4. Connect your own Google Sheets credential (and Slack, on the four workflows that alert there) and replace each `REPLACE_WITH_...` value. Each sheet needs a header row with the column names the workflow writes.
5. Click **Execute workflow** once to test, then activate it.

Each file also carries these steps in a yellow overview note on the canvas, with a short note over each section of the workflow.

## The five workflows

| File | Runs | What it does | Spend cap per run |
|---|---|---|---:|
| [tiktok-clockworks-dropin-monitor.json](n8n/tiktok-clockworks-dropin-monitor.json) | Every 6 hours | Takes your clockworks/tiktok-scraper input as-is, upserts videos posted since yesterday into Sheets by `video_id`, and sends new videos above a play threshold to Slack once. Reads clockworks output keys or the Actor's own names. | $0.50 |
| [google-maps-lead-enrichment-crm.json](n8n/google-maps-lead-enrichment-crm.json) | Mondays | Takes Compass input names, keeps places with a public email or phone from their own website, upserts them into Sheets by `place_id`. An optional CRM webhook (HubSpot, Clay, Zapier, Make or your own) ships disabled and sends each new lead once. | $0.50 |
| [facebook-posts-competitor-monitor.json](n8n/facebook-posts-competitor-monitor.json) | Daily | Reads the last 2 days of posts from the pages you list, upserts them into Sheets by `post_id`, and sends breakout posts (engagement at least 2x the page's median) to Slack once. | $0.50 |
| [youtube-comments-brand-sentiment.json](n8n/youtube-comments-brand-sentiment.json) | Daily | Reads the last 7 days of comments on your videos, scores each one with a built-in word list (no AI key needed), upserts them into Sheets by `comment_id`, and alerts Slack when negative comments pass your threshold. | $0.25 |
| [reddit-brand-alert-monitor.json](n8n/reddit-brand-alert-monitor.json) | Every 2 hours | Searches posts and comments from the last day for your brand phrase, upserts matches into Sheets by `reddit_id`, and sends new ones to Slack grouped as needs reply, lead or mention. | $0.25, two runs |

**Built the same way, all five:**

- Standard HTTP Request, Code, Google Sheets and Slack nodes, so they import on current n8n versions with no community nodes.
- The run is polled until it finishes. A timed-out run still hands over the rows it saved; a failed or aborted run stops the workflow with a link to its Apify log.
- Runs use 512 MB, and every Apify call sets `maxTotalChargeUsd`.
- Alerts go out once per item. Only-new tracking uses n8n workflow static data, which n8n saves on active runs, not on manual test runs.

## Make.com blueprints

Prefer Make? [`make-blueprints/`](make-blueprints/README.md) has three scenarios, each with a setup guide:

| Blueprint | Actor | What it does | Spend cap per run |
|---|---|---|---:|
| [Google Maps B2B leads to Sheets](make-blueprints/make_google_maps_b2b_leads_to_sheets.json) ([setup](make-blueprints/SETUP_google_maps_b2b_leads_to_sheets.md)) | deepmine/google-maps-scraper | One Google Sheets row per business with a website and an email or a phone | $0.50 |
| [Meta Ads competitor spy to Slack](make-blueprints/make_meta_ads_competitor_spy_to_slack.json) ([setup](make-blueprints/SETUP_meta_ads_competitor_spy_to_slack.md)) | deepmine/meta-ad-library | Daily Slack digest of new ads from the competitors you list | $0.25 |
| [Daily remote jobs feed to Airtable](make-blueprints/make_daily_remote_jobs_feed_to_airtable.json) ([setup](make-blueprints/SETUP_daily_remote_jobs_feed_to_airtable.md)) | deepmine/linkedin-jobs-search and deepmine/indeed-jobs | Remote jobs from the last 24 hours on LinkedIn and Indeed, one Airtable record per job | $0.25 per Actor call |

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

**Do I need a TikTok, Google, Facebook, YouTube or Reddit login?** No. These Actors read public data only. You only need an Apify account.

**Will my downstream steps break?** Usually not. TikTok rows carry the clockworks output keys when your input uses clockworks names. Facebook rows follow the apify/facebook-posts-scraper shape when you set `apifyCompatible: true`. Google Maps rows keep the common Compass column names. Run one small test with the same input and compare the columns you read before you switch production.

**What if prices change?** The numbers here are list prices checked December 13, 2026. Each Actor's Pricing tab on Apify Store has the current rates.

**Found a problem?** Open an issue in this repository.

## License

[MIT](LICENSE)
