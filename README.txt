Educo website: notes for Pijus
==============================
Plain static site: HTML, CSS, a little JavaScript. No WordPress, no database.
No request goes to Google or any other third party until a visitor clicks a video or map link.

Quick start (10 minutes)
1. Unzip. Open index.html in a browser to see the site.
2. Run: python check.py      (finds any broken local link or missing file)
3. Upload everything to the host. Point educo.ie at it with HTTPS.
4. Set up the redirects in redirects.txt.

Edit once a year
1. Open build.py. The data sits at the top: SCHOOLS, PAST, PHOTOS, VIDEOS, REPORTS.
2. Run: python build.py   (Python 3, nothing to install)
3. Run: python check.py
4. Upload the changed files.

Photos
- Put the file in img/. Add one line to PHOTOS: file, school id, caption, place, year.
- Region and state come from the school id. They drive the region filter and the Map link.
- Each school page shows its own photos. The Photos and videos page shows all of them.

Videos
- Add one line to VIDEOS: platform, id, title, region, date, length, school ids.
- Each video is a plain link to YouTube or Vimeo. It opens in a new tab. All 11 were checked on 7 December 2026.

Reports
- Put each PDF in reports/ with the file name listed in REPORTS. A yellow note shows for each missing file.
- Copy the old PDFs from the addresses in the yellow notes BEFORE the French server closes.

Old photos
- 23 photos sit in educo.ie/wp-content/uploads/photo-gallery/. They have no captions.
  Copy them to img/archive/ before the server closes. Add one PHOTOS line each.

Redirects
- redirects.txt lists every old educo.ie address and its new page. Set up 301 redirects.

Yellow highlights
- Each yellow note needs an answer from Grattan or a file from you. Search build.py for "todo".
- The site is ready to go live when check.py shows 0 broken links and Grattan has cleared the yellow notes.

Planned next: a dashboard page. It will read one master spreadsheet of school figures and rebuild with python build.py.

Search engines and AI answers (SEO and GEO)
- Set BASE at the top of build.py to the live address (www.educo.ie or educo.ie). Run python build.py.
- build.py writes sitemap.xml, robots.txt and llms.txt. Upload them to the site root.
- Each page has a canonical link, Open Graph tags and JSON-LD data. The home page has the charity record. The donate page has a questions section with FAQ data.
- After going live, add educo.ie to Google Search Console and Bing Webmaster Tools. Submit sitemap.xml.

Forms (Tally, no hosting needed)
- Tax relief and PPS number: https://tally.so/r/ArdqJN
- Gift receipt: https://tally.so/r/8NK60o
