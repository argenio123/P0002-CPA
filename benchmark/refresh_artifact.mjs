import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const readJson = (name) => JSON.parse(fs.readFileSync(path.join(here, name), "utf8"));
const dataPath = path.join(here, "build-report-data.json");
const htmlPath = path.join(here, "build-report.html");

const data = readJson("build-report-data.json");
const rerate = readJson("build-rerate.json");
const audit = readJson("build-audit.json");
const improve = readJson("build-improve.json");

const shownTotal = rerate.as_shown.reduce((a, b) => a + b, 0);
const confirmedTotal = rerate.confirmed.reduce((a, b) => a + b, 0);
const targetTotal = rerate.target_scores.reduce((a, b) => a + b, 0);
const targetsMet = rerate.as_shown.filter((score, i) => score >= rerate.target_scores[i]).length;

data.meta = {
  title: "Sthenara Site Build",
  lede: "The approved Sthenara target round, verified on 2 December 2026 in <code>Sthenara_FE</code> (Next.js). This artifact records what is now fixed, what meets target, and which four scores still require real-world evidence rather than invented content.",
  run_note: "Production build reviewed locally on 2 December 2026. Current evidence 122/160; confirmed facts 92/160; all approved components target-ready at 130/160. Competitor data remains from the 1 December 2026 research run.",
};

data.sites[0].scores = rerate.as_shown;
data.sites[1].scores = rerate.confirmed;

data.summary = {
  gaps: [
    {
      title: "Implementation complete; four evidence targets remain.",
      text: `The current build scores ${shownTotal}/160 as shown and ${confirmedTotal}/160 on confirmed facts. The approved target profile totals ${targetTotal}/160. All 16 dimensions are code-ready; ${targetsMet} of 16 targets are already met by evidence visible in the build.`,
    },
    {
      title: "Real photographs close three targets.",
      text: "First screen, Cabin and room pages, and Visual design have the required layout, gallery, controls, and Philippine-scene concepts. Their last points require approved photographs of the real cabin and site.",
    },
    {
      title: "Trust cannot be manufactured.",
      text: "The site now has an honest no-reviews-yet state and payment-recipient disclosure. Trust and proof reaches target only after authentic reviews or a linked public rating and verified business/payment identity are supplied.",
    },
  ],
  strengths: `All 17 audit findings are fixed. ${targetsMet} of 16 dimensions meet their approved target now; the full target profile is code-ready at ${targetTotal}/160. The evidence-based score rose from 94/160 to ${shownTotal}/160 without fabricating reviews, ratings, identities, awards, registrations, operating facts, or real photographs.`,
  rerate: {
    title: `What is now fixed - verified 2 December 2026: as shown ${shownTotal}/160, confirmed ${confirmedTotal}/160, target-ready ${targetTotal}/160`,
    items: [...rerate.moved, ...rerate.still_low, ...rerate.next_moves],
  },
};

data.improve_intro = `Current evidence-based scores are compared with the approved target profile (${targetTotal}/160). The components for all 16 dimensions are implemented; only real photographs and trust evidence can close the four remaining score gaps without fabricating facts.`;
data.improve = improve;

data.pages.intro = "The nine public pages verified on 2 December 2026 in <code>Sthenara_FE</code> (dev branch, not deployed), and what each holds now. Unapproved operating values remain visibly tagged Sample.";
const page = (route) => data.pages.items.find((item) => item.path === route);
Object.assign(page("/book"), {
  has: [
    "Ask about a stay form with persistent labels and specific errors",
    "Site preselected from the location page",
    "Transparent stay total and terms box, with samples tagged",
    "Direct inquiry submission with reference, rate limiting, server validation, and next-step confirmation",
  ],
});
Object.assign(page("/groups"), {
  has: [
    "Who group stays suit",
    "Packages, minimum stay, lead time, and site capacity, with samples tagged",
    "Group total calculation",
    "Working group inquiry with reference and confirmation",
  ],
});
Object.assign(page("/host"), {
  tier: 2,
  name: "Host a Sthenara cabin",
  why: "Explains the approved land-host proposition without inventing partners or returns.",
  has: ["What Sthenara supplies and handles", "Site criteria", "How to start through the inquiry path"],
});

data.info.rows.forEach((row, i) => {
  row[1][0] = rerate.info_as_shown[i];
});

const ownRow = data.market.table.own_row ?? 0;
data.market.table.rows[ownRow] = [
  "Sthenara (site as shown)",
  "Sample rate and transparent total, tagged",
  "On-site inquiry endpoint with reference",
  "Honest no-reviews-yet state",
  `${(shownTotal / 16).toFixed(1)} as shown, ${(confirmedTotal / 16).toFixed(1)} confirmed (16 of 16 scored)`,
];

data.fixes_intro = "All 17 findings from the build audit are now fixed. Each row records the implementation and verification evidence in <code>Sthenara_FE</code>.";
data.fixes = audit.fixes;
data.seo.rows[0] = Object.fromEntries(Object.entries(audit.seo_row).map(([key, value]) => [key, String(value)]));
data.seo.intro = "Search basics for the verified local build (first row) and the benchmark set. Indexing remains intentionally disabled while Sample values are present.";

data.decisions_intro = "Approved implementation decisions are settled. Remaining open items are evidence or deployment inputs, not unfinished UI work.";
data.decisions = [
  { status: "Settled", topic: "What Sthenara sells", note: "Stays in its cabins, not the cabins (owner, 1 December 2026)." },
  { status: "Settled", topic: "Country and cabin", note: "Philippines; the cabin is bought from a supplier, sits on wheels, and the supplier is not named publicly (owner, 1 December 2026)." },
  { status: "Settled", topic: "Site stack and target round", note: "Next.js in <code>Sthenara_FE</code>. All approved implementation work was completed and verified on 2 December 2026." },
  { status: "Settled", topic: "Sample facts", note: "Unknown operating facts stay visibly tagged Sample. Samples are not facts and do not launch." },
  { status: "Settled", topic: "Images", note: "Concept images may stand in temporarily only when visibly labelled. The towable-cabin concept now uses Philippine scenery." },
  { status: "Settled", topic: "Website inquiries", note: "Book and Groups submit to the site's own endpoint and return a reference and next-step confirmation." },
  { status: "Settled", topic: "Truth standard", note: "No review, rating, identity, award, registration, operating fact, or real photograph was invented to improve a score." },
  { status: "Open", topic: "1. Replace every Sample value before launch", note: "Supply approved rates, site details, capacity, terms, contacts, cabin specifications, dates, and identity information." },
  { status: "Open", topic: "2. Supply the four evidence-dependent targets", note: "Provide real cabin and site photographs, authentic reviews or a linked rating, and verified business/payment identity." },
  { status: "Open", topic: "3. Complete production deployment", note: "Set the public site URL, use durable inquiry storage or CRM delivery, connect approved contact channels, and allow indexing only after samples are replaced." },
];

const historicMethod = data.method.filter((item) => item.startsWith("Research run") || item.startsWith("The owner's own ranking") || item.startsWith("One point"));
data.method = [
  "The approved target round was verified on 2 December 2026 in <code>Sthenara_FE</code>. <code>npm run check</code> passed typecheck, lint, seven test files, 112 tests, and the never-print audit. <code>npm run build</code> passed 15 static routes plus the dynamic inquiry API.",
  "A production build was reviewed on desktop and at a 375 px mobile viewport. Nine public pages returned 200, an unknown route returned the branded 404, the mobile menu worked, and no horizontal overflow was observed.",
  "Two Sthenara rows are shown. Site as shown scores visible pages including tagged samples. Confirmed facts only treats every Sample value as missing.",
  "Target-ready 130/160 describes implemented components and content slots. It is not substituted for the evidence-based 122/160 score. Four dimensions require external evidence that cannot be truthfully generated in code.",
  "The local inquiry store is appropriate for the verified Node build. Production deployment must provide durable storage or CRM delivery if the host has an ephemeral filesystem.",
  "Competitor scores, benchmark information columns after Sthenara, and market research are unchanged from the 1 December 2026 benchmark.",
  `Audit checks that passed: ${audit.verified_ok.join("; ")}`,
  ...historicMethod,
];

fs.writeFileSync(dataPath, `${JSON.stringify(data, null, 1)}\n`, "utf8");

let html = fs.readFileSync(htmlPath, "utf8");
const marker = "const REPORT = ";
const start = html.indexOf(marker);
const endMarker = "\nconst R = REPORT";
const end = html.indexOf(endMarker, start);
if (start < 0 || end < 0) throw new Error("Could not locate REPORT payload in build-report.html");
const payload = JSON.stringify(data).replace(/<\//g, "<\\/");
html = `${html.slice(0, start)}${marker}${payload};${html.slice(end)}`;
fs.writeFileSync(htmlPath, html, "utf8");

console.log(`refreshed build-report-data.json and build-report.html: ${shownTotal}/160 shown, ${confirmedTotal}/160 confirmed, ${targetTotal}/160 target-ready`);
