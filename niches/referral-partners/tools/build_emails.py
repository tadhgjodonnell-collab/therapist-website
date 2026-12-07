"""Builds the referral partner emails (HTML + text) from email-drafts.md into ready.json."""
import html, json, re, urllib.parse, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
REPLY_TO = "tadhgodonnellweb@gmail.com"
md = (HERE / "email-drafts.md").read_text()
SEND = {"A1","A3","A4","A5","A6","A7","R1","R3","R4","R5","R7"}

def section(title):
    s = md.split("## " + title, 1)[1]
    s = s.split("\n## ", 1)[0]
    subject = re.search(r"\*\*Subject:\*\* (.+)", s).group(1).strip()
    quote = [l[2:] if l.startswith("> ") else "" for l in s.splitlines() if l.startswith(">")]
    blocks, cur = [], []
    for l in quote:
        if l.strip(): cur.append(l)
        elif cur: blocks.append(cur); cur = []
    if cur: blocks.append(cur)
    rows = re.findall(r"^\| ([AR]\d) \| (.+?) \| (\S+@\S+) \| (.+?) \| (.+?) \|$", s, re.M)
    return subject, blocks, rows

out = []
for title in ("Accountants", "Therapy room rentals"):
    subject, blocks, rows = section(title)
    for code, name, email, opening, source in rows:
        if code not in SEND: continue
        source = source.split(". **")[0].strip()
        paras = []
        for b in blocks:
            t = " ".join(b)
            if t.startswith("Hi ["): t = "Hi there,"
            elif t.startswith("[PERSONAL OPENING"): t = opening.strip()
            elif t.startswith("Just reply") or t.startswith("Many thanks") or t.startswith("I found your details"): continue
            paras.append(t.replace("**", ""))
        signoff = ["Many thanks,", "Tadhg O'Donnell", "therapistswebsites.com", "089 943 6158"]
        optout = 'I found your details on %s. If you would rather not hear from me again, just reply "no thanks" and I will not contact you again.' % source
        href = "mailto:%s?subject=%s" % (REPLY_TO, urllib.parse.quote("Re: " + subject))
        body = "".join('<p style="margin:0 0 14px">%s</p>' % html.escape(p) for p in paras)
        page = ('<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#222;max-width:560px">' + body
                + '<p style="margin:20px 0">Just reply to this email, or write to me at <a href="%s" style="color:#222">%s</a>.</p>' % (html.escape(href), REPLY_TO)
                + '<p style="margin:0">' + "<br>".join(html.escape(l) for l in signoff) + '</p>'
                + '<p style="margin:24px 0 0;font-size:12px;color:#666">' + html.escape(optout) + '</p></div>')
        text = "\n\n".join(paras) + "\n\nJust reply to this email, or write to me at " + REPLY_TO + ".\n\n" + "\n".join(signoff) + "\n\n" + optout
        out.append({"code": code, "name": name, "to": email, "subject": subject, "html": page, "text": text})
(HERE / "ready.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(out))
for o in out: print(o["code"], o["to"])
print("----\n" + out[0]["text"] + "\n----\n" + out[6]["text"])
