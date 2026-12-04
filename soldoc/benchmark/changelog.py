"""What changed on the Sthenara site build, and when (owner's request, 4 Dec 2026).

Shown in both reports as "What changed, and when". Dates are the day each change was made on the dev branch
(Sthenara_FE, not deployed). 2 and 3 December come from the git history and the dates already recorded in the
report data; 4 December from the work that day. Newest day first; within a day, roughly in the order made.
Kinds: Added, Changed, Removed, Fixed.
"""
import datetime

_DAYS = [
    ("2026-12-04", [
        ("Added", "Home", "\"How a stay works\": an interactive three-step guide, placed between Where you'll stay and Before you go."),
        ("Added", "Home", "A Sthenara statement under the hero, in the logo's typeface: \"A new way to stay in cabins on wheels across the Philippines\"."),
        ("Added", "Places", "Five setting pages (/places/<setting>: Highlands, Coast, Farms and fields, Forest and water, On the road), opened from the concept strip."),
        ("Added", "Privacy", "A privacy notice page (/privacy, draft for review), a short notice under every form, and a footer link (Data Privacy Act, RA 10173)."),
        ("Added", "Policies", "The senior citizen and PWD discount (20% off their share, no VAT; RA 9994 and RA 10754) on the /book check step, its terms box and the /before-you-go policy table."),
        ("Added", "Gift a stay", "/gift: four amounts, a short form that becomes a message, three steps, and plain terms with no expiry (Gift Check Act, RA 10962)."),
        ("Added", "Reviews", "A reviews block on every location and cabin type page (\"No reviews yet\" until checked reviews exist), Write a review (saved as pending, shown only after it is checked), and a Guest reviews band on the home page."),
        ("Added", "Reviews", "Example reviews, labelled Example: three at first, then thirty (2 to 5 stars, averaging 4.4, replies under the low ones), six shown at a time with a Show more button."),
        ("Added", "Search", "Accommodation structured data (LodgingBusiness and Accommodation, confirmed facts only), and each location and cabin type page's own meta description and share image."),
        ("Added", "Locations", "A departure-city filter (From Manila, Cebu, Davao, Cagayan de Oro, Baguio), then region and city in one filter bar of two dropdowns."),
        ("Added", "Map", "The map provider switchable by environment key (osm, stadia, maptiler); zoom with Ctrl or ⌘ + scroll and with the + and − keys; pinch zoom ready for Leaflet 2."),
        ("Added", "Navigation", "Previous and next between cabin types and between locations, with View all at either end."),
        ("Added", "Photos", "Four new photos for each cabin type (gallery, cards, share image), and a new home hero: the Panorama on a ridge above the clouds."),
        ("Added", "Quality", "An accessibility pass on all 32 pages (no axe-core violations; contrast, keyboard, focus, alt text) and end-to-end tests for the Book, Groups and Host forms (14 Playwright tests)."),
        ("Changed", "Home", "Sthenara at a glance moved above How a stay works and re-laid out like the BaseCamp site; real 1, 10 and ₱4,500 figures; a softer headline: \"A cabin on wheels, set where the view is.\""),
        ("Changed", "Cards", "The whole cabin and location card opens its page; the default drive line left the location cards; each location card's map is now a small inset on its photo."),
        ("Changed", "Home", "The hero words back on the left."),
        ("Changed", "Images", "The last six concept JPGs converted to WebP (2.1 MB to 1.1 MB); the image size guide written into the brand kit."),
        ("Changed", "Footer", "Contact labels in small capitals above each value; links in two short columns, Plan your stay and Sthenara."),
        ("Changed", "Trip times", "Some drive times lengthened after a fact check (Itogon 6 to 7 hours from Manila, Liwliwa 4 to 5, Baler 5 to 7, Osmeña Peak 3 to 4 from Cebu)."),
        ("Removed", "Home", "\"The stay in short\" picture cards."),
        ("Removed", "Locations", "\"The cabin\" block at the end of each location page (replaced by previous and next)."),
        ("Removed", "Tried and reverted", "At the owner's request: a 360° view on the cabin pages, whole-photo framing with blurred edges, and a 4:3 cabin gallery."),
        ("Fixed", "Accessibility", "Hero text contrast (fade strengthened to 4.5:1 over the photo), a clear focus outline on the /locations filter, arrow keys on the gift amounts and group packages, and heading order on /locations and /the-cabin."),
    ]),
    ("2026-12-03", [
        ("Added", "Cabins", "Five cabin types, all on wheels, each with its own page and to-scale floor plan (/the-cabin/<type>)."),
        ("Added", "Locations", "Ten sites across Luzon, the Visayas and Mindanao on real maps (Leaflet, OpenStreetMap): the first site and nine planned areas, each with its own page and every detail filled with a sample."),
        ("Added", "About", "A 30-image concept gallery with a setting filter and a full-screen viewer."),
        ("Added", "Groups", "Clickable packages: choosing one switches guests per cabin, price per guest, minimum stay and the other rules."),
        ("Added", "Site", "Copy protection on every page except form fields, the inquiry reference and contact details."),
        ("Changed", "Locations", "Large cards two to a row with bigger photos (number badges removed); a large map on each location page; Book only in the header."),
        ("Removed", "The cabin", "The Rates section with the weekday offer, and the country-wide map on /locations; the jump links on Before you go."),
    ]),
    ("2026-12-02", [
        ("Added", "Site", "First build of the site: home, the cabin, locations, location page, book, before you go, groups, about and host."),
        ("Added", "Content", "The content model with realistic samples where the owner's facts are still open, and the Sample tags hidden on the site."),
        ("Added", "Inquiries", "Working Book and Groups inquiries, saved by the site's own API with a reference for the guest."),
        ("Added", "Brand", "The Sthenara logo and the concept images, including the towable cabin gallery."),
        ("Fixed", "Copy and accessibility", "A first copy and accessibility review applied across the pages."),
    ]),
]


def _label(iso: str) -> str:
    d = datetime.date.fromisoformat(iso)
    return f"{d.strftime('%A')} {d.day} {d.strftime('%B %Y')}"


CHANGELOG = {
    "intro": "Every change to the site build, by the day it was made (dev branch, not live yet). Newest first.",
    "days": [
        {"date": iso, "label": _label(iso), "items": [{"kind": k, "area": a, "text": t} for k, a, t in items]}
        for iso, items in _DAYS
    ],
}
