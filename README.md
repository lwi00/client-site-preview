# Client site preview

The preview of a website redesign for a client, here a restaurant called
Chez Margaux (fictional). The client opens a private link, browses the new
site, and leaves a comment on any page. The agency reads every comment on
`feedback.html`.

## Deploy with Nerdit

Connect [Nerdit](https://nerdit.ai) to your coding agent, then ask:

> Deploy https://github.com/lwi00/client-site-preview with its database
> and share it with margaux@example.com only.

Your agent creates the Postgres database, deploys the site, and invites your
client. They sign in with Google; nobody else can open it.

## What is in the repo

| File | Role |
|---|---|
| `nerdit.toml` | What Nerdit runs: the app and a Postgres database |
| `site/` | The new site: three pages, one stylesheet |
| `site/feedback.js` | The comment bar at the bottom of every page |
| `main.py` | Serves the site and stores the comments |
| `migrate.py` | Creates the comments table before each release |

## Make it yours

Replace the pages in `site/`, keep `feedback.js`, push, and ask your agent to
redeploy.
