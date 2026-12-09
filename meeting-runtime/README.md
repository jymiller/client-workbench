# Client Workbench · digital meeting starter

Run the reviewed Paper Harbor interface and update it at the end of a digital meeting. A local Python service stores meeting revisions in SQLite and serves both the screens and a JSON read API. Requires Python 3.10 or newer. All included client material is fictional.

## Run it

Unzip the package, open a terminal in the folder containing this README, and run:

    python3 workbench.py serve

To try the complete flow with browser buttons, start the server in demo mode instead:

```sh
python3 workbench.py serve --demo
```

Open http://127.0.0.1:8765/demo. Click **Meeting ended**, then **Summary received**. The conversation first shows its summary pending, then shows the decision, next topic and commitment. **Reset demo** restores the starting example. The demo uses its own .local/demo.sqlite3 database. The ordinary runtime stores client meetings in .local/meetings.sqlite3. Stop the current server with Ctrl-C before switching modes.

For an adapter or the command-line example, use ordinary serve mode.

Open http://127.0.0.1:8765/ and leave the page open. In a second terminal in the same folder, send the end-of-meeting notification:

    python3 workbench.py ingest examples/ended.json

The last conversation changes immediately on ingestion and the open page picks it up within about two seconds. The decision is marked pending. When the transcript or recording summary arrives, run:

    python3 workbench.py ingest examples/summary.json

The same conversation now shows the decision, references to moments in the audio and screen share, the next discussion topic, and the task due on 14 Dec. Expand the latest conversation to see its evidence. Restarting the server preserves updates. The review guide is at /review.html.

## Connect a meeting tool

Have your local MCP or API adapter invoke the following command from this directory, passing UTF-8 JSON on standard input. The examples are the input contract. A successful exit means the update was committed or already handled. An invalid event exits nonzero.

    python3 workbench.py ingest -

Send the end event immediately, even if recordings are still processing. Use a stable provider meeting occurrence ID, an end timestamp with timezone, a title, and integer revision 1. Send the complete updated meeting with the same ID and a higher revision when enrichment finishes. Replay is safe. Older revisions are ignored. Conflicting content at the same revision fails. Each revision is a full snapshot, including its complete priority list.

Audio, screen recordings, shared whiteboard images, and explainer videos can each be cited in the sources array using a display label and an optional timestamp or frame description. The adapter supplies extracted observations and keeps credentials and raw media in its own storage. This starter includes the ingestion boundary and working example. Provider sign-in, webhook verification, transcription, and media playback belong in the integrating project.

## Use your own stack

GET /api/meetings returns normalized meeting records as JSON. Use them in another frontend or reuse the Python ingest function in a trusted local process. web/ contains the complete screens, styling, fictional storefront and prototype assets. web/client-data.js holds the editable client profile and illustrative baseline content. Incoming meeting snapshots drive the header, conversation list, next review and expectations. The timeline, outcomes and prototype assets remain separately editable.

Use one extracted folder per customer. Replace the entire fictional baseline including call history before using real records. The first ingested meeting takes precedence over the demo meeting regardless of its date. Imported meetings are then sorted by end time in the interface. The service binds to loopback; the database lives in .local/ outside the served web directory. Run the service on the same machine as your adapter. A shared deployment needs its own authentication, access controls and transport configuration.

## Verify and credit

Run `python3 test_runtime.py` for the isolated HTTP and ingestion smoke test. See LICENSING.md, NOTICE and CITATION.cff for attribution. Source project: https://github.com/jymiller/client-workbench.
