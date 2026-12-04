# 04 — The Sthenara system: towable cabin + host site + the stay, branded Sthenara

Knowledge file for the **Sthenara Brand Brain**. **Read this first.** It defines what
the product is. Every other file sits on top of it. Written 2026-12-01 from the owner's
answers of that date and the benchmark research in `soldoc/benchmark/`. Where any other
file disagrees on what the product is, this file wins. Owner corrections in `brain.json`
→ `corrections` win over this file.

Source keys: [OWNER] `soldoc/brand/owner-answers-2026-12-01.md` · [RANK] `soldoc/benchmark/owner-ranking-2026-12-01.md` · [RES] `soldoc/benchmark/research/` · [REPORT] `soldoc/benchmark/report-data.json` · [SPEC] `Sthenara_FE/docs/superpowers/specs/2026-12-02-sthenara-frontend-design.md` ("Owner decisions" table, 2 Dec 2026) · [SITE] `Sthenara_FE/src` (PROPOSED copy, not live)

## 1. The idea in one line

**A Sthenara stay is a night in a towable cabin, set on a chosen site in the Philippines, booked and run under one name: Sthenara.** [OWNER A1, A5, A6, A8]

Sthenara sells **stays**. It does not sell cabins. [OWNER A5]

## 2. Who does what

| Part / role | Who | In-house or partner | Status | Source |
|---|---|---|---|---|
| The brand, the stay, the guest experience | Sthenara | Own | Own | [OWNER A1, A5] |
| The cabin (on wheels / trailer) | A supplier | Bought in | Supplier not named; no agreement on file | [OWNER A7, A8] |
| The site the cabin stands on | Not known | Not known | **Open**: own land, leased land or partner landowners? | [OWNER] open list |
| Booking and payment | Sthenara (enquiries) | Own | **Partly settled 2026-12-02**: on the website, an enquiry form hands off to Messenger, Viber or email. **Open**: contact details, payment, deposit terms, any booking engine or listing later | [OWNER] open list; [SPEC] |
| Website | Sthenara (`Sthenara_FE`, `Sthenara_BE` repos) | Own | First build 2026-12-02 in `Sthenara_FE/src` (Next.js 16, React 19, Tailwind 4, TypeScript; owner decision), committed on `dev`, **not deployed**. Copy PROPOSED; facts in `Sthenara_FE/src/content/site.ts`. `Sthenara_BE` untouched | [OWNER] repositories; [SPEC]; [SITE] |

Sthenara's own role, stated plainly: it **chooses the sites, places the cabins, brands the stay and looks after the guest**. The cabin itself is bought in.

**Update 2026-12-03/04 (owner; samples where marked):** every cabin is on wheels and towed to its site by truck, by a licensed hauler, never the guest (R2b). The site shows five cabin types (Gable, Panorama, Barrel, Loft, Basalt; sizes, beds and rates are samples, decision 4) and ten sites (Tanay Ridge as the sample open site, nine planned areas; samples, decisions 2 and 9). Bookings, group and host inquiries, gift cards and reviews all go through inquiry forms; nothing is paid on the site.

## 3. How to say it: hierarchy

1. Lead with **the stay and the place**: where you wake up, what you do there. Not the trailer.
2. Then **the cabin**: what is inside, how it feels. Describe it as "the Sthenara cabin". **PROPOSED**: owner to approve the name.
3. Then **why it moves**: towable cabins let Sthenara place a cabin where a building could not go, and move it when a better site appears. Say this only as a fact about how Sthenara works, never as an engineering claim. **PROPOSED**; until decision 9, use the owner's plain fact instead (03 §9 conflict 6). The committed draft site used this sentence twice; both are listed to retire in 02 §7 and were dropped in commit 6538353 (2 Dec 2026).
4. The supplier is **never named** in public. If a guest asks who builds the cabins, the answer is "a specialist cabin maker we work with". **PROPOSED** wording.

## 4. How it works (working process; not frozen)

| Step | What happens | Status |
|---|---|---|
| 1 | Sthenara buys towable cabins from a supplier | Fact [OWNER A7, A8] |
| 2 | Sthenara picks a site (region, land deal) | **Open**: no site named yet |
| 3 | The cabin is towed to the site and set up (power, water, waste) | **PROPOSED**: utilities set-up not stated by the owner |
| 4 | Guests find the stay online and send an enquiry | Website hand-off to Messenger, Viber or email: owner decision 2026-12-02 [SPEC]. How a booking is then confirmed and paid: **open** |
| 5 | Guest arrives, stays, leaves | **PROPOSED**: arrival process (self check-in or host) not decided |
| 6 | The cabin can be moved to a new site | Fact that it is towable [OWNER A8]; how often it moves is **open** |

## 5. Why this combination beats what rivals offer

To be filled from the benchmark (see `05-postcard-cabins-design-reference.md` and the market notes). Until then, make no "unlike others" claims in public.

| Rival type | What they do | What only Sthenara has | Proof status |
|---|---|---|---|
| Fixed cabin and A-frame stays (Philippines) | One built cabin on one plot | A cabin that can move to a better site | Not proven; no Sthenara site yet |
| Postcard Cabins (benchmark, US) | Many identical cabins clustered at "outposts" near cities. Its cabins are **also on wheels**: the trailer chassis is visible in its hero photo ([RES] `soldoc/benchmark/research/postcard-cabins.md`, `soldoc/benchmark/research/shots/postcard-cabins-home-desktop.png`) | **Open**: "towable" does not set Sthenara apart from the benchmark. Sthenara's own difference is an owner decision | None | (screenshots not in the repo)

## 6. What we may and may not say

### May say (sourced)
- Sthenara offers stays in cabins. [OWNER A5]
- The cabins are on wheels and can be moved. [OWNER A8]
- Sthenara is in the Philippines. [OWNER A6]

### Never say
- Any price, rate, cabin size, amenity, location, drive time or guest count. None is known yet.
- Never use the supplier's name, or "made by", "official partner", "dealer" for any company.
- "Postcard Cabins", "Marriott", "Getaway" or any benchmark brand name, and no public comparison with them ("like Postcard Cabins", "better than…").
- That Sthenara sells cabins.
- "Eco-friendly", "sustainable", "off-grid", "zero impact": not sourced.
- Reviews, ratings, awards, guest numbers: none exist yet.
- Never repeat a website **sample** value (rate, site name, drive time, size, term, contact detail, name meaning) as a fact outside the website: not in posts, ads, listings, replies or emails (02 §6 rule 12).

## 7. Conflicts to resolve (owner decisions)

Numbered to match the README open items, the benchmark report's decisions and the website's `Sthenara_FE/src/content/site.ts` (renumbered 2026-12-02; before that, land was #1, main guest #3, booking #5 and the name #6 in this table).

| # | Topic | What we have | What's missing | Status |
|---|---|---|---|---|
| 1 | Main guest | "Not decided" | Who, from where, why they book | Open |
| 2 | Region and first site | "Philippines" | Province, distance from Manila or nearest city | Open |
| 3 | Land | Nothing | Own, leased or landowner partners | Open |
| 4 | Cabin spec | "On wheels / trailer" | Size, beds, bath, kitchen, aircon, power and water | Open |
| 5 | Rates | Nothing | Nightly rate, extra-guest fee, weekend rate | Open |
| 6 | Booking method and contact | Website: inquiry form → hand-off to Messenger, Viber or email (owner, 2026-12-02 [SPEC]) | Contact details, payment; any engine or Airbnb later | Partly settled 2026-12-02 |
| 7 | Deposit, cancellation, weather terms | Nothing | Amounts and windows | Open |
| 8 | Exact location before booking | Nothing | Full address or approximate area | Open |
| 9 | How often cabins move | "Towed between sites" | Fixed or seasonal | Open |
| 10 | What sets Sthenara apart | Towable is not a difference (§5) | The owner's answer | Open |
| 11 | Brand name meaning; who runs Sthenara | "Sthenara" | Origin and meaning; the people | Open |

## 8. The plan, in short

**Site status, 4 Dec 2026:** built on the `dev` branch of `Sthenara_FE`, not deployed. Benchmark: 75/160 on confirmed facts, 122/160 with samples, target 130/160; live 16. Next: the owner's answers (decisions 1-11, open items 27-32), real photos of a real site, deployment, then real reviews.

No business plan, roadmap or financial model exists yet. The only steps taken are the
three repositories (`Sthenara_FE`, `Sthenara_BE`, `soldoc`), set up on 2026-12-01.
The benchmark report in `soldoc/benchmark/` is the first planning document.
On 2026-12-02 the owner approved the front-end spec (`Sthenara_FE/docs/superpowers/specs/2026-12-02-sthenara-frontend-design.md`) and a first site was built from this brain: benchmark tiers 1 and 2, committed on `dev`, not deployed. No launch date is set.
The website shows realistic **sample** values, each tagged "Sample", and Canva concept images (owner decisions, 2 Dec 2026): they are not proof and do not answer any decision in §7.
On 2026-12-02 (later) the owner approved every improvement-card action and audit fix; the site now has a working inquiry form (saved on the server with a reference number), a host page for landowners, and a PROPOSED logo. Still not deployed.
