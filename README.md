# M C S Physio Clinic website

## Run locally
    python3 -m http.server 8000 --directory site
Open http://localhost:8000. The form only submits on Netlify.

## Deploy to Netlify
1. Either drag the `site` folder onto https://app.netlify.com/drop, or push this project to Git and import it (netlify.toml sets the publish folder; no build command needed).
2. In the Netlify project, open Forms and enable form detection, then redeploy.
3. Submit a test request. It should appear under Forms > appointment.
4. In Netlify's form notification settings, add an email notification for the clinic.
Spam protection uses the hidden `bot-field` honeypot.

## Before going live
- WhatsApp: set WHATSAPP_NUMBER in site/js/main.js. The Google profile lists 097908 50849; confirm it is on WhatsApp.
- Domain: set SITE in build.py and run `python3 build.py` (updates canonicals, sitemap, robots, schema).
- Get permission for the quoted review. The 5.0 / 61 rating is as of 11 Dec 2026 and does not auto-update.
- Confirm the privacy wording with the clinic.

## Editing
Header, footer and page text live in build.py. Rebuilding overwrites the HTML files.

## Photos
Put compressed WebP files in site/assets/images, with width, height and alt text; add loading="lazy" below the first screen.
