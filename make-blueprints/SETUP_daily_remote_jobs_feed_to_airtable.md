# Make.com Setup: Daily Remote Jobs Feed (LinkedIn and Indeed) to Airtable

**Blueprint file:** `make_daily_remote_jobs_feed_to_airtable.json`
**Actors:** [deepmine/linkedin-jobs-search](https://apify.com/deepmine/linkedin-jobs-search) and [deepmine/indeed-jobs](https://apify.com/deepmine/indeed-jobs)
**What it does:** every morning, collects remote jobs posted in the last 24 hours for your job title on LinkedIn and Indeed, and adds one Airtable record per job with title, company, location, workplace, job type, salary, posted date, links and a description snippet. No LinkedIn or Indeed login.

## The scenario (8 modules)

| # | Module | What it does |
|---|---|---|
| 1 | Tools, Set multiple variables | Your settings: job title, LinkedIn location, Indeed country, jobs per site, spending cap |
| 2 | Router | Runs both job sites |
| 3 | HTTP, Make a request | LinkedIn: runs the Actor and waits for the jobs (up to 300 seconds) |
| 4 | Iterator | One bundle per LinkedIn job |
| 5 | Airtable, Create a Record | Adds the LinkedIn job |
| 6 | HTTP, Make a request | Indeed: runs the Actor and waits for the jobs |
| 7 | Iterator | One bundle per Indeed job |
| 8 | Airtable, Create a Record | Adds the Indeed job |

## Before you import

Create an Airtable table named **Jobs** with these fields (single line text is fine for all; URL and long text work too):

Job ID, Source, Title, Company, Location, Workplace, Job type, Salary, Posted, Job URL, Apply URL, Snippet

## Import and connect (about 7 minutes)

1. In Make, open **Scenarios**, then **Create a new scenario**.
2. Open the **...** menu at the bottom of the editor and choose **Import Blueprint**. Pick `make_daily_remote_jobs_feed_to_airtable.json` and save.
3. In modules 3 and 6, replace `REPLACE_WITH_YOUR_APIFY_API_TOKEN` in the `Authorization` header with your Apify API token (Apify Console, Settings, API and Integrations), keeping `Bearer ` in front.
4. In modules 5 and 8, add your Airtable connection, pick your base and the **Jobs** table. Check that each field shows the value listed in "Field map" below; re-pick any that came in blank.
5. Click **Run once**, then set the schedule to every day at the hour you want.

## Your settings (module 1)

| Variable | Default | Meaning |
|---|---|---|
| `keywords` | software engineer | Job title or skill, searched on both sites |
| `linkedinLocation` | United States | Country, state or city as LinkedIn spells it |
| `indeedCountry` | US | Which Indeed site: US, GB, CA, AU, IE, NZ, IN, SG, PH, MY, ZA, AE, DE, AT, CH, FR, BE, NL, ES, IT, PT, PL, SE, MX, BR, AR or JP |
| `maxJobsPerSource` | 50 | Most jobs per site per run |
| `maxChargeUsdPerRun` | 0.25 | The most one Actor run can cost |

The LinkedIn request asks for `postedWithin: past24Hours`, `workplaceTypes: ["Remote"]` and full job details. The Indeed request asks for `workplace: remote` and `postedWithin: past24Hours`. Edit the **Request content** of modules 3 and 6 to change them, for example `"workplaceTypes": ["Remote", "Hybrid"]` on LinkedIn or `"jobType": "fullTime"` on Indeed.

## Field map

| Airtable field | LinkedIn (module 4) | Indeed (module 7) |
|---|---|---|
| Job ID | `jobId` | `jobId` |
| Source | LinkedIn | Indeed |
| Title, Company, Location, Salary | `title`, `company`, `location`, `salary` | same names |
| Workplace | `workplaceType` | `workplace` |
| Job type | `employmentType` | `jobType` |
| Posted | `postedAt` | `postedAt` |
| Job URL, Apply URL | `jobUrl`, `applyUrl` (empty for Easy Apply jobs) | `jobUrl`, `applyUrl` |
| Snippet | `descriptionSnippet` | `descriptionSnippet` |

## Send to a webhook instead

Replace module 5 and module 8 with **HTTP, Make a request** (POST, JSON body) to your endpoint, and send the same fields. Your app receives one request per job.

## Cost and limits

<!-- price-sync: actor=deepmine/linkedin-jobs-search -->
- **LinkedIn:** $0.06 per 1,000 jobs on Free, $0.055 Starter, $0.052 Scale, $0.049 Business, with full job details and company details included (job details are on in this blueprint). No start fee.
- **Indeed:** $0.042 per 1,000 jobs on Free, $0.042 Starter, $0.037 Scale, $0.032 Business, no start fee.
- List prices, December 15, 2026. A default daily run (50 + 50 jobs) costs at most $0.0051 on Free and $0.0041 on Business, about $0.15 and $0.12 for 30 days.
- **Speed:** in our recent runs, 25 LinkedIn jobs took 14 to 22 seconds and 40 Indeed jobs about 18 seconds.
- **Make operations:** about 5 per run plus 1 per job, so up to about 105 a day at the defaults. Check your Make plan's monthly operations.
- **Duplicates:** a job can show up on both sites, and a job posted near the daily cut-off can come back the next day. Sort or group by Job URL in Airtable, or add Make's Data store check (keyed by Job ID) before each Airtable module.

## If something fails

- **HTTP 401:** token missing, or `Bearer ` removed.
- **HTTP 408:** a run needed more than 300 seconds. Lower `maxJobsPerSource`.
- **A module shows as unknown after import:** re-add it from the table above and copy the settings from this guide.

## Checked for this blueprint

- Every input key and value matches the live input forms of deepmine/linkedin-jobs-search (version 0.11.2) and deepmine/indeed-jobs (version 0.4.1).
- Every field mapped to Airtable appears in the Actors' live output rows.
- No tokens, base IDs, table IDs or connection IDs are stored in the file.
- The blueprint is checked offline for structure and module references by the tests in this repository. It has not been import-tested in a Make account yet. If a module shows as unknown after import, see "If something fails" above.
