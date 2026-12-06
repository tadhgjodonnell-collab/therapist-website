# therapistswebsites.com

Vercel project: **therapists-websites** (team tadg1). Domains: therapistswebsites.com, www.therapistswebsites.com.

## What is in this folder

`public/` is a **reference copy** of the live site taken on 6 December 2026 (homepage HTML, robots.txt, sitemap.xml). The homepage HTML was captured from the live page, so it may differ slightly from your original file. Before we edit and redeploy, I will fetch the exact deployed source from Vercel first.

## Things to fix on the live site (found 6 Dec 2026)

1. **Urgent:** the testimonials section shows a placeholder card: "Waiting for testimonial, Nora Tiernan". Remove it, or replace it once Nora sends her words.
2. Title has no location. Suggested: `Websites for Therapists in Ireland | Tadhg O'Donnell, Greystones`.
3. Schema has no town or phone. Add Greystones, Co. Wicklow and a phone number.
4. Only one page. Later: an FAQ section and a page for care providers.

## How we deploy safely (every time)

The earlier outage happened because the files were in the wrong place. Vercel serves the files exactly as uploaded: `index.html` must be at the **top level** of the upload, not inside a folder such as `public/` or `src/`.

1. I upload the changed site as a **preview** deployment (not live). You get a preview link.
2. I check the preview: page loads, `index.html` at the top level, robots.txt and sitemap.xml load, images load.
3. You look at the preview and say **yes**.
4. I promote it to production (live).
5. I immediately check therapistswebsites.com loads correctly with the change.
6. If anything is wrong, I roll back to the previous production deployment straight away.

The last known good production deployment on 6 Dec 2026: `dpl_51yHWPaZGB9mPNLHFF8eJXxiS9mH`.

## Vercel command line

Installed (version 68.6.0). I can already deploy through the connected Vercel account without it. To use the command line itself it needs a Vercel access token, which you can add later through the secure credential form if you want it. It is not needed for anything above.
