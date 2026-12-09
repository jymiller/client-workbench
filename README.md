# Client Workbench

A free, reusable workbench for client projects. Browse the fictional example, then adapt it for your own work. The static example runs directly in a browser. The local meeting application uses Python and SQLite, with no third-party Python dependencies.

The meeting application puts the client picture, people, latest conversation, next topic and commitments first. Expand the work timeline, deliverables with usage and evidence, before/during/result viewer, outcomes and history when needed. Earlier history stays collapsed. It includes dark mode, a phone layout, keyboard navigation and in-page links that stay inside a hosted iframe.

All example people, organizations, notes, dates, figures, artwork and outcomes are invented. This project was built from scratch; it contains no real client records or imported client code or history.

## Start with the meeting runtime

The local application includes the reviewed Paper Harbor screens, a Python service and SQLite storage. It brings the client photo, latest conversation, next topic and expectations to the top, with an expandable work timeline below.

Requires Python 3.10 or newer. Clone this repo, then run:

```sh
git clone https://github.com/jymiller/client-workbench.git
cd client-workbench/meeting-runtime
python3 workbench.py serve
```

To try the complete flow with browser buttons, start the server in demo mode instead:

```sh
python3 workbench.py serve --demo
```

Open http://127.0.0.1:8765/demo. Click **Meeting ended**, then **Summary received**. The conversation first shows its summary pending, then shows the decision, next topic and commitment. **Reset demo** restores the starting example. The demo uses its own .local/demo.sqlite3 database. The ordinary runtime stores client meetings in .local/meetings.sqlite3. Stop the current server with Ctrl-C before switching modes.

For an adapter or the command-line example, use ordinary serve mode.

Open http://127.0.0.1:8765/. In another terminal in the same directory, simulate a digital meeting ending and then its summary arriving:

```sh
python3 workbench.py ingest examples/ended.json
python3 workbench.py ingest examples/summary.json
```

The open page refreshes after each stored update. Repeated notifications and delayed older revisions are handled safely. [The runtime guide](meeting-runtime/README.md) explains the input contract, MCP/API handoff, data storage and deployment boundary. Audio and screen-share references are fictional. A real meeting provider and its media processing are integration work for your project.

The original static demo and its walkthrough remain below. The local runtime contains the newer client-first interface.

## See the original static demo in action

[Watch the captioned walkthrough](docs/media/client-workbench-walkthrough.mp4) · [Browse the visual tour and chart](docs/SHOWCASE.md) · [Read the text walkthrough](docs/WALKTHROUGH.md)

![Client Workbench fictional demo](docs/visuals/overview.png)

## Quick start

Download the repository ZIP or clone it, then open `index.html`. For local HTTP serving:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Visit http://127.0.0.1:8000 and stop the server with Ctrl-C.

## Use it for another project

On GitHub, choose **Use this template** to start a new repository. Choose private visibility when working with confidential project data. You can also make a local standalone copy without Git:

```sh
python3 scripts/new-project.py ../my-workbench --name "My project"
```

For the meeting application, use a GitHub template clone or copy the entire meeting-runtime directory into a new customer project. Edit meeting-runtime/web/client-data.js and its local assets, and replace all fictional baseline records before client use. Each runtime directory has its own database.

The static-project script creates a new folder, preserves the license notices, updates the branding and never overwrites an existing directory. It starts with the fictional demo content, clearly labelled. It copies no Git history and does not publish anything. From a downloaded standalone project without the script, copy the site files into another new folder instead.

Edit **client-data.js** to replace the example:

| Data | What to change |
| --- | --- |
| studio, pageTitle, footer | Branding and project name |
| exampleLabel, exampleNote | Audience/context label; retain the fictional label while demo content remains |
| client | Client profile, purpose, people/roles, shared goals, agreements and success criteria |
| title, summary, status, updated, metrics, release | Current work, dated status and release uncertainty |
| deliverables | Visibility, actual usage, observed outcome and supporting evidence |
| stages | Before/during/result assets, descriptions and alternative text |
| relationship | Fictional visual cards, next review, earlier asks, parked items and standing facts |
| calls, next, questions, history | Decisions, owners, dates, outcome questions and older context |

Keep the object structure and use empty lists for sections without entries. Keep at least one viewer stage and one relationship card. Replace the local SVG assets with files you have permission to share and update their alternative text and captions. Presentation is in `styles.css`; behavior is in `app.js`. Text from the data file is inserted as text, not HTML. Keep asset paths local to your workbench.

“Shared” means sent or presented; “available” means accessible without confirmed receipt; “prepared internally” means not shared. None proves use. Record usage and evidence separately, distinguish targets from observations, and do not treat a reviewed prototype as a confirmed release. See METHOD.md.

## Hosting and privacy

Any static host can serve the site files, with relative paths intact. In an iframe, allow scripts; navigation targets the current frame. Optional theme storage failures are handled. The page needs JavaScript and shows a notice if scripts are disabled. Theme preferences are scoped by page path when multiple projects share an origin.

This template has no authentication. Every included file is readable by a visitor, including the data file and collapsed history. Collapsing is organization, not access control. Keep confidential adaptations in appropriately protected hosting and repositories. There is no automatic publishing workflow.

## Keyboard and theme

Use Tab for links and controls. In the viewer, left/right arrows move between stages; Home and End jump to the first and last stage. Enter/Space activate buttons. Native details/summary opens history. The theme follows your system until you choose a preference.

## How to credit this

**Client Workbench by John Y Miller — https://github.com/jymiller/client-workbench. Code: Apache-2.0. Written content and artwork: CC BY 4.0.**

Keep applicable code notices and include the Apache license and NOTICE in redistributions. For shared written content and artwork, provide attribution, link to the source and CC BY 4.0, and indicate changes. No visible credit badge is required. This is free to use, including commercially, under the applicable licenses; it is not a public-domain dedication. LICENSING.md defines the scope for code, prose and mixed files. CITATION.cff provides citation metadata.

## What is ready

The repository includes the working fictional interface, persistent local meeting storage, repeat-safe ingestion, browser refresh after updates, a JSON read API, sample input files and local integration instructions. The example end notification appears while its decision summary is pending. A later revision adds the summary and priorities to the same meeting.

Provider authentication, signed webhooks, transcription, image/video analysis, media playback and shared production hosting are work for the integrating project. The runtime is a local implementation starter. Current source references are display text. They do not open a recording.

## Verification

The published meeting starter was checked from a fresh clone. Its isolated test covers screen and asset delivery, notification and summary ingestion, retries, older revisions, conflicting revisions and malformed priorities:

```sh
python3 meeting-runtime/test_runtime.py
```

The reviewed client-first interface was separately exercised for phone layout, contact dialogs, collapsible sections, keyboard viewer controls and dark mode. The older walkthrough video and visual tour above show the original static design.


`TEST-RESULTS.md` records completed checks and limitations. Optional tests:

```sh
# Python Playwright with Chromium installed:
python3 tests/smoke.py
# Or provide an existing Chromium executable:
CHROMIUM_EXECUTABLE=/path/to/chromium python3 tests/smoke.py
# Optional DOM checks with a separately installed jsdom:
node tests/dom-check.cjs /path/to/node_modules/jsdom
python3 tests/new-project.py
```

Tests exercise keyboard viewer controls, theme persistence and restricted storage, client rendering, native history controls, section navigation, sandboxed iframe behavior, narrow screens, safe text insertion and new-project generation. Browser screenshots are written to ignored `review/`; test dependencies are not part of the shipped page.
