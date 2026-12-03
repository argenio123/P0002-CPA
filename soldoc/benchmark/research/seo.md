# Search basics: Marriott brand benchmark

Checked 2026-12-01 with `seo_check.py`, which reads only the HTML the server sends (raw data in `seo.json`). Titles were read from the server HTML with plain curl. Two titles came from a WebFetch read because marriott.com returns 403 to plain curl, and they are marked. No speed tests were run, and bot protection was not bypassed.

Columns: status | title | description | canonical | share image (og:image) | h1 count | structured data (JSON-LD) types | sitemap URL count

## Per site

- https://www.ritzcarlton.com | 200 | "The Ritz-Carlton - Luxury Hotels & Resorts" | desc yes | canonical yes | share image MISSING | h1 0 | JSON-LD none | sitemap none (/sitemap.xml 301 then 404)
- https://www.ritzcarlton.com/en/reserve | 301 to /en/reserve/ then 200 | "Ritz-Carlton Reserve" | desc MISSING | canonical yes | share image MISSING | h1 1 | JSON-LD none | sitemap none (301 then 404)
- https://www.designhotels.com | 200 | title not captured (plain curl and WebFetch both got 403) | desc yes | canonical yes | share image yes | h1 1 | JSON-LD none | sitemap 1,671 URLs
- https://www.trailborn.com | 200 | "Trailborn | Boutique Hotels & Resorts in the Great Outdoors" | desc yes | canonical yes | share image yes | h1 0 | JSON-LD Organization, Hotel, ContactPoint | sitemap 20 URLs (index of 2)
- https://www.citizenm.com | 301 to https://www.marriott.com/brands/citizenm.mi then 200 | "citizenM - Modern Hotels in Iconic Cities Worldwide" (via WebFetch) | desc yes | canonical yes | share image MISSING | h1 1 | JSON-LD Brand, Organization | sitemap none (404 on marriott.com/sitemap.xml)
- https://www.whotels.com | 301 to https://whotels.com/ then 200 | "W Hotels | Luxury Lifestyle Hotels - W Hotels" | desc yes | canonical yes | share image MISSING | h1 5 | JSON-LD WebPage, ReadAction, BreadcrumbList, ListItem, WebSite, SearchAction, EntryPoint, PropertyValueSpecification | sitemap 1,397 URLs (index of 10)
- https://westin.marriott.com | 301 to https://www.marriott.com/brands/westin.mi then 200 | "Westin Hotels & Resorts | Luxury Wellness Hotels" (via WebFetch) | desc yes | canonical yes | share image MISSING | h1 1 | JSON-LD Brand, Organization | sitemap none (404)
- https://tributeportfolio.marriott.com | FAILED: DNS lookup error (ENOTFOUND), the host does not exist. The real site is the hyphenated host below.
- https://tribute-portfolio.marriott.com | 200 | "A Family of Independent Hotels | Tribute Portfolio Hotels & Resorts" | desc yes | canonical yes | share image MISSING | h1 1 | JSON-LD WebPage, ReadAction, BreadcrumbList, ListItem, WebSite, SearchAction, EntryPoint, PropertyValueSpecification | sitemap not counted (request timed out)
- https://www.stregis.com | 301 to https://st-regis.marriott.com/ then 200 | "Experience 5-star Luxury | St. Regis Hotels & Resorts" | desc yes | canonical yes | share image MISSING | h1 1 | JSON-LD same 8-type set as W | sitemap 280 URLs (index of 1)
- https://www.marriottvacationclubs.com | 200 | "Timeshare Resorts and Vacation Clubs | The Marriott Vacation Clubs" | desc yes | canonical yes | share image yes | h1 1 | JSON-LD Corporation, Person, ImageObject, Organization, Place, PostalAddress, ContactPoint | sitemap 208 URLs
- https://www.editionhotels.com | 200 | "EDITION Hotels | A Unique Collection of Luxury Boutique Hotels" | desc yes | canonical yes | share image MISSING | h1 1 | JSON-LD CollectionPage, BreadcrumbList, ListItem, WebSite, SearchAction, EntryPoint, PropertyValueSpecification, Organization | sitemap index lists 213 child sitemaps, but 0 URLs were counted from them
- https://jw-marriott.marriott.com | 200 | "Luxury Hotels & Resorts: Mindful Experiences | JW Marriott" | desc yes | canonical yes | share image MISSING | h1 20 | JSON-LD same 8-type set as W | sitemap none (403)
- https://the-luxury-collection.marriott.com | 200 | "Discover Luxury Hotels & Resorts | The Luxury Collection" | desc yes | canonical yes | share image MISSING | h1 33 | JSON-LD same 8-type set as W | sitemap none (403)
- https://autograph-hotels.marriott.com | 200 | "Autograph Collection Hotels | Premium Marriott Hotels" | desc yes | canonical yes | share image MISSING | h1 23 | JSON-LD same 8-type set as W, without ReadAction | sitemap none (403)

## Errors and redirects

- https://tributeportfolio.marriott.com: the host name does not exist (DNS ENOTFOUND). The brand lives at https://tribute-portfolio.marriott.com, so the input URL was wrong. The corrected host was checked and added to `seo.json`.
- https://www.citizenm.com and https://westin.marriott.com: both permanently redirect (301) to marriott.com/brands/*.mi pages. These brands no longer have their own sites. They share marriott.com's sitemap, which returns 404 at /sitemap.xml.
- https://www.stregis.com redirects (301) to st-regis.marriott.com. https://www.whotels.com redirects (301) to whotels.com without the www.
- https://www.ritzcarlton.com/en/reserve redirects (301) to the same path with a trailing slash.
- Sitemaps on the *.marriott.com brand subdomains (JW Marriott, Luxury Collection, Autograph) return 403. That is most likely bot protection, so a missing count does not prove there is no sitemap. The Tribute sitemap timed out.
- https://www.designhotels.com and marriott.com return 403 to plain curl and WebFetch, but the checker's request got through. The Design Hotels title was therefore not recorded. Bot protection was not bypassed.

## Pages with 0 h1: are headings drawn by script?

- https://www.ritzcarlton.com: no. The page is server-rendered by Adobe Experience Manager (/etc.clientlibs), and the string "h1" does not appear anywhere in the HTML, scripts included. The visible headline ("The Season of Celebration") is a styled `<div>`, and the other headings are `<h2>` or `role="heading" aria-level="2"`. Real browsers, search engines and screen readers all see no main heading. This is a genuine gap, not a measurement artefact.
- https://www.trailborn.com: no. The page is server-rendered WordPress (wp-content). The hero line "The Official Hotel of the Great Outdoors(TM)" is a plain `<div class="home-video-leadspace__text">`. Below it the page uses `<h2>`, `<h3>` and many `<h6>`. No h1 exists in any form, so this is also a genuine gap.

## Patterns

- Weak spots: almost every Marriott-platform page has no og:image share image. JW Marriott, Luxury Collection and Autograph put 20 to 33 `<h1>` tags on one page. Ritz-Carlton has no h1, no structured data and no sitemap. Ritz-Carlton Reserve has no meta description.
- Worth copying: Trailborn is the only site that marks up its homepage with the `Hotel` type, alongside `Organization` and `ContactPoint`. The Marriott brand template adds `WebSite` + `SearchAction` (sitelinks search box) and `BreadcrumbList`. Marriott Vacation Clubs adds `PostalAddress` and `Place`.
