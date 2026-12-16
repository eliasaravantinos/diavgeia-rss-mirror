# Diavgeia public RSS mirror (7 latest decisions)

Source: https://et.diavgeia.gov.gr/f/50202/rss

## Setup
1. Obtain authorization to publish this public-data mirror using GitHub infrastructure.
2. Create a **public** GitHub repository named `diavgeia-rss-mirror` with default branch `main`.
3. Upload `update_feed.py` and `.github/workflows/rss.yml`, preserving paths. GitHub's web upload may not preserve hidden folder paths easily; use **Add file > Create new file** and type `.github/workflows/rss.yml` as the filename.
4. In **Settings > Actions > General > Workflow permissions**, allow read and write permissions for GITHUB_TOKEN (subject to your organization's policies).
5. In **Actions > Update Diavgeia RSS > Run workflow**, run it manually. Inspect logs; verify `rss.xml` and `status.txt` were committed. If Diavgeia blocks GitHub too, no feed will be generated; do not point Feedzy to it.
6. In **Settings > Pages**, choose **Deploy from a branch**, branch `main`, folder `/ (root)` and Save. Wait for publication.
7. Verify the public URL `https://YOUR-USERNAME.github.io/diavgeia-rss-mirror/rss.xml` shows 7 decisions, and **test this URL in Feedzy > New Feed** before replacing the old shortcode.
8. If it works, use `[feedzy-rss feeds="https://YOUR-USERNAME.github.io/diavgeia-rss-mirror/rss.xml" max="7" feed_title="no" summary="yes" refresh="15" thumb="no"]` (replace YOUR-USERNAME).

## Operational notes
- Scheduled runs aim for every 15 minutes but GitHub does not guarantee timing; the Feedzy cache can add delay.
- The source RSS must remain reachable from GitHub-hosted runners. No bypass of firewall or access controls is attempted.
- On fetch failure the script retains the last known good RSS. Check `status.txt` and workflow history for stale data.
- A public GitHub repo publishes the feed and its update history; only public decisions should be included. Avoid credentials or private data.
- Scheduled workflows in inactive public repositories can be disabled by GitHub; monitor them.
- If publishing public administrative data through GitHub is not approved, do not deploy this solution.
