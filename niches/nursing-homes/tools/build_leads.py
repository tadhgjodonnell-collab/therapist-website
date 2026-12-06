"""Builds leads.csv and audit-report.md for the nursing home niche.

Findings were gathered on 6 Dec 2026 with Firecrawl (page code) and
Ubersuggest PageSpeed (mobile). Re-run audits before quoting them if more
than a few weeks have passed: sites change.
"""
import csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# tier A = site missing or broken, B = clearly weak, C = decent, lower priority
# lcp = mobile Largest Contentful Paint in seconds (Google's "good" is 2.5s or less)
# The lead data lives in ../leads-data.json (kept out of git: the repo is public).
# Each entry: [tier, name, county, website, email, phone, mobile_lcp_seconds, [problems]]
L = json.load(open(os.path.join(ROOT, "leads-data.json")))

WEBMAIL = ("gmail.","eircom.","hotmail.","yahoo.","iol.ie")
rows = []
for tier,name,county,site,email,phone,lcp,probs in L:
    rows.append(dict(priority=tier,name=name,county=county,website=site,email=email,phone=phone,
        mobile_load_s="" if lcp is None else lcp,
        email_type="webmail: check CRO first" if any(w in email for w in WEBMAIL) else "company domain",
        problems=" | ".join(probs),contacted_before="no (Gmail checked 6 Dec 2026)",status="not contacted"))

with open(os.path.join(ROOT,"leads.csv"),"w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

titles = {"A":"Tier A: website missing or broken (contact first)","B":"Tier B: website clearly weak","C":"Tier C: decent site, smaller wins"}
out = ["# What's wrong with your website: nursing homes audit","",
 "Checked on 6 December 2026. Page code read with Firecrawl, mobile speed from Google PageSpeed (via Ubersuggest).",
 "Google counts a page as fast on a phone when its main image appears within 2.5 seconds.",
 "Re-check any site before you quote it to the owner, because sites change.",""]
for t in "ABC":
    out += [f"## {titles[t]}",""]
    for r,(tier,*_rest) in zip(rows,L):
        if tier!=t: continue
        out += [f"### {r['name']} ({r['county']})",f"Website: {r['website']}  ",f"Email: {r['email']} ({r['email_type']})"+(f"  \nPhone: {r['phone']}" if r['phone'] else ""),""]
        out += [f"* {p}" for p in r['problems'].split(" | ")] + [""]
open(os.path.join(ROOT,"audit-report.md"),"w").write("\n".join(out))
print(len(rows),"leads written")
