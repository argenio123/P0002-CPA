import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const rerate = JSON.parse(fs.readFileSync(path.join(here, "build-rerate.json"), "utf8"));
const audit = JSON.parse(fs.readFileSync(path.join(here, "build-audit.json"), "utf8"));
const output = path.join(here, "Sthenara-Site-Build-Solution-Document.html");

const dimensions = [
  "First screen", "Booking entry", "Form labels", "Navigation",
  "Labels and microcopy", "Place cards", "Cabin and room pages", "Rates and offers",
  "Location and getting there", "Experiences and dining", "Trust and proof", "Policies",
  "Groups and events", "Visual design", "Mobile", "Brand story",
];

const fixed = [
  "Branded home title, one-screen value proposition, primary Book action, from-price context, and Philippine-scene concept hero.",
  "Working Book and Groups inquiries with server validation, rate limiting, reference numbers, transparent totals, and next-step confirmation.",
  "Persistent labels, specific errors, valid date minimums, readable dates, guest limits, and matching browser/server rules.",
  "Compact desktop navigation, working mobile disclosure menu, visible Ask and Book actions, Host route, and branded 404 recovery.",
  "Concrete, consistent labels for rates, capacity, benefits, amenities, restrictions, policies, and inquiry state.",
  "Complete one-site card with area, name, drive time, capacity, from-price, operating dates, useful description, and one action.",
  "Keyboard-operable cabin gallery with count, complete spec and inventory tables, practical limits, floor plan, outdoor cooking, and rates.",
  "Base, weekend, extra-guest, add-on, promotion, and group package terms with shared total calculations.",
  "Approximate-area map plus driving, public transport, pickup, parking, last-mile, season, and exact-pin timing guidance.",
  "Nearby activities, travel times, food options, self-catering, grill setup, market and delivery limitations, and pickup context.",
  "Honest no-reviews-yet state and payment-recipient disclosure; no trust evidence was fabricated.",
  "Complete pre-inquiry policies covering times, deposit, payment, cancellation, weather, pets, access, packing, and conduct.",
  "Group packages, capacity, minimum stay, lead time, totals, fit guidance, and working inquiry confirmation.",
  "Consistent responsive design, gallery behavior, local map art, improved hierarchy, and Philippine-scene towable-cabin concept.",
  "Verified 375 px layout with no horizontal overflow, working menu, adequate tap targets, Ask and Book actions, and from-price bar.",
  "Brand difference, towable-cabin rationale, owner-note structure, operating model, and complete Host a cabin page.",
];

const esc = (value) => String(value)
  .replaceAll("&", "&amp;")
  .replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;")
  .replaceAll('"', "&quot;");

const shown = rerate.as_shown.reduce((a, b) => a + b, 0);
const confirmed = rerate.confirmed.reduce((a, b) => a + b, 0);
const target = rerate.target_scores.reduce((a, b) => a + b, 0);
const met = rerate.as_shown.filter((score, i) => score >= rerate.target_scores[i]).length;

const scoreRows = dimensions.map((name, i) => {
  const status = rerate.as_shown[i] >= rerate.target_scores[i] ? "Target met" : "Evidence needed";
  return `<tr><td>${i + 1}</td><td>${esc(name)}</td><td class="num">${rerate.as_shown[i]}</td><td class="num">${rerate.target_scores[i]}</td><td><span class="pill ${status === "Target met" ? "good" : "wait"}">${status}</span></td></tr>`;
}).join("");

const fixedCards = (start, end) => fixed.slice(start, end).map((text, offset) => {
  const i = start + offset;
  return `<article class="fix"><div class="fix-num">${String(i + 1).padStart(2, "0")}</div><div><h3>${esc(dimensions[i])}</h3><p>${esc(text)}</p></div></article>`;
}).join("");

const auditCards = (start, end) => audit.fixes.slice(start, end).map((item, offset) => {
  const i = start + offset;
  return `<article class="audit"><div class="audit-head"><span>${String(i + 1).padStart(2, "0")}</span><span class="pill good">Fixed</span></div><h3>${esc(item.problem.replace(/^Fixed\s*-\s*/i, ""))}</h3><p><strong>Evidence:</strong> ${esc(item.where)} - ${esc(item.fix)}</p></article>`;
}).join("");

const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Sthenara Site Build - Solution Document</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  @page { size: A4; margin: 0; }
  * { box-sizing: border-box; }
  :root { --ink:#182a2b; --muted:#58696a; --teal:#0f5c63; --pale:#e7f0ed; --shell:#f5f2ea; --gold:#a96f26; --line:#d8ded9; }
  body { margin:0; color:var(--ink); background:#d9dedc; font-family:Arial, Helvetica, sans-serif; font-size:10.2pt; line-height:1.42; }
  .page { width:210mm; min-height:297mm; margin:0 auto 8mm; padding:17mm 18mm 15mm; background:white; position:relative; page-break-after:always; overflow:hidden; }
  .page:last-child { page-break-after:auto; }
  h1,h2,h3,p { margin-top:0; }
  h1 { font-family:Georgia, 'Times New Roman', serif; font-size:30pt; line-height:1.05; letter-spacing:-.4pt; margin-bottom:7mm; }
  h2 { font-family:Georgia, 'Times New Roman', serif; font-size:21pt; line-height:1.1; margin-bottom:5mm; }
  h3 { font-size:10.5pt; margin-bottom:1.3mm; }
  p { margin-bottom:3.5mm; }
  .kicker { color:var(--teal); text-transform:uppercase; letter-spacing:1.5pt; font-size:8pt; font-weight:700; margin-bottom:6mm; }
  .lede { font-size:13pt; color:var(--muted); max-width:155mm; }
  .rule { height:2px; background:var(--teal); width:28mm; margin:8mm 0; }
  .metrics { display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; margin:10mm 0 8mm; }
  .metric { border:1px solid var(--line); border-radius:3mm; padding:5mm 4mm; background:var(--shell); }
  .metric strong { display:block; color:var(--teal); font-family:Georgia, serif; font-size:24pt; line-height:1; }
  .metric span { color:var(--muted); font-size:8.5pt; }
  .callout { border-radius:3mm; padding:6mm; background:var(--teal); color:white; margin-top:7mm; }
  .callout h3 { font-size:12pt; }
  .callout p:last-child { margin-bottom:0; }
  .footer { position:absolute; left:18mm; right:18mm; bottom:8mm; border-top:1px solid var(--line); padding-top:2.5mm; display:flex; justify-content:space-between; color:var(--muted); font-size:7.5pt; }
  table { width:100%; border-collapse:collapse; font-size:8.7pt; }
  th { background:var(--teal); color:white; text-align:left; padding:2.7mm 2.5mm; }
  td { border-bottom:1px solid var(--line); padding:2.4mm 2.5mm; vertical-align:middle; }
  td.num { font-weight:700; text-align:center; width:15mm; }
  .pill { display:inline-block; border-radius:999px; padding:1mm 2.5mm; font-size:7.3pt; font-weight:700; white-space:nowrap; }
  .pill.good { background:#d8eadf; color:#235f45; }
  .pill.wait { background:#f4e5ca; color:#825719; }
  .fixes { display:grid; grid-template-columns:1fr 1fr; gap:4mm; }
  .fix { display:grid; grid-template-columns:11mm 1fr; gap:3mm; border:1px solid var(--line); border-radius:2.5mm; padding:4mm; min-height:39mm; }
  .fix-num { width:9mm; height:9mm; display:grid; place-items:center; border-radius:50%; color:white; background:var(--teal); font-size:7pt; font-weight:700; }
  .fix p { font-size:8.7pt; color:var(--muted); margin-bottom:0; }
  .audits { display:grid; grid-template-columns:1fr 1fr; gap:3.5mm; }
  .audit { border-left:3px solid var(--teal); background:var(--shell); padding:3.5mm 4mm; min-height:43mm; }
  .audit-head { display:flex; justify-content:space-between; color:var(--teal); font-size:8pt; font-weight:700; margin-bottom:1.5mm; }
  .audit h3 { font-size:9pt; line-height:1.25; }
  .audit p { color:var(--muted); font-size:7.8pt; margin-bottom:0; }
  .verify { display:grid; grid-template-columns:1fr 1fr; gap:5mm; }
  .panel { border:1px solid var(--line); border-radius:3mm; padding:5mm; }
  .panel h3 { color:var(--teal); font-size:11pt; }
  ul { margin:0; padding-left:5mm; }
  li { margin-bottom:2.5mm; }
  .evidence { display:grid; gap:4mm; margin:6mm 0; }
  .evidence article { display:grid; grid-template-columns:33mm 1fr; gap:5mm; padding:5mm; border:1px solid var(--line); border-radius:3mm; }
  .evidence strong { color:var(--gold); font-family:Georgia, serif; font-size:17pt; }
  .evidence p { margin:0; }
  .truth { background:var(--pale); border-left:4px solid var(--teal); padding:5mm; margin-top:6mm; }
  .truth p:last-child { margin-bottom:0; }
  @media print { body { background:white; } .page { margin:0; } }
</style>
</head>
<body>
<section class="page">
  <div class="kicker">Sthenara / approved target round</div>
  <h1>Site Build<br>Solution Document</h1>
  <div class="rule"></div>
  <p class="lede">A verified record of what is now fixed, how the site performs dimension by dimension, and what still requires real-world evidence before every target can be claimed.</p>
  <div class="metrics">
    <div class="metric"><strong>${shown}</strong><span>current evidence / 160</span></div>
    <div class="metric"><strong>${confirmed}</strong><span>confirmed facts / 160</span></div>
    <div class="metric"><strong>${target}</strong><span>target-ready / 160</span></div>
    <div class="metric"><strong>${met}/16</strong><span>targets met now</span></div>
  </div>
  <div class="callout">
    <h3>Outcome</h3>
    <p>All approved implementation work and all 17 audit findings are fixed. The evidence-based site score rose from 94 to ${shown}, and the confirmed-facts score rose from 67 to ${confirmed}. All 16 dimensions have target-ready components.</p>
    <p>Four scores remain below target only because real photographs, authentic reviews or a linked rating, and verified business/payment identity were not supplied. Those items were not fabricated.</p>
  </div>
  <div class="footer"><span>2 December 2026</span><span>01 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">Scorecard</div>
  <h2>Dimension by dimension</h2>
  <p>Current scores reflect visible evidence. Target-ready means the necessary component, content slot, validation, or workflow exists; it does not replace missing real-world proof.</p>
  <table><thead><tr><th>#</th><th>Dimension</th><th>Now</th><th>Target</th><th>Status</th></tr></thead><tbody>${scoreRows}</tbody></table>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>02 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">What is now fixed</div>
  <h2>Dimensions 1-8</h2>
  <div class="fixes">${fixedCards(0, 8)}</div>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>03 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">What is now fixed</div>
  <h2>Dimensions 9-16</h2>
  <div class="fixes">${fixedCards(8, 16)}</div>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>04 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">Audit closure</div>
  <h2>Findings 1-9</h2>
  <div class="audits">${auditCards(0, 9)}</div>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>05 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">Audit closure</div>
  <h2>Findings 10-17</h2>
  <div class="audits">${auditCards(9, 17)}</div>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>06 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">Verification</div>
  <h2>What passed</h2>
  <div class="verify">
    <div class="panel"><h3>Automated checks</h3><ul>
      <li><strong>npm run check:</strong> typecheck, lint, 7 test files, 112 tests, and never-print audit passed.</li>
      <li><strong>npm run build:</strong> 15 static routes plus the dynamic inquiry API passed.</li>
      <li>Totals, date rules, guest limits, inquiry validation, and content safety have unit coverage.</li>
      <li>No sample contact creates a live phone, Messenger, Viber, or email link.</li>
    </ul></div>
    <div class="panel"><h3>Production-browser checks</h3><ul>
      <li>Nine public pages returned 200; unknown routes returned the branded 404.</li>
      <li>Desktop hierarchy, image labels, title, links, and one-H1 structure were inspected.</li>
      <li>At 375 px: no horizontal overflow, mobile menu worked, and Ask and Book remained visible.</li>
      <li>Every unapproved operating value remained visibly tagged Sample.</li>
    </ul></div>
    <div class="panel"><h3>Inquiry workflow</h3><ul>
      <li>Book and Groups submit to the on-site endpoint.</li>
      <li>Success returns a reference number and next-step message.</li>
      <li>Past dates, invalid ranges, capacity violations, bad payloads, and excessive attempts are rejected.</li>
      <li>Production must use durable storage or CRM delivery when hosted on an ephemeral filesystem.</li>
    </ul></div>
    <div class="panel"><h3>Launch controls</h3><ul>
      <li>Robots disallow indexing while Sample values remain.</li>
      <li>Canonical, share image, Organization data, sitemap, and branded 404 are present.</li>
      <li>Set NEXT_PUBLIC_SITE_URL to the public domain at deployment.</li>
      <li>Allow indexing only after every Sample value is replaced and approved.</li>
    </ul></div>
  </div>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>07 / 08</span></div>
</section>

<section class="page">
  <div class="kicker">Evidence handoff</div>
  <h2>Four targets awaiting real inputs</h2>
  <div class="evidence">
    <article><strong>7 → 8</strong><div><h3>First screen</h3><p>Supply an approved hero photograph of the real Sthenara cabin on its actual site.</p></div></article>
    <article><strong>8 → 9</strong><div><h3>Cabin and room pages</h3><p>Supply the approved real cabin gallery, floor plan, and verified cabin specification.</p></div></article>
    <article><strong>2 → 7</strong><div><h3>Trust and proof</h3><p>Supply authentic reviews or a linked public rating, plus the verified business and payment-recipient identity.</p></div></article>
    <article><strong>7 → 8</strong><div><h3>Visual design</h3><p>Supply one consistent approved real photo set covering exterior, interior, amenities, access, and site context.</p></div></article>
  </div>
  <div class="truth"><h3>Truth standard</h3><p>The implementation is complete and target-ready at ${target}/160. The evidence-based score remains ${shown}/160 until these inputs exist. No review, rating, identity, award, registration, operating fact, or photograph was invented to force a target score.</p></div>
  <div class="callout"><h3>Deployment handoff</h3><p>Replace all Sample values in <code>src/content/site.ts</code>, set the public site URL, connect durable inquiry delivery and approved contact channels, rerun check and build, then lift the temporary robots block.</p></div>
  <div class="footer"><span>Sthenara Site Build Solution Document</span><span>08 / 08</span></div>
</section>
</body>
</html>`;

fs.writeFileSync(output, html, "utf8");
console.log(`wrote ${output}`);
