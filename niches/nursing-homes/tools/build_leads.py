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
L = [
 ("A","Gowran Abbey Nursing Home & Retirement Village","Kilkenny","gowranabbeynursinghome.com","info@gowranabbeynursinghome.ie","",None,
  ["Your old web address now shows a GAA betting odds website, not your nursing home",
   "The Nursing Homes Ireland directory still sends families to that address",
   "Families searching for you online may land on a gambling page"]),
 ("A","Elm Hall Nursing Home","Kildare","elmhallnursinghome.com","info@elmhall.ie","",None,
  ["Your website is not loading: visitors see a Wix page saying the domain is not connected to a site"]),
 ("A","Hillview Convalescence & Nursing Home","Carlow","hillviewnursinghome.ie","info@hillviewnursinghome.ie","",None,
  ["Your web address shows an 'Oops, this is not the site you are looking for' hosting error page"]),
 ("A","Mooncoin Residential Care Centre","Kilkenny","mooncoinrcc.ie","info@mooncoinrcc.ie","",None,
  ["Your web address shows a '403 Forbidden' error, so nothing about the home loads"]),
 ("A","Castlebridge Manor Nursing Home","Wexford","castlebridgenursinghome.ie","info@castlebridgenursinghome.ie","053 9159677",None,
  ["The site's security certificate is broken, so browsers show a warning instead of your home page"]),
 ("A","Curragh Lawn Nursing Home","Kildare","curraghlawn.ie","curraghlawn2@eircom.net","045 481880",None,
  ["The site is a holding page saying 'the new website is coming soon'",
   "It is not set up for phones (no mobile layout) and has no secure https",
   "It still lists a fax number, which tells families it has not been updated in years"]),
 ("A","Sacred Heart Nursing Home","Kilkenny","sacredheartnursinghome.ie","sacredheartnursinghome@gmail.com","",None,
  ["No website of your own: your web address forwards to your HIQA register page"]),
 ("A","Sancta Maria Nursing Home","Meath","(none)","manager@sanctamarianursinghome.ie","",None,
  ["No website: sanctamarianursinghome.ie does not exist even though it is your email address"]),
 ("A","St Colmcille's Nursing Home","Meath","(none)","manager@colmcillesnursinghome.com","",None,
  ["No website: colmcillesnursinghome.com does not exist even though it is your email address"]),
 ("A","Beech Park Nursing & Convalescent Centre","Kildare","(none listed)","beechpark02@eircom.net","",None,
  ["No website listed on the Nursing Homes Ireland directory (check Google before contacting)"]),
 ("A","Craddock House","Kildare","(none listed)","craddockhouse@eircom.net","",None,
  ["No website listed on the Nursing Homes Ireland directory (check Google before contacting)"]),
 ("A","Beechwood Nursing Home","Carlow","(none listed)","beechwoodnursinghome@gmail.com","",None,
  ["No website listed on the Nursing Homes Ireland directory (check Google before contacting)"]),
 ("B","Millbury Nursing Home","Meath","millbury.ie","info@millbury.ie","",9.0,
  ["The Google description is still the theme's demo text: 'Create a luxurious spa website with Avada & WordPress'",
   "No main heading for Google to read","12 of 15 images have no description for Google or screen readers",
   "Main image takes 9 seconds to appear on a phone"]),
 ("B","Knockeen Nursing Home","Wexford","knockeennursinghome.ie","info@knockeennursinghome.ie","053 9134600",12.3,
  ["The Google description is literally the word 'Description' and the keywords are 'Keywords'",
   "Copyright still says 2015 and the site loads without https ('Not secure' in Chrome)",
   "No main heading, very small 12px text, and 12 seconds to load on a phone"]),
 ("B","Aclare House Nursing Home","Dublin","aclarehouse.ie","breegemuldowney@hotmail.com","",2.9,
  ["The home page has no title at all, so Google and the browser tab show only the web address",
   "No Google description and no main heading","7 of 19 images have no description"]),
 ("B","Carthage Nursing Home","Offaly","carthagenursinghome.com","info@cnh.ie","",25.4,
  ["Main image takes over 25 seconds to appear on a phone","Page jumps around badly while loading (layout shift 0.38, good is under 0.1)",
   "Google description shows raw code ('&nbsp;')","None of the 10 images have descriptions, and no main heading"]),
 ("B","Ashford House Nursing Home","Dublin","ashfordhouse.ie","reception@ashfordhouse.ie","",16.9,
  ["Home page takes about 17 seconds to show its main image on a phone and 55 seconds to become usable",
   "Six competing main headings","Google description is just 'Ashford Nursing Home'","No tap to call phone link"]),
 ("B","Atlanta Nursing Home","Wicklow","atlantanursinghome.ie","atlantanursing@eircom.net","01 2860398",2.6,
  ["One of the headings on your home page reads 'An error occurred.'",
   "39 of 44 images have no description","No Google description","Takes about 22 seconds to become fully usable on a phone"]),
 ("B","Silvergrove Nursing Home","Meath","silvergrovenursinghome.ie","info@silvergrovenursinghome.ie","",19.5,
  ["Main image takes about 19 seconds to appear on a phone","Typo in the Google description ('hightly trained')",
   "10 of 11 images have no description","Copyright says 2020, no tap to call link"]),
 ("B","Kerlogue Nursing Home","Wexford","kerloguenursinghome.com","info@kerloguenursinghome.com","053 9170400",12.8,
  ["No main heading and no Google description","23 of 25 images have no description",
   "About 13 seconds to load on a phone and the page jumps while loading"]),
 ("B","Dargle Valley Nursing Home","Wicklow","darglevalleynh.ie","darglevalleynh@gmail.com","01 2861896",2.1,
  ["Loads without https, so Chrome marks it 'Not secure'","No Google description",
   "Eight separate main headings confuse Google about what the page is about","7 of 8 images have no description"]),
 ("B","Hazel Hall Nursing Home","Kildare","hazelhallnursinghome.ie","info@hazelhallnursinghome.ie","045 868662",8.0,
  ["The only main heading Google sees is 'Do You Need to Contact Us?'","None of the images have descriptions",
   "8 seconds to load on a phone, no tap to call link"]),
 ("B","Aisling House Nursing Home","Wicklow","aislinghouse.ie","info@aislinghouse.ie","0402 33843",12.3,
  ["Main image takes about 12 seconds to appear on a phone","Google description is empty",
   "8 of 11 images have no description, no tap to call link"]),
 ("B","Beechtree Nursing Home","Dublin","beechtree.ie","info@beechtree.ie","",9.9,
  ["The page title is cut off ('Beechtree Nursing Home |')","No Google description and no main heading",
   "About 10 seconds to load on a phone"]),
 ("B","Glenashling Nursing Home","Kildare","glenashling.ie","glenashling@iol.ie","",4.6,
  ["No main heading and no Google description","Page title places Celbridge in Dublin rather than Kildare",
   "Copyright says 2020 and the WordPress version is out of date"]),
 ("C","Carnew Nursing Home","Wicklow","carnewnh.ie","info@carnewnh.ie","0404 50796",14.9,
  ["Modern site but the main image takes about 15 seconds to appear on a phone","No HIQA or Fair Deal information on the home page"]),
 ("C","Altadore Retirement & Nursing Home","Dublin","altadorenursinghome.ie","admin@altadorenursinghome.ie","",9.2,
  ["Good basics, but about 9 seconds to load on a phone"]),
 ("C","Cherrygrove Nursing Home","Wexford","cherrygrovenursinghome.ie","info@cherrygrovenursinghome.ie","051 388060",3.8,
  ["Copyright says 2021","Page jumps while loading (layout shift 0.16)","No local business details for Google"]),
 ("C","Lawson House Nursing Home","Wexford","lawsonhousenursinghome.ie","info@lawsonhouse.ie","053 9233945",5.0,
  ["5 seconds to load on a phone","No tap to call link","No HIQA or Fair Deal information on the home page"]),
 ("C","Lourdesville Nursing Home","Kildare","lourdesvillenursinghome.ie","info@lourdesvillenursinghome.ie","045 521496",5.6,
  ["5.6 seconds to load on a phone","No HIQA, Fair Deal or careers information on the home page"]),
 ("C","Asgard Lodge Nursing Home","Wicklow","asgardlodge.com","asgardlodge@yahoo.ie","0402 32901",2.1,
  ["Fast, but no tap to call link, no local business details for Google, no careers page"]),
]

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
