# Social and Maps Data in Your AI Assistant: Apify MCP Quickstart

Give Claude, Cursor or an OpenAI agent live public data from Google Maps, TikTok, Instagram, YouTube, Facebook and Reddit. One MCP URL, seven Actors, pay per result, no platform logins.

Prices below are list prices per 1,000 results as of December 13, 2026. Your Apify plan sets your tier. Check each Actor's Pricing tab for current rates.

| Platform | Actor | Best for | Free / Business per 1,000 |
|---|---|---|---|
| Google Maps | [deepmine/google-maps-scraper](https://apify.com/deepmine/google-maps-scraper) | Local leads with website emails, phones and socials | $0.07 / $0.05 places, contacts and details included |
| TikTok | [deepmine/tiktok-scraper](https://apify.com/deepmine/tiktok-scraper) | Profiles, hashtags, searches and video links | $0.25 / $0.19 videos |
| Instagram | [deepmine/instagram-scraper](https://apify.com/deepmine/instagram-scraper) | Posts, reels and comments from profiles, hashtags and links | $0.14 / $0.09 results |
| YouTube | [deepmine/youtube-scraper](https://apify.com/deepmine/youtube-scraper) | Channels, searches, playlists, subtitles | $0.25 / $0.19 videos |
| YouTube comments | [deepmine/youtube-comments-scraper](https://apify.com/deepmine/youtube-comments-scraper) | Comments with reply threads and ISO dates (estimated from the age YouTube shows) | $0.12 / $0.06 comments |
| Facebook | [deepmine/facebook-posts-scraper](https://apify.com/deepmine/facebook-posts-scraper) | Page and profile posts, keyword search, free transcripts | $0.89 / $0.49 posts |
| Reddit | [deepmine/reddit-scraper](https://apify.com/deepmine/reddit-scraper) | Search, subreddits, users, comments, sentiment labels | $0.07 / $0.05 results |

None of these Actors charge a start fee, and every date filter they offer costs nothing extra.

## 1. Connect

Use this server URL. It loads the Apify discovery and run tools plus the seven Actors above as tools:

```text
https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,deepmine/google-maps-scraper,deepmine/tiktok-scraper,deepmine/instagram-scraper,deepmine/youtube-scraper,deepmine/youtube-comments-scraper,deepmine/facebook-posts-scraper,deepmine/reddit-scraper
```

**Claude (desktop app or claude.ai):** open Settings, then Connectors, add a custom connector, paste the URL and sign in to Apify. On a setup that only reads a config file, use the `mcp-remote` bridge:

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,deepmine/google-maps-scraper,deepmine/tiktok-scraper,deepmine/instagram-scraper,deepmine/youtube-scraper,deepmine/youtube-comments-scraper,deepmine/facebook-posts-scraper,deepmine/reddit-scraper"]
    }
  }
}
```

**Claude Code:**

```bash
claude mcp add --transport http apify "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,deepmine/google-maps-scraper,deepmine/tiktok-scraper,deepmine/instagram-scraper,deepmine/youtube-scraper,deepmine/youtube-comments-scraper,deepmine/facebook-posts-scraper,deepmine/reddit-scraper"
```

Then run `/mcp` inside Claude Code and sign in to Apify.

**Cursor** (`~/.cursor/mcp.json` or `.cursor/mcp.json` in a project):

```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,deepmine/google-maps-scraper,deepmine/tiktok-scraper,deepmine/instagram-scraper,deepmine/youtube-scraper,deepmine/youtube-comments-scraper,deepmine/facebook-posts-scraper,deepmine/reddit-scraper"
    }
  }
}
```

Cursor opens the Apify sign-in the first time it connects. If you prefer a token, add `"headers": {"Authorization": "Bearer <YOUR_APIFY_TOKEN>"}` and keep that file out of version control.

**OpenAI Responses API (Python):**

```python
import os
from openai import OpenAI

client = OpenAI()
APIFY_MCP = "https://mcp.apify.com/?tools=search-actors,fetch-actor-details,call-actor,get-actor-run,get-dataset-items,deepmine/google-maps-scraper,deepmine/tiktok-scraper,deepmine/instagram-scraper,deepmine/youtube-scraper,deepmine/youtube-comments-scraper,deepmine/facebook-posts-scraper,deepmine/reddit-scraper"

response = client.responses.create(
    model="<YOUR_MODEL>",
    tools=[{
        "type": "mcp",
        "server_label": "apify",
        "server_url": APIFY_MCP,
        "headers": {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
        "require_approval": "always",
    }],
    input="Find 20 dentists in Austin, TX with a public email. Fetch the Actor details first, cap spend at $0.10, and cite each place's Maps URL.",
)
print(response.output_text)
```

Tool names can differ slightly between Apify MCP versions. Your client lists the exact names and the live input schema of each tool; follow those when they differ from this page.

## 2. Drop-in instructions for your assistant

Paste this into your system prompt, project instructions or `CLAUDE.md`:

```text
When you need public data from Google Maps, TikTok, Instagram, YouTube, Facebook or Reddit:
1. Pick the Actor from this list: deepmine/google-maps-scraper, deepmine/tiktok-scraper,
   deepmine/instagram-scraper, deepmine/youtube-scraper, deepmine/youtube-comments-scraper,
   deepmine/facebook-posts-scraper, deepmine/reddit-scraper.
2. Call fetch-actor-details for that Actor before the first run and use only input fields it lists.
3. Start small: 20 to 50 results per input. Always set a result limit in the input.
4. Set a spending cap in the run options (maxTotalChargeUsd, 0.10 unless I say otherwise).
   If the tool has no cap option, tell me the expected cost (results x price per 1,000) before running.
5. Read results with get-dataset-items. Request only the fields you need.
6. Cite the source URL from each row for every claim. Never invent rows or counts.
7. If a run ends early or an input returns nothing, say which input and why, from the run status.
```

## 3. Ready tool calls for each Actor

Each block is the argument object for `call-actor`. You can also call the Actor's own tool with only the `input` object. Field names are the Actors' real input names.

### Google Maps leads

Prompt: "Find 20 coffee shops in Austin, TX with a public email. Return name, email, phone, rating and Maps URL."

```json
{
  "actor": "deepmine/google-maps-scraper",
  "input": {
    "searchStringsArray": ["coffee shop"],
    "locationQuery": "Austin, TX, USA",
    "maxCrawledPlacesPerSearch": 20,
    "scrapeContacts": true,
    "scrapePlaceDetailPage": true,
    "maxReviews": 0
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `title`, `placeId`, `url`, `primaryEmail`, `emails`, `phone`, `website`, `totalScore`, `reviewsCount`, `address`. Compass input names (`searchStringsArray`, `locationQuery`, `maxCrawledPlacesPerSearch`) work unchanged. Add `"maxReviews": 5` to include the 5 newest reviews in each place row at no extra event charge.

### TikTok videos

Prompt: "Show the 20 most recent TikTok videos about street food and the latest 20 from @nasa, with plays and likes."

```json
{
  "actor": "deepmine/tiktok-scraper",
  "input": {
    "searchQueries": ["street food"],
    "profiles": ["nasa"],
    "resultsPerInput": 20,
    "sortOrder": "mostRecent"
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `url`, `creator`, `caption`, `plays`, `likes`, `shares`, `postedAt`, `country`. Use `postedAfter` (a date) to keep only newer videos and `minLikes` to drop small ones; both filters are free. If you send clockworks/tiktok-scraper input names, rows also carry that Actor's output names (`webVideoUrl`, `playCount`, `diggCount`, `authorMeta`).

### Instagram posts and reels

Prompt: "Get the last 20 posts from @natgeo with likes, comments, views and post URL."

```json
{
  "actor": "deepmine/instagram-scraper",
  "input": {
    "directUrls": ["https://www.instagram.com/natgeo/"],
    "resultsType": "posts",
    "resultsLimit": 20
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `url`, `shortCode`, `ownerUsername`, `caption`, `likesCount`, `commentsCount`, `videoViewCount`, `timestamp`. apify/instagram-scraper input names (`directUrls`, `resultsType`, `resultsLimit`, `onlyPostsNewerThan`, `search`, `searchType`) work unchanged. Set `resultsType` to `comments` for comments on post links.

### YouTube videos

Prompt: "List the 20 newest videos from @TED with views, likes, duration and publish date."

```json
{
  "actor": "deepmine/youtube-scraper",
  "input": {
    "startUrls": [{ "url": "https://www.youtube.com/@TED" }],
    "maxResults": 20,
    "maxResultsShorts": 0,
    "maxResultStreams": 0,
    "sortVideosBy": "NEWEST"
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `title`, `url`, `channelName`, `viewCount`, `likes`, `duration`, `date`. For a keyword, use `"searchQueries": ["n8n tutorial"]`. Add `"subtitlesMode": "ALWAYS_SUBTITLES"` for subtitles in each row, or `"outputFormat": "rag_markdown"` for rows ready to paste into a model.

### YouTube comments

Prompt: "Summarize the 100 newest comments on this video and quote the 3 most liked complaints with links."

```json
{
  "actor": "deepmine/youtube-comments-scraper",
  "input": {
    "startUrls": ["https://www.youtube.com/watch?v=JGwWNGJdvx8"],
    "maxComments": 100,
    "sortCommentsBy": "NEWEST_FIRST",
    "maxRepliesPerComment": 0
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `comment`, `author`, `voteCount`, `replyCount`, `publishedAt`, `commentUrl`, `hasCreatorHeart`. Use `oldestCommentDate` to keep only recent comments.

### Facebook page posts

Prompt: "What did Humans of New York post this month? Rank posts by likes plus comments plus shares."

```json
{
  "actor": "deepmine/facebook-posts-scraper",
  "input": {
    "startUrls": [{ "url": "https://www.facebook.com/humansofnewyork" }],
    "resultsLimit": 20,
    "onlyPostsNewerThan": "2026-12-01"
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `url`, `pageName`, `text`, `time`, `likes`, `comments`, `shares`, `viewsCount`. For keyword search, use `"searchQueries": ["electric bikes"]`. `captionText: true` adds video transcripts at no extra charge. Comments are optional at $0.24 per 1,000.

### Reddit search with sentiment

Prompt: "Find Reddit posts from this week asking for a CRM recommendation. Flag the ones with buying intent."

```json
{
  "actor": "deepmine/reddit-scraper",
  "input": {
    "searches": ["crm recommendation"],
    "searchType": "posts",
    "searchSort": "new",
    "searchTime": "week",
    "maxResults": 25,
    "includeSentiment": true,
    "includeLeadIntent": true
  },
  "callOptions": { "memory": 512, "timeout": 300, "maxTotalChargeUsd": 0.1 }
}
```

Fields to cite: `url`, `communityName`, `title`, `body`, `upVotes`, `commentsCount`, `createdAt`, `sentiment`, `leadIntent`. Set `searchType` to `comments` to search comment text, or use `subreddits` for subreddit feeds.

## 4. Reading results

When `call-actor` returns run details instead of rows, read the run's dataset:

```json
{ "datasetId": "<defaultDatasetId from the run>", "limit": 50, "fields": "url,title,likes" }
```

Ask for the fields you will use. Smaller reads keep the context short and the answer focused.

## 5. What a run costs

Cost is results times the price per 1,000. Examples on the Free tier:

- 50 Google Maps places with website contacts: 50 x $0.07 / 1,000 = $0.0035
- 500 TikTok videos: 500 x $0.25 / 1,000 = $0.125
- 1,000 YouTube comments: 1,000 x $0.12 / 1,000 = $0.12

Apify bills runs to the account you sign in with. A spending cap stops the run once it is reached and keeps the rows already saved.

## FAQ

**Do I need a TikTok, Instagram, Facebook, YouTube, Google or Reddit login?** No. These Actors read public data only.

**Can my assistant run them on a schedule?** Agents run on demand. For daily monitoring, save the input as an Apify task with a schedule, or use the n8n templates from the same kit.

**What happens if a profile is private or a link is gone?** Rows from your other inputs are kept. The run log names the input that returned nothing, so your assistant can tell you which one and why.
