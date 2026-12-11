# Rebuilds the HTML pages. Edit SITE or content here, then run: python3 build.py
import json, pathlib
SITE="https://YOUR-DOMAIN.example"  # CANONICAL URL PLACEHOLDER
OUT=pathlib.Path(__file__).parent/"site"
MAPS="https://maps.google.com/maps?cid=13962256701896235379"
NAV=[("index","Home"),("services","Services"),("about","About"),("first-visit","First visit"),("contact","Contact")]
SCHEMA={"@context":"https://schema.org","@type":"Physiotherapy","name":"M C S Physio Clinic","url":SITE,"telephone":"+919790850849","hasMap":MAPS,
"address":{"@type":"PostalAddress","streetAddress":"No.80/1, Paddy Field Road, Chinnaiyan Colony, Perambur","addressLocality":"Chennai","addressRegion":"Tamil Nadu","postalCode":"600011","addressCountry":"IN"},
"openingHours":["Mo-Sa 09:00-21:00","Su 09:00-14:00"]}
def page(slug,title,desc,body,root=""):
    url=SITE+"/"+("" if slug=="index" else slug+".html")
    nav="".join(f'<a href="{root}{s}.html"{" aria-current=page" if s==slug else ""}>{n}</a>' for s,n in NAV)
    robots='<meta name="robots" content="noindex">' if slug in("404","thank-you") else ""
    (OUT/f"{slug}.html").write_text(f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{robots}<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<link rel="icon" href="{root}assets/images/favicon.svg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Instrument+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="{root}css/styles.css"><script type="application/ld+json">{json.dumps(SCHEMA)}</script></head><body>
<header><div class="wrap bar"><a class="logo" href="{root}index.html">M C S Physio Clinic</a><button class="menu" aria-label="Menu" aria-expanded="false"><i data-lucide="menu"></i></button><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap grid"><div><b>M C S Physio Clinic</b><p>No.80/1, Paddy Field Road, Chinnaiyan Colony, Perambur, Chennai 600011</p></div>
<div><b>Hours</b><p>Mon to Sat: 9 am to 9 pm<br>Sunday: 9 am to 2 pm</p></div>
<div><b>Contact</b><p><a href="tel:+919790850849">097908 50849</a><br><a href="{MAPS}">Directions</a><br><a href="{root}privacy.html">Privacy</a></p></div></div></footer>
<div class="dock"><a class="btn line" href="tel:+919790850849"><i data-lucide="phone"></i> Call</a><a class="btn" data-wa href="{root}contact.html">WhatsApp</a></div>
<script defer src="https://cdn.jsdelivr.net/npm/lucide@0.383.0/dist/umd/lucide.min.js"></script><script defer src="{root}js/main.js"></script></body></html>''')
def head(h,p): return f'<section class="hero"><div class="wrap"><h1>{h}</h1><p>{p}</p></div></section>'
def sec(inner,cls=""): return f'<section class="{cls}"><div class="wrap">{inner}</div></section>'
def cards(items): return '<div class="grid">'+"".join(f'<article class="card"><i data-lucide="{i}"></i><h3>{h}</h3><p>{p}</p></article>' for i,h,p in items)+'</div>'
S=[("activity","Back and neck pain","Low back pain, sciatica, spondylosis and posture problems."),
("bone","Joint care","Knee arthritis, frozen shoulder, tennis elbow and heel pain."),
("heart-pulse","Post-surgery and fracture","Rehabilitation after knee or hip replacement and fractures."),
("brain","Neuro rehabilitation","Stroke recovery, balance and walking practice."),
("dumbbell","Sports injuries","Sprains, strains and tendon problems."),
("users","Seniors and children","Geriatric and paediatric physiotherapy.")]
cta=sec('<h2>Ready to book?</h2><a class="btn" href="contact.html">Request an appointment</a>',"soft")
page("index","Physiotherapist in Perambur, Chennai | M C S Physio Clinic","Physiotherapy in Perambur with a female physiotherapist. Pain relief and rehabilitation, open 7 days.",
 '<section class="hero"><div class="wrap split"><div><h1>Physiotherapy close to home in Perambur</h1><p>Care led by Mrs. Tamil Arasi, with a female physiotherapist for women and senior citizens.</p><a class="btn" href="contact.html">Request an appointment</a><p><b>5.0 ★</b> from 61 Google reviews<br><b id="open"></b></p></div><img src="assets/images/movement.svg" width="480" height="400" alt="Illustration of a person stretching both arms overhead"></div></section>'
 +sec('<h2>What we treat</h2>'+cards(S[:3])+'<p><a href="services.html">See all services</a></p>')
 +sec('<blockquote>“Really treatment good and effective and feels better as compared before.”</blockquote><p>Narendar M, Google review</p>',"soft")+cta)
page("services","Physiotherapy Services in Perambur | M C S Physio Clinic","Back, neck and joint pain, stroke, sports injury and post-surgery physiotherapy in Perambur.",
 head("Our services","Treatment is chosen after an assessment.")+sec(cards(S))+sec('<h2>Therapies we use</h2><p>Manual therapy, therapeutic exercise, IFT, TENS, ultrasound and traction.</p>')+cta)
page("about","About Mrs. Tamil Arasi | M C S Physio Clinic","Meet the female physiotherapist leading M C S Physio Clinic in Perambur, Chennai.",
 head("About the clinic","M C S Physio Clinic is led by Mrs. Tamil Arasi, an experienced female physiotherapist.")+sec('<h2>Who we help</h2><p>Dedicated care for women and senior citizens, and physiotherapy for patients from Perambur, Kolathur, Jamalia, Vyasarpadi and Otteri.</p>')+cta)
page("first-visit","Your First Physiotherapy Visit | M C S Physio Clinic","What happens at your first physiotherapy appointment and what to bring.",
 head("Your first visit","Three simple steps.")+sec(cards([("message-circle","1. Tell us","What hurts and what has become hard to do."),("search","2. Assessment","We check how you move. Bring reports and scans."),("clipboard-check","3. Plan","We explain our findings and agree on next steps.")]))
 +sec('<h2>Questions</h2><details><summary>Is there a female physiotherapist?</summary><p>Yes. Mrs. Tamil Arasi leads the clinic.</p></details><details><summary>Are you open on Sunday?</summary><p>Yes, 9 am to 2 pm.</p></details>')+cta)
opts="".join(f"<option>{o}</option>" for o in ["Back or neck","Knee or shoulder","Stroke recovery","After surgery","Other"])
page("contact","Book an Appointment | M C S Physio Clinic Perambur","Request a physiotherapy appointment in Perambur or call the clinic.",
 head("Request an appointment","The clinic will contact you to confirm a time.")+sec(f'''<div class="split"><form name="appointment" method="POST" action="/thank-you.html" data-netlify="true" netlify-honeypot="bot-field" class="card">
<input type="hidden" name="form-name" value="appointment"><p hidden><label>Leave empty <input name="bot-field"></label></p>
<label>Name<input name="name" required autocomplete="name"></label><label>Mobile number<input name="phone" type="tel" required pattern="[0-9+ ]{{10,15}}" autocomplete="tel"></label>
<label>Preferred date<input name="date" type="date"></label><label>Concern<select name="concern">{opts}</select></label>
<button class="btn">Send request</button><p>By sending, you agree to our <a href="privacy.html">privacy note</a>.</p></form>
<div><h2>Find us</h2><p>No.80/1, Paddy Field Road, Chinnaiyan Colony, Perambur, Chennai 600011</p><p><a class="btn line" href="{MAPS}">Get directions</a></p></div></div>'''))
page("thank-you","Request Sent | M C S Physio Clinic","Your appointment request was sent.",head("Request sent","The clinic will contact you to confirm. Your appointment is not booked until then."),"/")
page("privacy","Privacy | M C S Physio Clinic","How appointment request details are used.",head("Privacy","The details you enter in the form are used to contact you about your appointment. They are processed through Netlify, our hosting provider. Call the clinic to ask for them to be deleted."))
page("404","Page Not Found | M C S Physio Clinic","This page does not exist.",head("Page not found",'<a href="/index.html">Go to the home page</a>'),"/")
urls="".join(f"<url><loc>{SITE}/{'' if s=='index' else s+'.html'}</loc></url>" for s in [n[0] for n in NAV]+["privacy"])
(OUT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
