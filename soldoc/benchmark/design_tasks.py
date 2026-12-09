"""The task list, 1 to 37, with each task's status and its reference from the top 20 (owner, 9 Dec 2026: "update the
artifacts based on the new features and its references based on the top 20").

Shown in the single report, "Sthenara Site Benchmark and Build" (combine_reports.py, published to
https://claude.ai/artifact/N514bcDKzk3ddWpTHpRcDf). The old Site Build artifact was deleted on 9 Dec 2026 (owner: one
artifact); update_build_2026_12_03.py still reads this list only because combine_reports.py builds on its data.

Tasks 1 to 21 are the owner's own list; 22 onward are the design tasks taken from the top 20 (7 Dec 2026). Each
reference names the site and links to the page the research notes cite (research/*.md, read 1 Dec 2026). Where a task
has no competitor behind it (a law, an owner decision, quality work), "from" says so and there are no links.
Statuses are as of 9 Dec 2026, from the owner's task list and the dev branch (Sthenara_FE, not live).
"""

AS_OF = "9 December 2026"

# The pages the research notes cite, by site. One place, so a moved page is fixed once.
L = {
    "postcard": ("Postcard Cabins", "https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi"),
    "postcard-greatlakes": ("Postcard Cabins, Great Lakes", "https://www.postcardcabins.com/greatlakes/"),
    "postcard-locations": ("Postcard Cabins, locations", "https://www.marriott.com/brands/outdoor-collection/locations.mi"),
    "postcard-faqs": ("Postcard Cabins, FAQs", "https://www.marriott.com/brands/outdoor-collection/faqs.mi"),
    "unplugged": ("Unplugged", "https://unplugged.rest/"),
    "unplugged-locations": ("Unplugged, cabin locations", "https://unplugged.rest/cabin-locations"),
    "unplugged-barclay": ("Unplugged, Barclay cabin", "https://unplugged.rest/cabins/barclay"),
    "unyoked": ("Unyoked", "https://unyoked.co/"),
    "unyoked-gift": ("Unyoked, gift", "https://unyoked.co/gift"),
    "unyoked-sydney": ("Unyoked, Sydney", "https://bookings.unyoked.co/au/sydney"),
    "unyoked-guide": ("Unyoked, guest help", "https://help.unyoked.co/en/articles/13843965-where-do-i-find-my-cabin-directions"),
    "cabn-gift": ("CABN, gift", "https://cabn.life/gift/"),
    "huttopia": ("Huttopia", "https://europe.huttopia.com/en/"),
    "huttopia-cabin": ("Huttopia, cabin page", "https://europe.huttopia.com/en/hebergement/cabane-camping/?sites%5B0%5D=872"),
    "undercanvas-tents": ("Under Canvas, tents", "https://www.undercanvas.com/tents/"),
    "undercanvas-zion": ("Under Canvas, Zion", "https://www.undercanvas.com/camps/zion/"),
    "trailborn-guide": ("Trailborn, field guide", "https://www.trailborn.com/jackson-hole/field-guide/"),
    "trailborn-faq": ("Trailborn, FAQ", "https://www.trailborn.com/jackson-hole/faq/"),
    "ritz": ("The Ritz-Carlton", "https://www.ritzcarlton.com/en/"),
    "ritz-experiences": ("The Ritz-Carlton, experiences", "https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/experiences/"),
    "ritz-rooms": ("The Ritz-Carlton, rooms", "https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/"),
    "reserve": ("Ritz-Carlton Reserve", "https://www.ritzcarlton.com/en/reserve/"),
    "w": ("W Hotels", "https://whotels.com/"),
}


def T(n, task, status, src, links=(), *, note="", where="", area="", priority=""):
    return {
        "n": n,
        "task": task,
        "status": status,
        "from": src,
        "links": [{"label": L[k][0], "url": L[k][1]} for k in links],
        "note": note,
        "where": where,
        "area": area,
        "priority": priority,
    }


NO_SITE = "No competitor: "

OWNER_TASKS = [
    T(1, "Use the combined report link to fix the issues; the AI images are finished.", "Built",
      "The whole set of 19 sites, with Postcard Cabins as the main reference", ["postcard"]),
    T(2, "More design layout, animation and images, and keep the report up to date with the fixes and additions from the top 20.", "Built",
      "The whole set of 19 sites, with Postcard Cabins as the main reference", ["postcard"]),
    T(3, "The combined report compares Sthenara with 19 competitor sites and lists the owner's decisions.", "Built",
      "The whole set of 19 sites"),
    T(4, "The build report tracks what has been built on the site and what is still missing.", "Built",
      "The whole set of 19 sites"),
    T(5, "Modify the design layout of each page, from the home page to About.", "Ongoing",
      "The visual design leaders: The Ritz-Carlton 9, Ritz-Carlton Reserve 9, Unyoked 8, Trailborn 8", ["ritz", "reserve", "unyoked"]),
    T(6, "Build /privacy, a privacy notice under the Book, Groups and Host forms, and a Privacy link in the footer.", "Built",
      NO_SITE + "Philippine law, the Data Privacy Act (RA 10173), decision 17"),
    T(7, "The senior citizen and PWD discount on the /book check step and terms box, and the /before-you-go policy table.", "Built",
      NO_SITE + "Philippine law, RA 9994 and RA 10754"),
    T(8, "Build the /gift “Gift a stay” page.", "Built", "Unyoked and CABN: a gift page", ["unyoked-gift", "cabn-gift"]),
    T(9, "A reviews block on the location and cabin type pages, “No reviews yet” until there are reviews.", "Built",
      "No single site; the trust and proof leaders: Unplugged 8, Unyoked 6, Postcard Cabins 4", ["unplugged", "unyoked", "postcard"],
      note="9 Dec: each review now reads photo and name, where they stayed, stars, then the words; full width, two to a row on large screens."),
    T(10, "Accommodation structured data (LodgingBusiness) on the location and cabin type pages.", "Built",
      NO_SITE + "from the report's search check of all 20 sites"),
    T(11, "A departure-city filter (“From Manila”, “From Cebu”) on /locations.", "Replaced",
      "Postcard Cabins: departure cities and “Just 90 minutes from Chicago”; Unyoked: browse by “Escape From” city; "
      "Unplugged: “1hr from London” tags; Huttopia: drive time in card titles",
      ["postcard-greatlakes", "postcard-locations", "unyoked-sydney", "unplugged-locations", "huttopia"],
      note="Built 4 Dec; on 9 Dec the owner replaced it with Island group and Region in the 3D map's filter."),
    T(12, "Make the map provider switchable by an environment key.", "Built", NO_SITE + "the owner's decision 18"),
    T(13, "A virtual tour or 360° view on each cabin type page.", "Do not add",
      "Huttopia: a virtual tour on its cabin pages", ["huttopia-cabin"], note="Owner, 4 Dec: “not my style”."),
    T(14, "Upgrade the map from Leaflet 2.0.0-beta.5 to the stable 2.0 release.", "Do not add", NO_SITE + "technical"),
    T(15, "Each location and cabin type page's own meta description and share image.", "Built",
      NO_SITE + "from the report's search check of all 20 sites"),
    T(16, "Every page in the sitemap (cabin types, planned areas, /privacy, /gift).", "Built",
      NO_SITE + "from the report's search check (W Hotels lists 1,397 URLs)", ["w"]),
    T(17, "A speed test on every page, and fix the slow ones.", "Not yet", NO_SITE + "the report never tested speed"),
    T(18, "Convert the remaining concept images to WebP within the size guide.", "Built", NO_SITE + "the site's own image size guide"),
    T(19, "An accessibility pass on every page: keyboard, focus, colour contrast and alt text.", "Built", NO_SITE + "quality work"),
    T(20, "End-to-end tests for the Book, Groups and Host inquiry forms.", "Built", NO_SITE + "quality work"),
    T(21, "Footer slots for the registered business name and DOT accreditation number, shown once filled in.", "Not yet",
      "The trust and proof leaders: Unplugged 8, Unyoked 6, Postcard Cabins 4 (decision 11)", ["unplugged", "unyoked", "postcard"]),
]

DESIGN_TASKS = [
    T(22, "A trip finder, “How far do you want to go?” (under 3 hours, half a day, a flight away), that filters the place cards.", "Changed",
      "Unyoked: one “how far do you want to travel” question on its home page", ["unyoked"],
      note="9 Dec: moved to /locations; the three distance choices were taken out at the owner's request, and the heading now "
           "tops the map's filter (Island group, Region, Dates).",
      where="<code>src/components/locations/LocationsExplorer.tsx</code>", area="First screen (7 vs 8)", priority="Build first"),
    T(23, "A stay search bar with a label above each field (Where, Dates with the number of nights, Guests) that opens /book filled in.", "Changed",
      "The Ritz-Carlton: “DATES (1 NIGHT)” labels; Postcard Cabins: a label above every search field", ["ritz", "postcard"],
      note="9 Dec: moved from the home hero to /locations and cut to Dates and “Ask about a stay” (owner: a very simple filter).",
      where="<code>src/components/book/StayBar.tsx</code>", area="First screen (7 vs 8), Booking entry", priority="Build first"),
    T(24, "One map of all ten areas on /locations.", "Built",
      "Unyoked: “Escape From” city pages with a clustered map", ["unyoked-sydney"],
      note="9 Dec: a full-screen 3D map; a dot flies down to its area and opens the site's card; Map, Satellite or Terrain, and full screen.",
      where="<code>src/components/locations/AreasMap3D.tsx</code>", area="Place cards (8 vs 9)", priority="Build first"),
    T(25, "“A day here” on each location page: morning, afternoon and evening.", "Built",
      "Trailborn and The Ritz-Carlton: things-to-do pages for each property", ["trailborn-guide", "ritz-experiences"],
      where="<code>src/components/locations/ADayHere.tsx</code>", area="Experiences and dining (7 vs 8)", priority="Build first"),
    T(26, "One photo style: the same colour grade on every concept image and one crop shape per kind of slot.", "Built",
      "Postcard Cabins: the same photo style everywhere (cabin, fire pit, view through the bed window)", ["postcard-greatlakes"],
      note="Built: cards 3:2 and tall tiles 4:5, one warm grade baked into every concept image.",
      where="<code>scripts/grade-photos.mjs</code>, <code>src/lib/photoStyle.ts</code>", area="Visual design (7 vs 9)", priority="Build first"),
    T(27, "“How we look after you” on the home page and /book: four promises from the existing terms.", "Built",
      "Unplugged: plain promises printed at its booking box", ["unplugged-barclay"],
      where="<code>src/components/home/Promises.tsx</code>", area="Trust and proof (2 vs 8)", priority="Build first"),
    T(28, "Compare the five cabin types side by side on /the-cabin.", "Removed",
      "The Ritz-Carlton: room list with one spec line and size; Huttopia: floor area and bed sizes per cabin", ["ritz-rooms", "huttopia-cabin"],
      note="Built 9 Dec, then removed the same day at the owner's request.",
      where="/the-cabin", area="Cabin and room pages (level, 9)", priority="Build next"),
    T(29, "A plain four-icon “What's included” row on each cabin type page, not clickable.", "Built",
      "Postcard Cabins: four-icon “What's included” row; Under Canvas: “SLEEPS / BATHROOM / GREAT FOR” row", ["postcard", "undercanvas-tents"],
      note="9 Dec: one screen with On wheels (the trailer facts and photo above, the four icons below).",
      where="<code>src/components/cabin/WhatsIncluded.tsx</code>", area="Cabin and room pages (level, 9)", priority="Build next"),
    T(30, "Live weather and sunrise and sunset times on each location page.", "Built",
      "Goes past the set: Huttopia and Under Canvas give only a fixed climate or season note", ["undercanvas-zion", "huttopia"],
      note="9 Dec: a panel on the location map: the site's clock, weather now (Open-Meteo, every 10 minutes), today's sunrise "
           "and sunset, and a count-down to the next. No three-day forecast.",
      where="<code>src/components/locations/SiteNow.tsx</code>", area="Experiences and dining (7 vs 8)", priority="Build next"),
    T(31, "A “Tell me when it opens” sign-up on each planned area's page.", "Not yet",
      "Goes past the set: no site lets guests follow a site that is not open yet",
      where="New <code>src/components/locations/NotifyMe.tsx</code>", area="Place cards (8 vs 9)", priority="Build next"),
    T(32, "A /guide field guide page with five short illustrated guides.", "Not yet",
      "Unyoked: a field guide for guests; Unplugged and Unyoked score 8 on Brand story", ["unyoked-guide", "trailborn-guide"],
      where="New <code>src/app/guide/</code>", area="Brand story (7 vs 8)", priority="Build next"),
    T(33, "One line-icon set across the whole site.", "Not yet",
      "The Ritz-Carlton and Ritz-Carlton Reserve: one consistent icon and type system (Visual design 9)", ["ritz", "reserve"],
      where="New <code>src/components/ui/Icon.tsx</code>", area="Visual design (7 vs 9)", priority="Build next"),
    T(34, "“Add to calendar” and a printable stay summary after “Send inquiry”.", "Not yet",
      "Trailborn: exact times in its FAQ; Postcard Cabins: a three-step arrival explainer", ["trailborn-faq", "postcard-faqs"],
      where="<code>src/components/book/Handoff.tsx</code>, new <code>src/lib/ics.ts</code>", area="Booking entry (level, 8)", priority="Later"),
    T(35, "A “Which cabin suits you?” three-question picker.", "Not yet",
      "Unyoked: a one-question quiz that narrows the choice", ["unyoked"],
      where="New <code>src/components/cabin/CabinPicker.tsx</code>", area="Labels and microcopy, Cabin and room pages", priority="Later"),
    T(36, "Smooth page-to-page transitions, off for visitors who ask for reduced motion.", "Not yet",
      "Ritz-Carlton Reserve and W Hotels: polished page changes (Visual design 9 and 8)", ["reserve", "w"],
      where="<code>src/app/layout.tsx</code> (View Transitions)", area="Visual design (7 vs 9)", priority="Later"),
    T(37, "A live gift card preview on /gift.", "Not yet",
      "Goes past the set: none of the 20 previews a gift before it is sent",
      where="New <code>src/components/gift/GiftCardPreview.tsx</code>", area="Rates and offers (ahead)", priority="Later"),
]

# The plan for the next working day (owner asked "what are the tasks for tomorrow", 9 Dec 2026). Website work only,
# from the open tasks above. Each group: a title and items of (bold lead, the rest).
PLAN = {
    "title": "Plan for 10 December",
    "intro": "Website work only, in order, taken from the open tasks in the table below.",
    "groups": [
        ("First thing (short)", [
            ("Commit and push the FAQ change.", "The topic links are removed and checked; push to dev and staging once approved."),
            ("Re-rate the report.", "Score the 9 December work (live weather, map layers, review order, cabin card fixes, the FAQ change) before more is built."),
        ]),
        ("Main work", [
            ("Task 17: speed test on every page.", "Speed has never been measured; the 3D map and live weather added weight this week. Measure every page and lighten the slow ones."),
            ("Task 5: page layouts.", "Carry on page by page up to About, after The Ritz-Carlton, Ritz-Carlton Reserve, Unyoked and Trailborn."),
            ("Task 33: one icon set.", "One line-icon set across the whole site, after The Ritz-Carlton and Ritz-Carlton Reserve."),
        ]),
        ("If there's time", [
            ("Task 35: \u201cWhich cabin suits you?\u201d picker.", "Three questions that narrow the choice, after Unyoked."),
            ("Task 34: \u201cAdd to calendar\u201d and a printable stay summary", "after \u201cSend inquiry\u201d, after Trailborn and Postcard Cabins."),
        ]),
        ("Later this week", [
            ("Task 31: \u201cTell me when it opens\u201d sign-up", "on each planned area's page; none of the 19 sites has one."),
            ("Task 32: field guide page", "with five short illustrated guides, after Unyoked and Trailborn."),
            ("Task 36: smooth page-to-page transitions,", "off for visitors who ask for less motion, after Ritz-Carlton Reserve and W Hotels."),
            ("Task 37: live gift card preview", "on the gift page; none of the 19 sites has one."),
        ]),
        ("Waiting on the owner", [
            ("Task 21 (footer business name and DOT number):", "ready to build, but stays empty until the registered name and DOT accreditation number are given."),
            ("Push to main:", "main is still on an old version; nothing goes there until approved."),
            ("Live weather licence:", "Open-Meteo is free for non-commercial use only. Choose its paid plan or another weather provider before launch."),
        ]),
    ],
}

DESIGN_TASKS_SECTION = {
    "intro": (
        f"Every task, 1 to 37, with where it stands on {AS_OF} and the site in the top 20 it comes from, with a link to "
        "the page the research cites. Tasks 1 to 21 are the owner's own list; 22 onward are design tasks taken from what "
        "the best of the 19 other sites does, or going past them where none does it. Where no competitor is behind a "
        "task (a law, an owner decision or quality work), it says so. Links were read on 1 December 2026; a site may "
        "have moved a page since."
    ),
    "plan": PLAN,
    "owner_items": OWNER_TASKS,
    "items": DESIGN_TASKS,
}
