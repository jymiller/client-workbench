# Browser verification

Run: 2026-12-09T00:46:19.484552+00:00 · automated headless Chromium via Playwright.

- PASS: Current status, three visibility labels, per-deliverable usage/outcome/evidence, release caveat and collapsed history render.
- PASS: Viewer supports click, arrow wraparound, Home/End, roving focus, linked panels and all three local assets.
- PASS: Keyboard opens/closes history; section links update the fragment and focus the destination.
- PASS: Client context, carousel click/keyboard/wraparound, expandable conversations, collapsed context panels and expandable evidence timeline work.
- PASS: Dark mode toggle persists across reload; desktop light/dark review screenshots saved.
- PASS: 390 px and 320 px phone layouts have no horizontal overflow; screenshots saved.
- PASS: Sandboxed iframe without same-origin storage supports section navigation, theme and viewer; parent URL stays unchanged.
- PASS: HTML-like content in the client data renders literally, without creating markup.
- PASS: No page exceptions, failed HTTP responses or external requests during the browser checks.

Limitations: Chromium only; no manual screen-reader or Safari/Firefox run. Screenshots contain only the invented demo. The page made no external network requests during the tests.

Additional checks: JavaScript and Python syntax, DOM rendering and blocked storage, new-project creation with quoted branding, refusal to overwrite an existing project, preserved explanation assets and notices, HTML fragment targets and SVG markup all passed.

Public-source review: only the newly authored generic example and documentation are included. The private handoff, source screenshots, previous legal drafts and existing Git history are excluded.

Media verification: the captioned walkthrough is H.264, 1280 × 800, 36.84 seconds, with no audio; chart counts correspond to the three fictional deliverable records.
