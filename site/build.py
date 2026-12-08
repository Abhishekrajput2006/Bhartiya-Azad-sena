# -*- coding: utf-8 -*-
"""Bhartiya Azad Sena website generator (English). Run: python3 build.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MAP = open('map.svg', encoding='utf-8').read()

P = "Bhartiya Azad Sena"
TAG = "New Thinking · New Struggle · New India"
PH1, PH2 = "+91 93048 49114", "+91 90312 74894"
EMAIL = "bhartiyaazadsena@gmail.com"
ADDR = "15 Number Chowk, Barkagaon, Hazaribagh, Jharkhand"
PIN = "825311"
WA = "https://wa.me/919304849114"
UPI = "9304849114-3@ybl"      # UPI ID shown under the QR
MEMBER_FEE = ""               # e.g. "100" -> membership amount pre-filled in the pay step. Leave "" to let people type the amount.

YT = ["ScVTg3MenwI", "05bBal_41E0"]
FB = [("v", "1KWgPZgHqf"), ("v", "1AFG7fkNw6"), ("v", "1GNN4tpF7P"), ("v", "1A75nhTfg4"),
      ("p", "1KuJSQxPDG"), ("v", "1KJrWmGVWX"), ("p", "1CqC1U2yqX"), ("p", "1CZfeDdRRG")]
def fburl(k, i): return f"https://www.facebook.com/share/{k}/{i}/"

VID = [("v1", "Press Conference & Address"), ("v2", "Membership Joining Ceremony"), ("v3", "Conversation with Workers"),
       ("v4", "Khabar Din Bhar Ki – News Coverage"), ("v5", "Central Office Meeting"), ("v6", "Party Meeting & Dialogue")]

NAV = [("Home", "index.html", []),
       ("About Us", "about.html", [("Our History", "about.html"), ("Our Mission", "mission.html"), ("Our Leadership", "leadership.html")]),
       ("Media Gallery", "gallery.html", [("Photo Gallery", "gallery.html"), ("Videos", "videos.html"), ("Press Clippings", "press.html")]),
       ("Election Corner", "symbol.html", [("Election Symbol", "symbol.html"), ("Manifesto", "manifesto.html")]),
       ("Get Involved", "join.html", [("Become a Member", "join.html"), ("Donate", "donate.html"), ("Contact Us", "contact.html")])]

def soc():
    return '<div class="soc">' + ''.join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><i class="fa-brands fa-{i}"></i></a>'
        for n, i, u in [("Facebook", "facebook-f", "https://www.facebook.com/share/v/1KWgPZgHqf/"),
                        ("YouTube", "youtube", f"https://youtu.be/{YT[0]}"),
                        ("WhatsApp", "whatsapp", WA),
                        ("Email", "envelope", "mailto:" + EMAIL)]) + '</div>'

def head(cur, title):
    m = '<li class="mc"><button aria-label="Close menu">&#10005;</button></li>'
    for n, h, s in NAV:
        pages = [h] + [x for _, x in s]
        on = ' class="on"' if cur in pages else ''
        if s:
            m += (f'<li class="has"><a href="{h}"{on}>{n} <i class="fa-solid fa-chevron-down"></i></a><div class="dd">' +
                  ''.join(f'<a href="{x}">{y}</a>' for y, x in s) + '</div></li>')
        else:
            m += f'<li><a href="{h}"{on}>{n}</a></li>'
    m += '<li><a class="btn" href="join.html">Join BAS</a></li>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="images/logo.png"><title>{title} – {P}</title><meta name="description" content="{P} – registered political party fighting for the poor, workers and farmers of Jharkhand and India.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"><link rel="stylesheet" href="css/style.css"></head><body>
<header class="hd"><div class="hd1"><div class="wrap"><a class="logo" href="index.html"><img class="em" src="images/logo.png" alt="BAS logo"><span><b>{P}</b><small>{TAG}</small></span></a>
<div class="hr">{soc()}<div class="tl"><a href="donate.html">Donate</a></div><a class="hbtn" href="join.html"><i class="fa-solid fa-user-plus"></i> Become a Member</a></div><button class="burger" aria-label="Open menu"><span></span><span></span><span></span></button></div></div>
<nav class="hd2"><div class="wrap"><ul class="menu">{m}</ul></div></nav></header>'''

def qrcore():
    return (f'<div class="qrbox"><img src="images/upi-qr.png" alt="Scan this QR with any UPI app"></div>'
            f'<p class="upi">UPI ID: <b>{UPI}</b> <button type="button" class="copybtn" data-copy="{UPI}"><i class="fa-regular fa-copy"></i> Copy</button></p>'
            '<p class="apps">Scan with PhonePe · Google Pay · Paytm · BHIM · any UPI app</p>')
def upilink(tn): return f'upi://pay?pa={UPI}&amp;pn=Bhartiya%20Azad%20Sena&amp;cu=INR&amp;tn={tn}'
def dpay():
    chips = ''.join(f'<button type="button" data-a="{a}">₹{a}</button>' for a in (100, 500, 1000, 2100))
    return ('<div class="dpay" data-tn="Donation">' + qrcore() +
            f'<div class="chips2">{chips}<input type="number" min="1" inputmode="numeric" placeholder="Other ₹" class="amt" aria-label="Amount"></div>'
            f'<a class="b y upiapp" href="{upilink("Donation")}"><i class="fa-solid fa-mobile-screen"></i> Pay with UPI app</a>'
            f'<a class="wlink" href="{WA}?text=Donation%20done%20-%20Bhartiya%20Azad%20Sena.%20Sending%20payment%20screenshot." target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Paid? Send the screenshot on WhatsApp for a receipt</a></div>')
def joinform(cls='form'):
    return ('<form class="%s jform"><h3>Membership Form</h3><input name="Name" required placeholder="Full name"><input name="Mobile" required type="tel" inputmode="tel" pattern="[0-9+ ]{10,15}" placeholder="Mobile number">'
            '<input name="Email" type="email" placeholder="Email (optional)"><input name="Village / Address" placeholder="Village / Town"><select name="District"><option value="">Select district</option><option>Hazaribagh</option><option>East Singhbhum</option><option>Ranchi</option><option>Other</option></select>'
            '<button class="b y">Next – Pay &amp; Join <i class="fa-solid fa-arrow-right"></i></button></form>' % cls)
def dform(cls='form'):
    chips = ''.join(f'<button type="button" data-a="{a}">₹{a}</button>' for a in (100, 500, 1000, 2100))
    return ('<form class="%s dform"><h3>Donation Form</h3><input name="Name" required placeholder="Full name"><input name="Mobile" required type="tel" inputmode="tel" pattern="[0-9+ ]{10,15}" placeholder="Mobile number">'
            f'<div class="chips2 dchips">{chips}</div><input name="Amount" class="damt" required type="number" min="1" inputmode="numeric" placeholder="Donation amount (₹)">'
            '<input name="Address" placeholder="Village / Town (optional)">'
            '<button class="b y">Next – Show QR <i class="fa-solid fa-arrow-right"></i></button></form>' % cls)
def donpay():
    return ('<div class="dpay" data-tn="Donation">' + qrcore() +
            '<p class="damtshow">Amount: <b id="d-amtshow">₹0</b></p>'
            '<input type="text" id="d-txn" placeholder="UPI transaction / UTR no. (optional)" aria-label="Transaction ID">'
            f'<a class="b bl upiapp" id="d-upi" href="{upilink("Donation")}"><i class="fa-solid fa-mobile-screen"></i> Pay with UPI app</a>'
            '<button type="button" class="b y" id="d-done"><i class="fa-solid fa-check"></i> I have paid – Complete Donation</button>'
            '<button type="button" class="dback" id="d-back"><i class="fa-solid fa-arrow-left"></i> Edit details</button></div>')
def modal():
    return ('<div class="md" id="md" aria-hidden="true"><div class="mb"><button class="mx" aria-label="Close"><i class="fa-solid fa-xmark"></i></button>'
            '<div class="ms" id="m-don1"><p class="msub">Fill your details, then scan the QR and pay.</p>' + dform('form nb') + '</div>'
            '<div class="ms" id="m-don2"><h3>Scan &amp; Donate</h3><p class="msub">Thank you <b id="d-name"></b>! Scan the QR with any UPI app and pay, then confirm below.</p>' + donpay() + '</div>'
            '<div class="ms" id="m-don3"><div class="okc"><i class="fa-solid fa-circle-check"></i><h3>Donation Successful!</h3><p>Thank you <b id="d-name2"></b> for your contribution of <b id="d-amt2"></b>. Your support powers the movement. Send the payment screenshot on WhatsApp to get your acknowledgement receipt.</p><a class="b y" id="d-wa" href="#" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Send Screenshot on WhatsApp</a></div></div>'
            '<div class="ms" id="m-join1">' + joinform('form nb') + '</div>'
            '<div class="ms" id="m-join2"><h3>Pay &amp; Complete Joining</h3><p class="msub">Hello <b id="j-name"></b>, scan the QR and pay the membership amount, then confirm below.</p>' + joinpay() + '</div>'
            '<div class="ms" id="m-done"><div class="okc"><i class="fa-solid fa-circle-check"></i><h3>Thank you for joining!</h3><p>Your details are ready on WhatsApp. Please press <b>Send</b> there so our office can confirm your membership. We will call you shortly.</p><a class="b y" id="j-wa" href="#" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Open WhatsApp</a></div></div>'
            '</div></div>')
def joinpay():
    return ('<div class="dpay" data-tn="Membership">' + qrcore() +
            f'<input type="number" min="1" inputmode="numeric" placeholder="Amount paid (₹)" class="amt" id="j-amt" value="{MEMBER_FEE}" aria-label="Amount">'
            '<input type="text" id="j-txn" placeholder="UPI transaction / UTR no. (optional)" aria-label="Transaction ID">'
            f'<a class="b bl upiapp" href="{upilink("Membership")}"><i class="fa-solid fa-mobile-screen"></i> Pay with UPI app</a>'
            '<button type="button" class="b y" id="j-done"><i class="fa-solid fa-check"></i> I have paid – Complete Joining</button></div>')
def socialsec():
    yts = ''.join(f'<div class="yt rz"><video src="videos/{v}.mp4" poster="videos/{v}.jpg" muted loop playsinline controls preload="metadata" data-auto></video></div>' for v in ("v6", "v3"))
    fbs = ''.join(f'<a class="fb rv" href="{fburl(k, i)}" target="_blank" rel="noopener"><i class="f fa-brands fa-facebook-f"></i><div><b>{"Watch Video" if k == "v" else "Read Post"} {n + 1}</b><small>Facebook</small></div><i class="ar fa-solid fa-arrow-right"></i></a>' for n, (k, i) in enumerate(FB[:6]))
    return (sh("BAS on Social Media", c=True, sub="Our latest videos play automatically as you scroll – follow us on YouTube and Facebook.") +
            f'<div class="fg2 smv">{yts}</div><p class="smnote rv"><i class="fa-solid fa-volume-high"></i> Videos start muted – tap the speaker icon in the player to hear the sound.</p>'
            f'<h3 class="smh rv">Follow us on Facebook</h3><div class="fg3">{fbs}</div>'
            f'<div class="bs rv" style="justify-content:center;margin-top:34px"><a class="b y" href="https://youtu.be/{YT[0]}" target="_blank" rel="noopener"><i class="fa-brands fa-youtube"></i> Watch on YouTube</a><a class="b o" href="{fburl(*FB[0])}" target="_blank" rel="noopener"><i class="fa-brands fa-facebook-f"></i> Follow on Facebook</a></div>')

def foot():
    return f'''<footer><div class="wrap"><div class="fgd"><div><p class="q">“The poor’s right is our resolve. Now it’s change, not promises.”</p>
<a class="logo" href="index.html" style="margin-bottom:18px"><img class="em" src="images/logo.png" alt="BAS logo"><span><b>{P}</b><small>{TAG}</small></span></a>
<div class="ct"><p><i class="fa-solid fa-location-dot"></i> {ADDR} – {PIN}</p><p><i class="fa-solid fa-phone"></i> <a href="tel:+919304849114">{PH1}</a> · <a href="tel:+919031274894">{PH2}</a></p>
<p><i class="fa-brands fa-whatsapp"></i> <a href="{WA}" target="_blank">WhatsApp: {PH1}</a></p><p><i class="fa-solid fa-envelope"></i> <a href="mailto:{EMAIL}">{EMAIL}</a></p><p><i class="fa-solid fa-clock"></i> 9:00 am – 6:00 pm</p></div></div>
<div><h4>About</h4><ul><li><a href="about.html">Our History</a></li><li><a href="mission.html">Our Mission</a></li><li><a href="leadership.html">Our Leadership</a></li><li><a href="symbol.html">Election Symbol</a></li><li><a href="manifesto.html">Manifesto</a></li></ul></div>
<div><h4>Media Resources</h4><ul><li><a href="gallery.html">Photo Gallery</a></li><li><a href="videos.html">Videos</a></li><li><a href="press.html">Press Clippings</a></li></ul></div>
<div><h4>Get Involved</h4><ul><li><a href="join.html">Become a Member</a></li><li><a href="donate.html">Donate</a></li><li><a href="contact.html">Contact Us</a></li></ul><h4 style="margin-top:20px">Follow us on</h4>{soc()}</div></div></div>
<div class="cp"><div class="wrap"><span>©2026 {P}. All rights reserved.</span><span>Inquilab Zindabad · Bharat Mata ki Jai 🇮🇳</span></div></div></footer>
{modal()}<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp"><i class="fa-brands fa-whatsapp"></i></a><button class="top" aria-label="Back to top"><i class="fa-solid fa-arrow-up"></i></button><script src="js/main.js"></script></body></html>'''

def save(f, cur, title, body):
    open(f, 'w', encoding='utf-8').write(head(cur, title) + body + foot())

# ---------------------------------------------------------------- helpers
def im(n): return f'images/i{n}.webp'
def ph(t, sub, img, crumb=None):
    return (f'<div class="ph" style="background:linear-gradient(90deg,rgba(5,27,60,.95),rgba(5,27,60,.7)),url({im(img)}) center/cover"><div class="wrap"><div class="crumb"><a href="index.html">Home</a><i class="fa-solid fa-chevron-right"></i>{crumb or t}</div>'
            f'<h1 class="rv">{t}</h1><p class="rv">{sub}</p></div></div>')
def sh(t, extra='', c=False, sub=None):
    s = f'<div class="sh{" c" if c else ""} rv"><h2>{t}</h2>{extra}</div>'
    if sub: s += f'<p class="sub rv">{sub}</p>'
    return s
def sec(body, cls='', style=''):
    return f'<section class="{cls}" style="{style}"><div class="wrap">{body}</div></section>'
def btn(t, h, c='y', ic=''): return f'<a class="b {c}" href="{h}">{t} {ic}</a>'
def two(img, h, ps, rev=False, ck=None, cls='', bt=None, pic=True):
    body = ''.join(f'<p>{p}</p>' for p in ps)
    if ck: body += '<ul class="ck">' + ''.join(f'<li>{c}</li>' for c in ck) + '</ul>'
    if bt: body += f'<div class="bs" style="margin-top:22px">{bt}</div>'
    a = 'rr' if rev else 'rl'; b = 'rl' if rev else 'rr'
    return sec(f'<div class="two{" rev" if rev else ""}"><div class="{a}"><h2>{h}</h2>{body}</div><div class="{b}"><img class="{"pic" if pic else ""}" src="{im(img)}" alt="{h}" loading="lazy" data-lb="{im(img)}" style="cursor:zoom-in"></div></div>', cls)
def cards(items, cols='fg3', num=False):
    return f'<div class="{cols}">' + ''.join(
        f'<div class="fc rv">{f"<span class=n>0{k+1}</span>" if num else ""}<div class="i"><i class="fa-solid {i}"></i></div><h3>{t}</h3><p>{d}</p></div>'
        for k, (i, t, d) in enumerate(items)) + '</div>'
def dcards(items):
    return '<div class="pane on">' + ''.join(
        f'<div class="ic rv"><div class="i"><i class="fa-solid {i}"></i></div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'
def steps(items):
    return '<div class="steps">' + ''.join(
        f'<div class="st rv"><i class="fa-solid {i}"></i><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'
def faq(items):
    return '<div class="faq">' + ''.join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
def quote(q, who, img):
    return f'<section class="quote" style="background:linear-gradient(90deg,rgba(5,27,60,.92),rgba(5,27,60,.75)),url({im(img)}) center/cover fixed"><div class="wrap"><q class="rz">{q}</q><span class="rv">— {who}</span></div></section>'
def cta(h="Join the Bhartiya Azad Sena Movement", p="Be a part of the change. Stand with the poor, workers and farmers in this fight for justice, dignity and rights.", b2=True):
    return sec(f'<div class="cta rz"><h2>{h}</h2><p>{p}</p><div class="bs">{btn("Join BAS","join.html")}{btn("Donate","donate.html","o") if b2 else btn("Contact Us","contact.html","o")}</div></div>', style='padding:30px 0 80px')
def strip(nums): return '<div class="strip">' + ''.join(f'<img class="rz" src="{im(n)}" alt="BAS event" loading="lazy" data-lb="{im(n)}">' for n in nums) + '</div>'
def statband(items=None):
    items = items or [("fa-user-tie", 60, "+", "Assembly candidates (target)"), ("fa-calendar-check", 2015, "", "Year of registration"),
                      ("fa-newspaper", 15, "+", "Press coverages"), ("fa-video", 6, "", "Videos on BAS TV")]
    return sec('<h2 class="rv" style="text-align:center;font-size:clamp(24px,3vw,36px);max-width:820px;margin:0 auto 34px">A registered political party – the voice of the people, from Jharkhand to all of India.</h2><div class="sg">' +
               ''.join(f'<div class="rz"><i class="fa-solid {i}"></i><b data-n="{n}" data-s="{s}">0</b><span>{t}</span></div>' for i, n, s, t in items) + '</div>', 'stats')
def mapsec():
    return f'''<section class="mapsec"><div class="wrap"><h2 class="rv">BAS: rooted in Jharkhand, growing across India.</h2>
<div class="chips rv"><div><b data-n="1">0</b><span>Home State (Jharkhand)</span></div><div><b data-n="50" data-s="–60">0</b><span>Assembly Seats Targeted</span></div><div><b data-n="2015">0</b><span>Registered Since</span></div></div>
<div class="mapgrid"><div class="mapbox rz">{MAP}<div class="tip"></div><span class="pin"></span></div>
<div class="mapinfo rr" data-x><small>Hover or tap a state</small><h3 id="mi-t">Jharkhand</h3><p id="mi-p"></p><div class="bs">{btn("Join BAS in your state","join.html","y")}</div>
<div class="leg"><span><i style="background:#1fa30f"></i>Home state</span><span><i style="background:#fcc31b"></i>Growing</span><span><i style="background:#fff"></i>Selected</span></div></div></div></div></section>'''

# ---------------------------------------------------------------- data
EV = [(5, "March 2026", "Memorandum submitted to the Governor"), (40, "Press Conference", "50–60 candidates in Jharkhand"),
      (32, "Membership Ceremony", "Welcoming new comrades"), (11, "Public Outreach", "Rally and public support"),
      (13, "Election Campaign", "Outreach in Barkagaon area"), (28, "Meeting", "Organisation review meeting"), (34, "Felicitation", "Worker honour ceremony")]
PRI = [("fa-wheat-awn", "Farmers", ["Fair price for every crop", "First right over farming land and Khatiyan", "A strong voice in every village"]),
       ("fa-helmet-safety", "Workers", ["Employment and minimum wages", "Safe and dignified workplaces", "Rights protected at every level"]),
       ("fa-hand-fist", "Voice of the Poor", ["Always standing for the poor’s rights", "Doing, not just saying", "Help that reaches the last person"]),
       ("fa-scale-balanced", "Justice", ["Justice, dignity and rights", "A fight at every level", "Equal voice for every citizen"]),
       ("fa-graduation-cap", "Education & Jobs", ["Priority for local youth", "Education that leads to employment", "Opportunities in our own state"]),
       ("fa-road", "Tax Relief", ["Against arbitrary vehicle taxes", "One tax – not again and again", "Relief from rising inflation"]),
       ("fa-landmark", "Locality", ["Support for Jharkhand’s locality policy", "Khatiyan-based recognition", "Respect for our local identity"])]
CARDS = {"a": [("fa-wheat-awn", "Farmers", "Fair price for crops and the first right over farming land and Khatiyan."),
               ("fa-helmet-safety", "Workers", "Employment, minimum wages and safe workplaces are our priority."),
               ("fa-hand-fist", "Voice of the Poor", "Someone who always stands for the poor’s rights – by doing, not just by saying.")],
         "b": [("fa-scale-balanced", "Justice", "A fight for justice, dignity and rights at every level."),
               ("fa-graduation-cap", "Education", "Priority for local youth in education and employment."),
               ("fa-road", "Tax Relief", "Raising our voice against arbitrary vehicle taxes – one tax, not again and again.")],
         "c": [("fa-landmark", "Locality", "Support for Jharkhand’s locality and Khatiyan-based policy."),
               ("fa-people-group", "Organisation", "A strong network of workers, village to village and district to district."),
               ("fa-flag", "Patriotism", "Bharat Mata ki Jai – Inquilab Zindabad.")]}
def pane(k, on): return f'<div class="pane{" on" if on else ""}" id="p{k}">' + ''.join(f'<div class="ic rv"><div class="i"><i class="fa-solid {i}"></i></div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in CARDS[k]) + '</div>'
TM = [("2015–16", "Registration", ["The party was formed and registered with the Election Commission of India", "Registration No. 56/21/2015-16/PPS-1", "Mission set: the voice of the poor, workers and farmers"]),
      ("District Committees", "Organisation Expansion", ["District committees formed in several districts", "East Singhbhum among the active committees", "Presidents, general secretaries and wing in-charges at work"]),
      ("2026 – Memorandum", "Memorandum & Public Issues", ["Memorandum submitted to the Governor", "Against vehicle tax and inflation", "Press coverage across the country"]),
      ("2026 – Elections", "Assembly Election Preparation", ["Announcement to field candidates on 50–60 seats in Jharkhand", "Campaigning in Barkagaon and beyond", "Building booth-level teams"])]
def journey():
    return ('<div class="rv">' + ''.join(f'<div class="jc"><div class="y">{y.upper()}</div><h3>{t}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul></div>' for y, t, b in TM) +
            '<div class="jt">' + ''.join(f'<button>{y}</button>' for y, _, _ in TM) + '</div></div>')
def vtl():
    return '<div class="tm">' + ''.join(f'<div class="ti rv"><b>{y}</b><div class="bx"><h3>{t}</h3><p>{" · ".join(b)}</p></div></div>' for y, t, b in TM) + '</div>'
LD = [(49, "Prakash Soni", "National President"), (None, "Sadan Kumar Thakur", "Central General Secretary"),
      (None, "Dr. Awadh Kumar", "Organisation Secretary, Jharkhand"), (None, "Ram Vachan", "District President, East Singhbhum")]
LEAD = ''.join(f'<div class="lc rv"><div class="im">{f"<img src=images/i{n}.webp alt={chr(34)}{a}{chr(34)} loading=lazy>" if n else "<i class=\"fa-solid fa-user-tie\"></i>"}</div><div class="t"><h3>{a}</h3><p>{b}</p>{soc()}</div></div>' for n, a, b in LD)
def vcards(n=6, auto=False):
    if auto:
        return '<div class="vg">' + ''.join(f'<div class="vc rz" data-v="videos/{v}.mp4"><video class="av" src="videos/{v}.mp4" poster="videos/{v}.jpg" muted loop playsinline preload="metadata" data-auto></video><i class="fa-solid fa-expand"></i><span>{t}</span></div>' for v, t in VID[:n]) + '</div>'
    return '<div class="vg">' + ''.join(f'<div class="vc rz" data-v="videos/{v}.mp4"><img src="videos/{v}.jpg" alt="{t}" loading="lazy"><i class="fa-solid fa-play"></i><span>{t}</span></div>' for v, t in VID[:n]) + '</div>'
def ytembeds(): return '<div class="fg2">' + ''.join(f'<div class="yt rz"><iframe src="https://www.youtube-nocookie.com/embed/{y}" title="BAS YouTube video" loading="lazy" allowfullscreen></iframe></div>' for y in YT) + '</div>'
def fbcards():
    return '<div class="fg3">' + ''.join(
        f'<a class="fb rv" href="{fburl(k, i)}" target="_blank" rel="noopener"><i class="f fa-brands fa-facebook-f"></i><div><b>{"Watch Video" if k == "v" else "Read Post"} {n + 1}</b><small>Bhartiya Azad Sena on Facebook</small></div><i class="ar fa-solid fa-arrow-right"></i></a>'
        for n, (k, i) in enumerate(FB)) + '</div>'
def tvbox():
    vi = [VID[1], VID[3], VID[4]]
    return (f'<div class="tvbox rz"><div><h3>BAS TV <span class="live">LIVE</span></h3><p style="margin:12px 0 18px;font-weight:600;color:var(--navy)">Watch the latest news, meetings and programme videos from Bhartiya Azad Sena.</p>{btn("Watch now","videos.html","bl","<i class=\"fa-solid fa-circle-play\"></i>")}</div>'
            f'<div class="player"><video id="pv" src="videos/v2.mp4" poster="videos/v2.jpg" controls muted autoplay playsinline preload="auto" data-auto></video></div>'
            f'<div class="vl">' + ''.join(f'<div class="vi{" on" if k == 0 else ""}" data-v="videos/{v}.mp4" data-p="videos/{v}.jpg"><img src="videos/{v}.jpg" alt=""><div><b>{t}</b><small>BAS Media</small></div></div>' for k, (v, t) in enumerate(vi)) +
            '<a class="all" href="videos.html">View All Videos →</a></div></div>')
def evslider(id_):
    return (f'<div class="sh rv"><h2>Events</h2><div class="arrows" data-slider="#{id_}"><button data-d="-1" aria-label="Previous"><i class="fa-solid fa-chevron-left"></i></button><button data-d="1" aria-label="Next"><i class="fa-solid fa-chevron-right"></i></button>{btn("See All","gallery.html","y")}</div></div>'
            f'<div class="slider auto" id="{id_}">' + ''.join(f'<a href="gallery.html" class="ev rz"><div class="im"><img src="{im(n)}" alt="{t}" loading="lazy"></div><div class="t"><small><i class="fa-regular fa-calendar"></i> {d}</small><h3>{t}</h3></div></a>' for n, d, t in EV) + '</div>')
def social():
    return (sh("Latest From BAS", c=True, sub="Watch our videos and follow our work on YouTube and Facebook.") + '<div class="rv">' + ytembeds() + '</div><div style="height:26px"></div>' +
            '<div class="fg3">' + ''.join(f'<a class="fb rv" href="{fburl(k, i)}" target="_blank" rel="noopener"><i class="f fa-brands fa-facebook-f"></i><div><b>{"Watch Video" if k == "v" else "Read Post"} {n + 1}</b><small>Facebook</small></div><i class="ar fa-solid fa-arrow-right"></i></a>' for n, (k, i) in enumerate(FB[:6])) + '</div>')
def contactform(kind):
    return (f'<form class="form rv" data-wa="{kind}"><h3>Send us a message</h3><input name="Name" required placeholder="Your name"><input name="Mobile" required type="tel" placeholder="Mobile number">'
            '<input name="Email" type="email" placeholder="Email (optional)"><textarea name="Message" rows="5" placeholder="Your message"></textarea><button class="b n">Send message <i class="fa-brands fa-whatsapp"></i></button></form>')

FAQ_GEN = [("Is Bhartiya Azad Sena a registered party?", "Yes. The party is registered with the Election Commission of India (Reg. No. 56/21/2015-16/PPS-1)."),
           ("Where is the party headquartered?", f"Our office is at {ADDR} – {PIN}. You can call us on {PH1} or {PH2}."),
           ("Who can become a member?", "Any Indian citizen who believes in patriotism, honesty and humanity and wants to work for the poor, workers and farmers can join."),
           ("How can I contact the party?", f"Call or WhatsApp {PH1} / {PH2}, or email {EMAIL}.")]


# ---------------------------------------------------------------- EXTRA HOME SECTIONS
PRESS = [7, 14, 16, 22, 23, 24, 26, 27, 31, 39, 41, 43, 53, 54]
def aboutbas():
    return two(51, "About Bhartiya Azad Sena", [f"{P} is a registered political party (Reg. No. 56/21/2015-16/PPS-1) working as the voice of the poor, workers and farmers of Jharkhand and India.", "Our work is simple: stand with the people, raise their issues, and fight for justice, dignity and rights – not just with words, but with action."], ck=["Registered with the Election Commission of India", "District committees active across Jharkhand", "Voice of the poor, workers and farmers"], bt=btn("Know More About Us", "about.html"))
def issues():
    IS = [(5, "fa-car", "Vehicle Tax Relief", "Against arbitrary vehicle tax – one tax, not again and again."), (29, "fa-landmark", "Khatiyan & Localism", "Support for Jharkhand's domicile and Khatiyan-based policy."), (13, "fa-briefcase", "Jobs for Local Youth", "Priority for local youth in jobs and education."), (11, "fa-wheat-awn", "Farmers & Workers", "Fair crop prices, minimum wages and safe workplaces.")]
    return sec(sh("Issues We Fight For", btn("Our Manifesto", "manifesto.html", "y")) + '<div class="ig">' + ''.join(f'<a class="rz" href="manifesto.html"><img src="{im(n)}" alt="{t}" loading="lazy"><div class="ov"><span><i class="fa-solid {i}"></i></span><h3>{t}</h3><p>{d}</p><em>Read more →</em></div></a>' for n, i, t, d in IS) + '</div>', 'dark')
def gallerysec():
    return sec(sh("Photo Gallery", btn("See All", "gallery.html", "y")) + strip([5, 11, 13, 28, 32, 34, 40, 46]))
def pressmq():
    return sec(sh("BAS in the News", '<div class="arrows" data-slider="#prs"><button data-d="-1" aria-label="Previous"><i class="fa-solid fa-chevron-left"></i></button><button data-d="1" aria-label="Next"><i class="fa-solid fa-chevron-right"></i></button>' + btn("All Clippings", "press.html", "y") + '</div>') + '<div class="slider auto pressrow" id="prs">' + ''.join(f'<figure data-lb="{im(n)}"><img src="{im(n)}" alt="Press clipping" loading="lazy"></figure>' for n in PRESS) + '</div>', 'alt')

# ---------------------------------------------------------------- HOME
hero = f'''<section class="hero"><div class="bg">{''.join(f'<img src="{im(n)}" alt="">' for n in (11, 17, 5, 28))}</div><div class="wrap"><div class="in">
<h1>New Thinking <span>New Struggle</span><br>New India</h1><p class="lead">Welcome to the official website of {P} – the voice of the poor, workers and farmers. A fight for justice, dignity and rights.</p>
<div class="vals"><span>Patriotism</span><span>Honesty</span><span>Humanity</span></div><div class="bs">{btn("Join BAS","join.html")}{btn("Donate","donate.html","o")}</div></div></div><div class="dots"></div></section>'''
tick = '<div class="tick"><div>' + ''.join('<span><i class="fa-solid fa-bullhorn"></i>With truth, with the people</span><span><i class="fa-solid fa-star"></i>Now it’s change, not promises</span><span><i class="fa-solid fa-fire"></i>Work is our identity</span><span><i class="fa-solid fa-hand-fist"></i>Inquilab Zindabad</span>' for _ in range(4)) + '</div></div>'
home = (hero + tick + sec(tvbox()) + sec(socialsec(), 'dark smed') +
        aboutbas() +
        sec(evslider('evs'), style='padding-top:0') +
        sec(sh("BAS’s Kaam ki Raajneeti", c=True, sub="With the rights of the poor, workers and farmers at the centre, we practise politics of justice, education and locality.") +
            '<div class="tabs rv"><button class="on" data-t="pa">Poor · Workers · Farmers</button><button data-t="pb">Justice & Rights</button><button data-t="pc">Jharkhand & Nation</button></div>' + pane("a", 1) + pane("b", 0) + pane("c", 0), 'dark') +
        sec(sh("Our Priorities", f'<div class="arrows" data-slider="#pcs"><button data-d="-1" aria-label="Previous"><i class="fa-solid fa-chevron-left"></i></button><button data-d="1" aria-label="Next"><i class="fa-solid fa-chevron-right"></i></button></div>') +
            '<p class="rv" style="max-width:760px;margin:-10px 0 26px;color:var(--mut);font-size:17px">A glimpse of the issues Bhartiya Azad Sena fights for, every single day.</p><div class="pcards" id="pcs">' +
            ''.join(f'<div class="pc rz"><div class="h"><i class="fa-solid {i}"></i><h3>{t}</h3></div><ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul></div>' for i, t, b in PRI) + '</div>', 'alt') +
        issues() +
        f'<section class="speaks"><div class="wrap"><div class="rl"><h2>Prakash Soni Speaks</h2><q>“One who always stands for the rights of the poor – who believes in doing, not just in speaking.”</q>{btn("Watch Videos","videos.html","y","<i class=\"fa-solid fa-play\"></i>")}</div><img class="rr" src="{im(52)}" alt="Prakash Soni"></div></section>' +
        sec(sh("Meet Our Leaders", btn("View All", "leadership.html", "y")) + f'<div class="lead4">{LEAD}</div>') +
        gallerysec() +
        mapsec() +
        sec(sh("Our Journey", c=True, sub="From registration in 2015 to the Assembly election preparations – every step is a step for the people.") + journey(), 'dark') +
        pressmq() +
        sec(sh("BAS Videos", btn("View All", "videos.html", "y")) + vcards(3, auto=True)) + cta())
save('index.html', 'index.html', 'Home', home)

# ---------------------------------------------------------------- ABOUT
about = (ph("Our History", "How Bhartiya Azad Sena began and where it is going", 51, "About Us · Our History") +
         two(51, "Our History", [f"{P} is a registered political party (Reg. No. 56/21/2015-16/PPS-1). Its purpose is to be the voice of the poor, workers and farmers and to fight for justice, dignity and rights.",
                                 "Starting from Jharkhand, the organisation today works with district committees in several districts and continues to raise its voice on public issues – inflation, taxes, employment and locality."],
             ck=["Registered with the Election Commission of India", "Rooted in Hazaribagh, Jharkhand", "Fighting for the last person in the line"]) +
         sec(sh("What Drives Us", c=True, sub="Three simple values guide every decision we take.") + cards([("fa-flag", "Patriotism", "Love for the nation comes first – Bharat Mata ki Jai."), ("fa-handshake", "Honesty", "Clean politics, honest work and accountable leaders."), ("fa-heart", "Humanity", "Every person deserves dignity, safety and a fair chance.")], num=True), 'alt') +
         statband() +
         sec(sh("Our Journey", c=True) + journey(), 'dark') +
         two(36, "A Growing Organisation", ["Active committees in several districts, including East Singhbhum. In every district, the president, general secretary and wing in-charges work together among the people.", "From village meetings to press conferences, our workers are present wherever the people need a voice."], rev=True, bt=btn("Meet the Leaders", "leadership.html", "bl")) +
         sec(sh("Moments From the Field", c=True) + strip([32, 33, 34, 30]), 'alt') +
         sec(sh("Frequently Asked Questions", c=True) + faq(FAQ_GEN[:3])) + cta())
save('about.html', 'about.html', 'Our History', about)

# ---------------------------------------------------------------- MISSION
allc = [c for k in "abc" for c in CARDS[k]]
mission = (ph("Our Mission", "The resolve behind every step we take", 17, "About Us · Our Mission") +
           two(44, "Our Resolve", ["The poor’s right is our resolve. Bhartiya Azad Sena exists so that the poor, workers, farmers and youth of this country get a fair share of opportunity, respect and justice.", "We believe in a politics of work – not slogans. Now it’s change, not promises."], ck=["Justice, dignity and rights for all", "Jobs and education for local youth", "Voice for farmers and workers"]) +
           sec(sh("Our Pillars", c=True, sub="Nine commitments that define our politics.") + dcards(allc[:3]) + '<div style="height:24px"></div>' + dcards(allc[3:6]) + '<div style="height:24px"></div>' + dcards(allc[6:]), 'dark') +
           quote("Whoever stands for the poor’s rights – not by speaking, but by doing – that is our ideal.", "Prakash Soni, National President", 17) +
           sec(sh("How We Work", c=True) + steps([("fa-ear-listen", "Listen", "We meet people in villages and towns to understand their real problems."), ("fa-bullhorn", "Raise the Voice", "We raise issues through memorandums, press conferences and rallies."), ("fa-people-group", "Organise", "District committees and wing in-charges build a strong ground network."), ("fa-check-double", "Deliver", "We keep the pressure on until the promise becomes reality.")]), 'alt') +
           two(32, "Priority for the Local Youth", ["Employment and education opportunities for the youth of Jharkhand must come first. Locality and Khatiyan-based policy is a matter of identity and fairness.", "We stand against arbitrary vehicle taxes and the burden of inflation on common families."], rev=True, bt=btn("Read the Manifesto", "manifesto.html", "bl")) +
           sec(sh("Questions About Our Mission", c=True) + faq([("What is the main goal of BAS?", "To be the voice of the poor, workers and farmers and to fight for justice, dignity and rights at every level."), ("What issues is BAS raising right now?", "Vehicle tax, inflation, employment, and Jharkhand’s locality (Khatiyan) policy."), ("Is BAS contesting elections?", "Yes. The party has announced it will field candidates on 50–60 assembly seats in Jharkhand.")])) + cta())
save('mission.html', 'about.html', 'Our Mission', mission)

# ---------------------------------------------------------------- LEADERSHIP
leader = (ph("Our Leadership", "The people steering the party", 52, "About Us · Our Leadership") +
          two(52, "Prakash Soni – National President", ["“Now it’s change, not promises. The poor’s right is our resolve.”", "Prakash Soni is from Hazaribagh (Jharkhand) and is the National President of the party. He has been consistently vocal on inflation, vehicle tax and local issues."], bt=btn("Watch His Videos", "videos.html", "bl")) +
          sec(sh("Our Office Bearers", c=True, sub="The team that works day and night for the party.") + f'<div class="lead4">{LEAD}</div>', 'alt') +
          sec(sh("Roles & Responsibilities", c=True) + cards([("fa-user-tie", "National President", "Sets the vision, leads the party and represents it before the nation."), ("fa-pen-ruler", "General Secretary", "Coordinates the organisation and keeps every committee in sync."), ("fa-sitemap", "Organisation Secretary", "Builds and strengthens state, district and block units."), ("fa-location-dot", "District President", "Leads the party’s work, programmes and members in the district.")], 'fg4')) +
          sec(sh("How the Organisation Is Built", c=True) + steps([("fa-flag", "National", "National President and central office."), ("fa-map", "State", "State-level organisation team for Jharkhand."), ("fa-city", "District", "District president, general secretary and wing in-charges."), ("fa-house-user", "Village & Booth", "Workers in every village and polling booth.")]), 'dark') +
          mapsec() +
          quote("Our leaders are workers first – they are among the people, every day.", "Bhartiya Azad Sena", 5) + cta())
save('leadership.html', 'about.html', 'Our Leadership', leader)

# ---------------------------------------------------------------- GALLERY
cat = {'photo': [5, 11, 13, 15, 17, 18, 28, 30, 32, 33, 34, 38, 40, 46, 47, 50, 51, 20, 21, 25, 49, 58, 59, 55, 56],
       'poster': [9, 10, 19, 29, 36, 37, 44, 45, 52, 42], 'press': [7, 14, 16, 22, 23, 24, 26, 27, 31, 39, 41, 43, 53, 54]}
def fig(c, n): return f'<figure class="rz" data-c="{c}" data-lb="{im(n)}"><img src="{im(n)}" alt="BAS {c}" loading="lazy"></figure>'
gallery = (ph("Photo Gallery", "Programmes, posters and press – moments that matter", 33, "Media Gallery · Photo Gallery") +
           sec(evslider('gev')) +
           sec(sh("All Photos", c=True, sub="Click any photo to view it full-size. Use the arrow keys to browse.") +
               '<div class="fl rv"><button class="on" data-f="all">All</button><button data-f="photo">Programmes</button><button data-f="poster">Posters</button><button data-f="press">Press</button></div><div class="mg">' +
               ''.join(fig(c, n) for c, l in cat.items() for n in l) + '</div>', 'alt') +
           statband([("fa-camera", 25, "+", "Programme photos"), ("fa-image", 10, "", "Posters & banners"), ("fa-newspaper", 14, "", "Press clippings"), ("fa-video", 6, "", "Videos")]) +
           sec(sh("From BAS TV", btn("All Videos", "videos.html", "y")) + vcards(3)) +
           sec(sh("In the Newspapers", btn("All Press", "press.html", "y"), ) + strip([43, 22, 24, 26]), 'alt') +
           sec(sh("Questions", c=True) + faq([("Can I use these photos?", f"For permission to use or share our photos, please contact us at {EMAIL}."), ("How do I send my own photos from an event?", f"WhatsApp them to {PH1} and our media team will review them.")])) + cta())
save('gallery.html', 'gallery.html', 'Photo Gallery', gallery)

# ---------------------------------------------------------------- VIDEOS
vids = (ph("BAS TV – Videos", "Press conferences, meetings, ceremonies and news coverage", 40, "Media Gallery · Videos") +
        sec(tvbox()) +
        sec(sh("All Programme Videos", c=True, sub="Tap a video to play it.") + vcards(6), 'alt') +
        sec(sh("On YouTube", c=True, sub="Watch our latest videos on YouTube.") + ytembeds()) +
        sec(sh("On Facebook", c=True, sub="Videos and posts from our official Facebook page.") + fbcards(), 'dark') +
        sec(sh("Follow & Share", c=True, sub="Share our videos with your family, friends and neighbours – every share spreads the message.") +
            f'<div class="bs rv" style="justify-content:center"><a class="b bl" href="https://youtu.be/{YT[0]}" target="_blank"><i class="fa-brands fa-youtube"></i> YouTube</a><a class="b bl" href="{fburl(*FB[0])}" target="_blank"><i class="fa-brands fa-facebook-f"></i> Facebook</a><a class="b y" href="{WA}" target="_blank"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a></div>', 'alt') +
        two(30, "Be Part of the Next Video", ["Our cameras are at every meeting, ceremony and rally. Join the party and be a face of the change you want to see."], bt=btn("Become a Member", "join.html", "y")) + cta())
save('videos.html', 'gallery.html', 'Videos', vids)

# ---------------------------------------------------------------- PRESS
NW = [(54, "Press", "Reaction of the National President", "The national president shared the party’s response in the newspapers."),
      (43, "Press", "50–60 candidates in Jharkhand", "BAS announces it will field candidates on 50–60 assembly seats in Jharkhand."),
      (22, "Press", "Memorandum to the Governor", "National President Prakash Soni submitted a memorandum to the Governor over vehicle tax."),
      (26, "Press", "Targeting inflation", "BAS raised its voice against inflation across the country, directed at the Centre and the state government."),
      (24, "Press", "One tax – not again and again", "Demand to the Governor for a single, fair vehicle tax."),
      (23, "Press", "Delegation meets the Governor", "Party delegation’s meeting and memorandum covered in the press.")]
press = (ph("Press Clippings", "Our voice in the newspapers", 22, "Media Gallery · Press Clippings") +
         sec(sh("Headlines", c=True, sub="Recent coverage of the party’s work and demands.") + '<div class="news">' + ''.join(f'<div class="nw rz"><div class="im" data-lb="{im(n)}"><img src="{im(n)}" alt="{t}" loading="lazy"></div><div class="t"><small>{c}</small><h3>{t}</h3><p>{d}</p></div></div>' for n, c, t, d in NW) + '</div>') +
         sec(sh("All Press Cuttings", c=True, sub="Click to read the full clipping.") + '<div class="mg">' + ''.join(fig('press', n) for n in cat['press']) + '</div>', 'alt') +
         statband([("fa-newspaper", 14, "", "Clippings in archive"), ("fa-landmark", 1, "", "Memorandum to Governor"), ("fa-flag", 50, "–60", "Seats announced"), ("fa-calendar", 2026, "", "Year in the news")]) +
         sec(sh("Timeline of Coverage", c=True) + vtl()) +
         two(40, "Press Conferences", ["From the central office, the party regularly addresses the press on public issues and its election plans for Jharkhand."], rev=True, bt=btn("Watch the Videos", "videos.html", "bl"), cls='alt') +
         sec(sh("Media Enquiries", c=True) + faq([("How can journalists contact BAS?", f"Please call {PH1} or {PH2}, or email {EMAIL}."), ("Where are press conferences held?", f"At our office – {ADDR} – and at venues announced in advance.")])) + cta())
save('press.html', 'gallery.html', 'Press Clippings', press)

# ---------------------------------------------------------------- SYMBOL
SY = [(37, "Bansuri (Flute) Symbol"), (45, "BAS – Bhartiya Azad Sena"), (42, "BAS Stickers")]
symbol = (ph("Election Symbol", "The symbols you will see on the ballot", 37, "Election Corner · Election Symbol") +
          sec(sh("Our Symbols", c=True, sub="Click any image to see it larger.") + '<div class="sym">' + ''.join(f'<div class="rz"><img src="{im(n)}" alt="{t}" loading="lazy" data-lb="{im(n)}"><h3>{t}</h3></div>' for n, t in SY) + '</div>') +
          two(36, "Scissors (Kainchi) Symbol", ["The East Singhbhum district committee poster shows the party’s “Kainchi” election symbol. Symbols may change from election to election."], rev=True, cls='alt') +
          sec(sh("Know Your Symbol", c=True) + steps([("fa-eye", "Look", "Find our symbol on the ballot paper or EVM."), ("fa-hand-point-up", "Press", "Press the button beside it."), ("fa-check-to-slot", "Confirm", "Check the slip and your choice."), ("fa-bullhorn", "Spread", "Tell your family and neighbours.")]), 'dark') +
          sec(sh("Posters & Banners", c=True) + strip([9, 10, 19, 44]), ) +
          statband([("fa-user-tie", 60, "+", "Seats targeted"), ("fa-calendar-check", 2015, "", "Registered"), ("fa-image", 10, "", "Posters"), ("fa-flag", 1, "", "Mission")]) +
          sec(sh("Symbol FAQs", c=True) + faq([("Which symbol does BAS use?", "Posters show the Bansuri (flute) and Kainchi (scissors) symbols. The official symbol for each election is as allotted by the Election Commission."), ("Where can I get stickers or posters?", f"Contact our office on {PH1} or {PH2}.")])) + cta())
save('symbol.html', 'symbol.html', 'Election Symbol', symbol)

# ---------------------------------------------------------------- MANIFESTO
manifesto = (ph("Manifesto", "Vachan Patra – our pledge to the people", 29, "Election Corner · Manifesto") +
             two(29, "Barkagaon Assembly Manifesto", ["“Khatiyan is my foundation to live. Without Khatiyan, there is no employment, no education and no recognition of Jharkhand’s locality.”", "Clear promises on employment, education, health and locality for every section of the constituency."], ck=["Employment for local youth", "Quality education", "Health services", "Locality & Khatiyan recognition"]) +
             sec(sh("Our Pledges", c=True, sub="What we promise – and will be held accountable for.") + cards([("fa-briefcase", "Employment", "Jobs for local youth first, fair wages for workers."), ("fa-graduation-cap", "Education", "Better schools and opportunities for every child."), ("fa-hospital", "Health", "Accessible healthcare for the poor and the elderly."), ("fa-wheat-awn", "Farmers", "Fair price for crops and protection of land rights."), ("fa-landmark", "Locality", "Khatiyan-based locality policy for Jharkhand."), ("fa-road", "Tax Relief", "End arbitrary vehicle taxes – one tax only.")], num=True), 'alt') +
             quote("Without Khatiyan there is no employment, no education, no recognition of Jharkhand’s locality.", "Barkagaon Manifesto", 29) +
             two(44, "Our Resolve for the People", ["For the poor, workers, farmers and youth – a resolve letter that is clear, honest and measurable. Inquilab Zindabad, Bharat Mata ki Jai."], rev=True, bt=btn("Join the Mission", "join.html", "bl")) +
             sec(sh("Promise Tracker", c=True, sub="We will publish progress on every pledge.") + steps([("fa-pen", "Promise", "Written, specific and public."), ("fa-people-roof", "Consult", "Shaped through village meetings."), ("fa-gears", "Act", "Work begins from day one."), ("fa-chart-line", "Report", "Regular updates to the people.")]), 'dark') +
             sec(sh("Manifesto FAQs", c=True) + faq([("Is this manifesto for a single seat?", "This manifesto is for Barkagaon assembly constituency; district and state-wide pledges are shared across all our candidates."), ("How can I suggest something?", f"Write to {EMAIL} or WhatsApp {PH1}.")])) + cta())
save('manifesto.html', 'symbol.html', 'Manifesto', manifesto)

# ---------------------------------------------------------------- JOIN
join = (ph("Become a Member", "Be part of the change", 32, "Get Involved · Become a Member") +
        sec(sh("Why Join BAS?", c=True, sub="Because change needs people – and people need a voice.") + cards([("fa-bullhorn", "A Real Voice", "Raise your local issues directly with the party."), ("fa-people-group", "A Strong Family", "Join thousands of workers in every district."), ("fa-seedling", "Grow With Us", "Opportunities to lead at village, block and district level."), ("fa-scale-balanced", "Fight for Justice", "Stand for the poor, workers and farmers.")], 'fg4')) +
        sec(sh("How to Join", c=True) + steps([("fa-pen-to-square", "Fill the Form", "Share your name and mobile number."), ("fa-qrcode", "Scan the QR & Pay", "Pay the membership amount with any UPI app."), ("fa-brands fa-whatsapp", "Confirm on WhatsApp", "Your details and payment are sent to our office."), ("fa-id-card", "Get Membership", "Our team calls you and confirms your membership.")]).replace('fa-solid fa-brands', 'fa-brands'), 'alt') +
        sec('<div class="cgrid">' + joinform('form rv') +
            f'<div class="rr"><img class="pic" src="{im(34)}" alt="Membership ceremony" style="border-radius:18px;height:100%;object-fit:cover;width:100%;box-shadow:var(--sh)"></div></div>') +
        two(30, "Membership Ceremonies", ["New comrades are welcomed with a joining ceremony at the office or in their own village. Watch some of our recent ceremonies."], rev=True, bt=btn("Watch Videos", "videos.html", "bl"), cls='alt') +
        sec(sh("Member FAQs", c=True) + faq([("Is there a membership fee?", f"Please contact our office on {PH1} for the latest details."), ("Can women and youth join?", "Absolutely. Everyone who believes in our values is welcome."), ("Can I volunteer without being a member?", "Yes – call or WhatsApp us and we will assign you work in your area.")])) +
        cta("Want to Support Us Financially?", "Your small contribution makes a big difference.", False))
save('join.html', 'join.html', 'Become a Member', join)

# ---------------------------------------------------------------- DONATE
donate = (ph("Donate", "Your support powers the movement", 11, "Get Involved · Donate") +
          sec(sh("Why Your Support Matters", c=True, sub="Bhartiya Azad Sena is a people’s party. Every contribution keeps our voice strong.") + cards([("fa-bullhorn", "Campaigns", "Rallies, press conferences and outreach."), ("fa-people-roof", "Organisation", "Meetings and committees at every level."), ("fa-print", "Awareness", "Posters, banners and materials."), ("fa-hand-holding-heart", "People’s Cause", "Helping our workers raise people’s issues.")], 'fg4')) +
          sec('<div class="dn"><div class="rr"><h2>Donate Online</h2><p>Fill the short form, then scan the QR code with <b>any UPI app</b> – PhonePe, Google Pay, Paytm, BHIM – and contribute any amount you wish. Every rupee goes into building the people’s movement.</p><p>After paying, send the payment screenshot on WhatsApp and we will share an acknowledgement.</p><p><b>Call / WhatsApp:</b> ' + PH1 + ' · ' + PH2 + '<br><b>Email:</b> ' + EMAIL + '</p><div class="bs" style="margin-top:22px"><a class="b y" href="' + WA + '" target="_blank"><i class="fa-brands fa-whatsapp"></i> WhatsApp Us</a>' + btn("Call Now","tel:+919304849114","bl") + '</div></div><div class="rl dcard">' + dform('form nb') + '</div></div>', 'alt') +
          sec(sh("Ways to Support", c=True) + cards([("fa-indian-rupee-sign", "Donate", "Contribute any amount you can."), ("fa-user-plus", "Become a Member", "Join and bring your friends."), ("fa-hands-helping", "Volunteer", "Give time in your area."), ("fa-share-nodes", "Spread the Word", "Share our videos and posts.")], 'fg4')) +
          sec(sh("How It Works", c=True) + steps([("fa-phone", "Contact", "Call or WhatsApp us."), ("fa-qrcode", "Scan QR", "Scan the UPI QR on this page."), ("fa-indian-rupee-sign", "Contribute", "Pay any amount securely."), ("fa-receipt", "Receipt", "Get an acknowledgement.")]), 'dark') +
          quote("A small contribution from every worker, a big change for the nation.", "Bhartiya Azad Sena", 11) +
          sec(sh("Donation FAQs", c=True) + faq([("Is online payment available?", "Yes. Scan the UPI QR on this page with any UPI app (PhonePe, Google Pay, Paytm, BHIM) and pay any amount."), ("Will I get a receipt?", "Yes, we provide an acknowledgement for every contribution."), ("Who do I talk to?", f"Call {PH1} or {PH2}.")]), 'alt') + cta("Become a Member Too", "Join the movement – because change needs both support and people."))
save('donate.html', 'donate.html', 'Donate', donate)

# ---------------------------------------------------------------- CONTACT
contact = (ph("Contact Us", "We are here to listen", 17, "Get Involved · Contact Us") +
           sec(sh("Get in Touch", c=True) + f'<div class="ci"><div class="rv"><i class="fa-solid fa-location-dot"></i><h3>Address</h3><p>{ADDR}<br>PIN {PIN}</p></div>'
               f'<div class="rv"><i class="fa-solid fa-phone"></i><h3>Phone</h3><p><a href="tel:+919304849114">{PH1}</a><br><a href="tel:+919031274894">{PH2}</a></p></div>'
               f'<div class="rv"><i class="fa-brands fa-whatsapp"></i><h3>WhatsApp</h3><p><a href="{WA}" target="_blank">{PH1}</a><br><a href="https://wa.me/919031274894" target="_blank">{PH2}</a></p></div>'
               f'<div class="rv"><i class="fa-solid fa-envelope"></i><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div></div>') +
           sec('<div class="cgrid">' + contactform("Message from website – Bhartiya Azad Sena") + '<div class="mapf rr"><iframe title="Map" loading="lazy" src="https://maps.google.com/maps?q=Barkagaon%2C%20Hazaribagh%2C%20Jharkhand%20825311&output=embed"></iframe></div></div>', 'alt') +
           sec(sh("Office Hours", c=True) + cards([("fa-clock", "Open Daily", "9:00 am – 6:00 pm"), ("fa-headset", "Call Anytime", f"{PH1}"), ("fa-bolt", "Quick Reply", "WhatsApp messages are answered fastest.")])) +
           two(40, "Visit Our Office", [f"Come and meet us at {ADDR} – {PIN}. Our team is happy to listen to your issues, suggestions and ideas."], rev=True, bt=btn("Become a Member", "join.html", "y"), cls='dark') +
           sec(sh("Follow Us", c=True) + f'<div class="bs rv" style="justify-content:center"><a class="b bl" href="https://youtu.be/{YT[0]}" target="_blank"><i class="fa-brands fa-youtube"></i> YouTube</a><a class="b bl" href="{fburl(*FB[0])}" target="_blank"><i class="fa-brands fa-facebook-f"></i> Facebook</a><a class="b y" href="{WA}" target="_blank"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a></div>') +
           sec(sh("Common Questions", c=True) + faq(FAQ_GEN), 'alt') + cta())
save('contact.html', 'contact.html', 'Contact Us', contact)
print("built")
