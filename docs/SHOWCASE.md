# A hackathon-style tour

Client Workbench is a small working project, with a fictional client and an explanation you can browse, watch and adapt.

[Watch or download the captioned walkthrough](media/client-workbench-walkthrough.mp4). It has on-screen explanations and no audio. The [text walkthrough](WALKTHROUGH.md) covers the same steps.

![Fictional Client Workbench overview](visuals/overview.png)

## Explore the working demo

Open `index.html`. Start with current status, then read the client context. Expand a deliverable to see its usage, observed outcome and evidence. Use the before/during/result tabs. In the relationship section, browse visual cards, expand a conversation, and open the standing facts. Switch to dark mode or try the page on a phone.

![Fictional relationship layout: visual cards, recent conversations and next actions](visuals/relationship.png)

## What the chart means

![Three fictional deliverables: one shared, one available, one prepared internally](visuals/evidence-chart.png)

These are counts of demo records, not adoption or impact metrics. One deliverable was discussed in an invented review, one has unverified usage, and one was used only in internal planning. No production release or measured customer improvement is confirmed. The underlying counts are in [example-counts.json](media/example-counts.json).

## How the pieces fit

```mermaid
flowchart LR
  D[client-data.js: project content] --> B[app.js: behavior and safe text rendering]
  A[Local fictional assets] --> B
  H[index.html: page structure] --> P[Working project page]
  S[styles.css: layout and theme] --> P
  B --> P
  P --> R[Review: status, context, usage and evidence]
  R --> N[Agree next actions and outcome questions]
```

Use the GitHub template or `scripts/new-project.py` to start another project. The data file changes; the page structure and behavior are reusable.

## Media and future integrations

All images and the recording here were newly generated from this fictional example. No client screenshots, recordings, notes or links are included. Rebuild the package with `scripts/make-demo.py` after installing Playwright/Chromium, matplotlib and ffmpeg separately. Browser verification is documented in TEST-RESULTS.md.

The assets can support a future Milbird presentation or a J Plus One video. This repository does not connect to those services, publish to YouTube or modify the Predictive Analytics Playbook. Choose the publication destination and presentation context before doing that work.
