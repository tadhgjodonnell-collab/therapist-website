"""Turns a plain email draft into the HTML + text pair sent through Resend.

The email stays plain and personal: normal paragraphs, one small "Reply to
Tadhg" button that opens a reply to the Gmail inbox, and the opt out line.
"""
import html, urllib.parse

REPLY_TO = "tadhgodonnellweb@gmail.com"

def render(paragraphs, subject, signoff):
    href = "mailto:%s?subject=%s" % (REPLY_TO, urllib.parse.quote("Re: " + subject))
    body = "".join('<p style="margin:0 0 14px">%s</p>' % html.escape(p) for p in paragraphs)
    sig = "<br>".join(html.escape(l) for l in signoff)
    button = ('<p style="margin:20px 0"><a href="%s" style="background:#2f4a3a;color:#ffffff;'
              'text-decoration:none;padding:10px 18px;border-radius:6px;display:inline-block;'
              'font-family:Arial,sans-serif;font-size:15px">Reply to Tadhg</a></p>' % html.escape(href))
    optout = ('<p style="margin:24px 0 0;font-size:12px;color:#666">I found your details on the public '
              'Nursing Homes Ireland directory. If you would rather not hear from me again, just reply '
              '"no thanks" and I will not contact you again.</p>')
    page = ('<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#222;max-width:560px">'
            + body + button + '<p style="margin:0">' + sig + '</p>' + optout + '</div>')
    text = "\n\n".join(paragraphs) + "\n\nReply to this email or write to " + REPLY_TO + "\n\n" + "\n".join(signoff) + \
        "\n\nI found your details on the public Nursing Homes Ireland directory. If you would rather not hear from me again, just reply \"no thanks\" and I will not contact you again."
    return page, text
