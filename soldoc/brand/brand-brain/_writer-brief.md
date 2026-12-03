# Writer brief for the Sthenara Brand Brain (1 Dec 2026)

Not a source. Instructions for the subagents writing the brain files.

- Brand: **Sthenara**. Slug: `sthenara`.
- Project root: `c:\code\project_september_2026_to_present\Sthenara_code\`
- Brain folder (output): `c:\code\project_september_2026_to_present\Sthenara_code\soldoc\brand\brand-brain\`
- Read FIRST: `04-the-sthenara-system.md` in the brain folder. Where you disagree with it on what the product is, it wins.
- Templates: `C:\Users\ROG\.claude\plugins\cache\brand-brain\brand-brain\2.0.0\skills\brand-brain\references\` (brand-kit-template.md, voice-rules-template.md, brand-dna-template.md, knowledge-file-templates.md section B).

## Sources, ranked

| Key | Path (relative to soldoc/) | Status | Authority |
|---|---|---|---|
| [OWNER] | `brand/owner-answers-2026-12-01.md` | current | **claims** (what may be stated as fact) and the only plan facts |
| [RANK] | `benchmark/owner-ranking-2026-12-01.md` | current, the owner's first-pass reading; claims checked in research | design taste |
| [RES] | `benchmark/research/*.md` (one file per benchmarked site; `market.md` for the Philippines; `seo.md`) | current; some still being written, read what exists | benchmark evidence |
| [BRIEF] | `benchmark/research/_brief.md` | NOT a source (agent instructions) | — |

Authorities: **identity**: none exists. Everything visual is **PROPOSED** by Claude and says so at the top of the file. **claims**: [OWNER]. **plan**: none yet (no business plan). **calendar**: none yet.

Key facts: Sthenara rents stays in towable cabins (on wheels / trailer) bought from a supplier, in the Philippines. It does not sell cabins. Region, sites, land deals, cabin spec, rates, booking method and main guest are all undecided. No website exists; the repos hold a README only. No written copy exists, so voice rules cannot be "followed"; all are PROPOSED.

Never print (name inside the brain only, in a "Never print" list): Postcard Cabins, Getaway, Marriott, Marriott Bonvoy, Trailborn, any other benchmarked brand (Ritz-Carlton, Design Hotels, citizenM, W Hotels, Westin, Tribute Portfolio, St. Regis, Marriott Vacation Clubs, EDITION, JW Marriott, The Luxury Collection, Autograph Collection, AutoCamp, Under Canvas, Huttopia, Slow Cabins, Unplugged, CABN, Unyoked, the Philippine competitors in market.md), and the cabin supplier (unnamed so far).

## Ground rules (word for word from the brand-brain skill)

- Extract; don't invent. Every hex code, font, tagline, number and claim must come from a source. Add a short `Source:` line or `[KEY]` tag to each section.
- When sources disagree, the identity authority wins on look, the claims authority wins on facts, and the plan authority wins on dates, prices and money. Record every conflict in the file's conflicts table rather than silently picking one. Code-vs-docs disagreements are **owner call**.
- **Owner corrections beat every document.** Anything in `brain.json` → `corrections` is settled truth, even if an older source says otherwise. Mark the older source superseded on that point; never "balance" the two.
- Give each rule a status where it's in doubt: **followed** (existing copy does it), **wish** (stated but not followed), **owner call** (undecided), **PROPOSED** (drafted by Claude or an agent, owner to approve). Never present a PROPOSED item as settled.
- Names that must never appear in public (a benchmark competitor, a supplier, a machine brand, a client under NDA) can be named inside the knowledge files so Claude knows what to avoid. Put them in a clearly headed "Never print" list.
- Hex codes and font names go in plain text, not only in images.
- Proof is only what can be verified. Give "proof we don't have yet / do not claim" its own list: prices, dimensions, client names, reviews, stats, awards, partnerships, certifications that aren't in the sources.
- Money from plans and models is an **Estimate** unless the source says it is a quoted or invoiced figure. Say so wherever a figure appears.
- Partners or suppliers with no signed agreement are described as "built with" / "uses", never "official partner", "dealer" or "endorsed by".
- Quote real lines verbatim, with their file path, as gold-standard examples.
- Plain, direct language. No slogans or metaphors in the knowledge files themselves.
- Keep each file dense and scannable: 120–300 lines of tables and short bullets.
- Use only this project's sources. Never pull rules, assets or sections from another project's files, even a related one, and never add a section just because brands usually have one.
- Only write your own file.

## Special rule for this brain (nothing exists yet)

Because Sthenara has no identity, copy or plan, a PROPOSED item is allowed where the owner asked for it ("create your own" for the visual identity) or where a benchmark pattern is the basis. Each PROPOSED item must name its basis: an owner answer, or a pattern with the research file and URL it comes from. Never copy a benchmark brand's own colours, fonts, logo, names or lines as Sthenara's; derive, and say what was derived from what. Where nothing supports an item, write `[TO CONFIRM]` and add it to the file's open decisions.

If writing the file fails, return the full file text in your final message instead.
