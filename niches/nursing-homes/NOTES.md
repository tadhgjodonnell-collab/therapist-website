# Nursing homes

## Files here

| file | what it is |
|---|---|
| `leads.csv` | 31 independent nursing homes in Leinster with contact details, problems found and status. Open in Google Sheets or Excel. |
| `audit-report.md` | The "what's wrong with your website" findings for each home. Copy a home's lines into its email. |
| `outreach/email-drafts.md` | The first email, with three filled in examples. |
| `outreach/whatsapp-and-phone-scripts.md` | Phone opener and answers to common questions and objections. |
| `tools/build_leads.py` | Rebuilds the CSV and report. Run `python3 niches/nursing-homes/tools/build_leads.py`. |

## Where the list came from

The Nursing Homes Ireland member directory (nhi.ie, "Find a nursing home") for Wicklow, Wexford, Kildare, Carlow, Laois, Kilkenny, Meath, Offaly and the first page of Dublin. 70 homes in total. I removed every home owned by a chain, leaving 31 independents. Dublin has more pages to add later.

Phone numbers marked in the CSV mostly come from an older HSE list, so confirm them on the home's Google listing before you ring.

## Who to talk to

* **The owner or registered provider.** Often a family. Their name is usually on the HIQA inspection report (hiqa.ie, Find a centre).
* **The Person in Charge (PIC)** or Director of Nursing. Runs the home day to day, feels the recruitment pain, will pass you to the owner.

Ring the main number and ask "who looks after the website?" It is usually one of these two.

## What they actually need (in their words, not ours)

1. **Families trust us before they visit.** A warm, clear site with real photos, the types of care offered (long stay, respite, convalescence, dementia), how Fair Deal works, a link to the latest HIQA report, and an easy way to book a visit.
2. **Staff.** A careers page with current vacancies and a simple application form. This is often the most urgent pain.
3. **Found on Google and in AI answers** when a family searches "nursing home near Gorey" or asks ChatGPT "good nursing homes in Kildare". Needs a correct Google Business Profile, clear pages, local details and genuine reviews.
4. **Easy to keep updated** without ringing a developer every time.

## The offer (keep it simple)

**Nursing Home Website Rebuild**

* 6 to 8 pages: Home, Care we offer, Life at the home (activities, food, garden), Fees and Fair Deal, Quality and HIQA, Careers, Visit and contact.
* Fast on phones, secure (https), set up properly for Google (titles, descriptions, local business details).
* Google Business Profile checked and corrected.
* Live in about 3 weeks once you have their photos and text.

**Monthly care plan** (this is where the steady income is)

* Vacancy updates on the careers page, small text and photo changes, security and backups, monthly Google Business Profile post, a simple way to invite families to leave a genuine Google review (never fake, never paid).

### Suggested prices (for you only; never put prices in outreach)

* Rebuild: €2,500 to €4,000 depending on pages and photos. First one or two at a founding client rate in exchange for a real testimonial and permission to show it.
* Care plan: €95 to €150 a month.
* Payment: 50% to start, 50% on launch. You already offer payment plans and clients like that.

## Rules for this niche

* Never claim rankings or results. Say what you will do, not what Google will do.
* Never invent anything on their site: fees, HIQA results, staff names, reviews. Ask, or leave it out.
* Only real testimonials, with permission.
* Everyone who says "no thanks" or "remove me" goes on the do not contact list in `leads.csv` (status column) and is never emailed again.
* Before any email is sent, I check Gmail, the Resend sent history and the Resend suppression list for any earlier contact with that address. If there was one, I tell you instead of sending.
