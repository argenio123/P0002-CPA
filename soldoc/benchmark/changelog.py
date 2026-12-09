"""What changed on the Sthenara site build, and when (owner's request, 4 Dec 2026).

Shown in both reports as "What changed, and when". Dates are the day each change was made on the dev branch
(Sthenara_FE, not deployed). 2 and 3 December come from the git history and the dates already recorded in the
report data; 4, 7 and 9 December from the work those days. Newest day first; within a day, roughly in the order made.
Kinds: Added, Changed, Removed, Fixed.
"""
import datetime

_DAYS = [
    ("2026-12-09", [
        ("Added", "Home", "The hero stays pinned under the header while the statement slides up over it like a curtain, and slides back down on the way up, as on the BaseCamp home page; the hero words replay when it is back in view."),
        ("Added", "Home", "Four setting cards under the statement (Highlands, Coast, Farms and fields, Forest and water): tall concept photos with the setting's name; on hover the photo darkens and the setting's short line rises in; each opens its /places page."),
        ("Changed", "Header", "Clicking the Sthenara name goes straight to the top of the home page, with no scrolling animation."),
        ("Changed", "Home", "Guest reviews as a strip of cards that keeps drifting sideways (it does not stop on hover), running to the right edge of the screen, with a \"Read the reviews\" link."),
        ("Changed", "Home", "The four setting photos under the statement made bigger, so the statement and the photos fill one screen; the labels are unchanged."),
        ("Changed", "Home", "Where you'll stay shows five site cards and a \"See all the locations\" link."),
        ("Added", "Locations", "\"How far do you want to go?\" (under 3 hours, half a day, a flight away) with Dates and an \"Ask about a stay\" button that opens /book with the dates filled in."),
        ("Added", "Forms", "Dropdowns and a date calendar in the Sthenara look in place of the browser's own: white rounded lists with a tick on the chosen option, and a month calendar that marks the nights between the two dates."),
        ("Added", "Locations", "A full-screen 3D map of all ten areas (satellite view over real ground heights, tilted), from the top of the section down to the footer."),
        ("Added", "Locations", "Clicking a dot on the map flies down to the area while circling round it, then opens the site's card over the map; the map keeps slowly circling until touched. A click on the map or outside it, Escape or the card's X closes it."),
        ("Added", "Locations", "The filter inside the map, top left, stacked, as frosted glass: hidden at first, opened and closed with a filter button under the zoom buttons, and closed by a click on the map, fading in and out."),
        ("Changed", "Locations", "Two dropdowns, Island group (Luzon, Visayas, Mindanao) and Region (only the regions of the chosen group, e.g. CALABARZON, Central Visayas), in place of the departure city. Every choice moves the 3D map to frame the matching areas and dims the rest."),
        ("Changed", "Privacy", "The list of map services names Amazon Web Services, which supplies the ground heights for the 3D map."),
        ("Removed", "Locations", "The departure-city filter (\"Travelling from\"), the region filter, and the card list under the map on /locations: each site's card now opens from its dot. The home page keeps its cards."),
        ("Removed", "Tried and reverted", "At the owner's request: a trip finder and then a stay search bar on the home hero (both moved to /locations), a six-field filter in two rows, a map beside the card list, and a single combined Where list."),
        ("Removed", "Locations", "The three distance choices (under 3 hours, half a day, a flight away) from \"How far do you want to go?\", which stays as the heading of the map's filter."),
        ("Changed", "Locations", "Every dot on the 3D map in one colour; the open site's own colour was dropped (its card and screen-reader name still say it is open)."),
        ("Changed", "Photos", "One photo style: the same warm colour grade baked into every concept image, and one crop shape per kind of slot: cards 3:2, tall tiles 4:5."),
        ("Added", "Home", "\"How we look after you\": four promises from the existing terms (nothing to pay to ask, rebooking for a typhoon, when you hear back, the senior and PWD discount), on the home page and above the /book form."),
        ("Added", "Locations", "\"A day here\" on each location page: a morning, an afternoon and an evening at the site, from its own nearby places and food."),
        ("Changed", "Layout", "Full-width sections: the cabin and site cards, the scenery strip, Where you'll find it and the reviews run across the screen (up to 1,920 px) instead of the centre column."),
        ("Removed", "Site", "The light sweep over photos on hover, on every page."),
        ("Added", "Cabin types", "On wheels and What's included on one screen on every cabin type page: the trailer facts and photo above, a plain four-icon row below (linen, toiletries, kitchen kit, drinking water), fitted to the screen without scrolling."),
        ("Changed", "Reviews", "Each review reads photo and name, where they stayed, the stars, then the words; two reviews to a row on large screens."),
        ("Changed", "Cards", "Cabin cards without the fact chips (sleeps, floor area, bed); the home page's wide cabin card is shorter with its words centred, and the home page's cabin cards show no prices."),
        ("Added", "Locations", "A live panel on each location page's map: the site's clock in Philippine time, the weather now (Open-Meteo, refreshed every 10 minutes), today's sunrise and sunset worked out for the site, where the sun is in the day, and a count-down to the next sunrise or sunset."),
        ("Added", "Locations", "A layers button on the 3D map for Map, Satellite or Terrain (as on the location pages' maps), and a full-screen button."),
        ("Removed", "Tried and reverted", "At the owner's request: a side-by-side comparison of the five cabin types on /the-cabin, built and removed the same day."),
        ("Fixed", "Accessibility", "The small maps on the site cards no longer carry the same \"Map\" name as the big map, so screen readers hear one map region per map."),
        ("Changed", "Locations", "The 3D map on /locations opens on the street map; Satellite and Terrain stay one tap away in the layers button."),
        ("Removed", "Before you go", "The row of topic links under the question search box (The cabin, Booking and paying, Changes and weather, Getting there, House rules); the topic headings over the questions stay."),
    ]),
    ("2026-12-07", [
        ("Added", "Home", "The hero is a five-photo slideshow that crossfades every 7 seconds, with one long sentence under the headline (no pause button or dots, at the owner's request)."),
        ("Changed", "Heroes", "Every page has a short hero in one shared layout, with new headlines: \"Your cabin on wheels\", \"Your next view\", \"Ready for your stay\", \"Your group, one site\" and \"Built to move\"; the figures strip under the heroes was removed."),
        ("Changed", "Cards", "Cabin and site cards: bigger photos, the first card featured, photos wipe open, a light sweep on hover, a moving arrow, a full-width \"See the cabin\" / \"See the site\" button and a smaller map inset."),
        ("Changed", "Home", "Concept strip cards about twice the size, each with a short line and opening its setting page; \"Before you go\" as four link cards; the \"Hold and drag\" hint removed."),
        ("Changed", "Cabin types", "Each type page: a home-style hero, a one-line statement, Inside and the floor plan in one plain section that fits one screen, and a full-screen gallery with a short description under each photo and a grey loading shimmer."),
        ("Changed", "The cabin", "\"The cabin can move\" as a full-width dark band over a cabin photo with a short description; the same band on every location page."),
        ("Changed", "Locations", "Location pages open on the site's own photo; a slim one-row site bar with a Terms dropdown appears after the hero; shorter fact-strip values."),
        ("Changed", "Before you go", "Terms in short, simple words that fit one screen; arrival as a timeline; packing as a tick-off checklist; questions with a search box."),
        ("Changed", "About", "A \"Sthenara in brief\" introduction (three steps with icons, two photos, counts and four facts) and chapters re-laid out without numbers: the letter on a card over a photo, a full-width photo band, tabs, and a photo with an overlapping card."),
        ("Changed", "Copy", "Plain, simple English across the whole site."),
        ("Added", "Reviews", "Tanay Ridge's 30 example reviews and 25 example \"waiting to open\" notes for each planned area (225), each with an AI-made portrait marked \"AI\" and labelled as examples."),
        ("Removed", "Site", "Photo counters (\"03 / 04\"), the About Reviews chapter and \"What the name means\", the key-times strip and jump bar on Before you go."),
        ("Removed", "Tried and reverted", "At the owner's request: a moving sheen and then a towed-cabin animation on the header logo."),
        ("Fixed", "Floor plan", "The \"2.5 m\" label on the floor plans was cut off."),
    ]),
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
