# Connected tools (checked 6 December 2026)

| Tool | Status | Used for |
|---|---|---|
| GitHub | Working | This project, branch `claude/web-design-growth-strategy-o157p9` |
| Vercel | Working (connector) | Your site and previews. Command line installed, needs a token only if we want it |
| Firecrawl | Working | Finding businesses and reading their websites |
| Gmail | Working, connected as tadhgodonnellweb@gmail.com | Checking past contact, sending approved emails |
| Ubersuggest | Working | Mobile speed tests, keywords |
| Google Calendar | Available | Booking calls |
| Resend | Working. 5 verified sending domains | All outreach. Replies go to tadhgodonnellweb@gmail.com |
| PageSpeed Insights | Direct access blocked without an API key, so speed tests run through Ubersuggest. You can also use pagespeed.web.dev in your browser |
| Google Search Console | The Search Console plugin failed to connect in this session | Use search.google.com/search-console in your browser for now |
| Google Business Profile | No connector | Manage at business.google.com; I can walk you through it |

## Reply guard (added 6 Dec 2026)

Rule: anyone who replies to an outreach email, in any way, goes on the Resend suppression list. Resend then refuses every scheduled follow up to them, so it does not rely on cancelling emails one by one (about half of those cancels used to fail silently).

* Runs as STEP 0 of the daily scheduled task "Therapist outreach - follow-up & reply monitoring" at 08:51 Dublin, before the 10:00 follow ups go out.
* Looks back 3 days, so one missed run is caught by the next.
* Covers Irish and UK outreach.
* Checks every block worked and sends a push notification if any address could not be blocked.
* Suppression only stops automated Resend mail. Tadhg still replies to people from Gmail as normal. To email someone through Resend again later, remove them from the suppression list first.
