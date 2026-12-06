"""Turns a plain email draft into the HTML + text pair sent through Resend.

The email stays plain and personal: normal paragraphs, a plain line
inviting a reply, with the Gmail address as a link, and the opt out line.
"""
import html, urllib.parse

REPLY_TO = "tadhgodonnellweb@gmail.com"

def render(paragraphs, subject, signoff):
    href = "mailto:%s?subject=%s" % (REPLY_TO, urllib.parse.quote("Re: " + subject))
    body = "".join('<p style="margin:0 0 14px">%s</p>' % html.escape(p) for p in paragraphs)
    sig = "<br>".join(html.escape(l) for l in signoff)
    reply_line = ('<p style="margin:20px 0">Just reply to this email, or write to me at '
                  '<a href="%s" style="color:#222">%s</a>.</p>' % (html.escape(href), REPLY_TO))
    optout = ('<p style="margin:24px 0 0;font-size:12px;color:#666">I found your details on the public '
              'Nursing Homes Ireland directory. If you would rather not hear from me again, just reply '
              '"no thanks" and I will not contact you again.</p>')
    page = ('<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.5;color:#222;max-width:560px">'
            + body + reply_line + '<p style="margin:0">' + sig + '</p>' + optout + '</div>')
    text = "\n\n".join(paragraphs) + "\n\nJust reply to this email, or write to me at " + REPLY_TO + ".\n\n" + "\n".join(signoff) + \
        "\n\nI found your details on the public Nursing Homes Ireland directory. If you would rather not hear from me again, just reply \"no thanks\" and I will not contact you again."
    return page, text
