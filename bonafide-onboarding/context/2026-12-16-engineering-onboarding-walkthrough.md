# Engineering onboarding walkthrough (Dec 16)

Call between the onboarding owner and an [Engineering lead] (names replaced by roles). Recorded with permission. This is a structured summary, not a verbatim transcript.

## What engineering does when a ticket arrives
Each step is an Airflow DAG. A master DAG runs them in order and waits on each one.

| # | Step | What it does |
|---|---|---|
| 1 | **Config record** | One record per brand: brand name, industry (hospitality or DMO), and settings: stages to skip (for example skip crawl if last month's data is reused), which properties to load (for an existing customer, only the new ones), which AI models to ask, which prompt collections to use. Created by hand or by a script. |
| 2 | **Trigger** | Starts the master DAG with the config ID and a **measure date** (default today; can be set for a later day). Today this is a command in a terminal. There is no UI. |
| 3 | **Ingestion** | Reads brands, properties, **competitive/peer sets** and website addresses from the **Google sheet** (a copy of the master template), writes them to a collection, then sets up the brand database (copies topics, traveler types, properties, keeping the newest version of each). |
| 4 | **Crawl** | Crawls each property's website. A failed crawl retries gently, then falls back to a Google-based collector. |
| 5 | **RAG prep** | Chunks the pages and builds embeddings. Answers come from sources in this order: official website, then secondary sources (for example hotel portal records), then additional systems of record or the product catalog, then curation agent answers from Gemini. Curation agent answers are stored as **Unverified**. Questions with no answer stay blank. |
| 6 | **Interrogation** | Asks five AI models every prompt (about 1,000 per property for hospitality), then extracts short answers from the raw responses. |
| 7 | **Grading** | Scores each AI answer against the official or verified answer (0 to 4 stars = 0, 25, 50, 75, 100%). Modules: accuracy, visibility, bias, performance (by traveler type, ranked against the peer set), perception. Bands: excellent 75 to 100, fair 60 to 75, poor below 60. |
| 8 | **Metrics, post-processing** | Merges curated data without overwriting records a customer verified, writes the monthly time series point, fills empty topic paths. |
| 9 | **Validation, push** | Read-only checks (empty prompts, blank or duplicate records, citations, UI rules), then the data is pushed to the platform. |

## Things that matter for automation
- **Everything is triggered by hand today**, step by step. An engineering UI with one button (brand, measure date, settings, then the whole run) is in progress, target "a few days to one or two weeks", and the extra scripts engineers run outside the DAGs are being folded in.
- **Manual scripts outside the DAGs** are sometimes forgotten, which causes UI problems. The latest month's time series point is sometimes missing and needs a ticket to the developers.
- **The sheet is the input.** Ingestion reads brand, property, peer set and website from the Google sheet. So the engineering sheet rows our skill writes are what engineering consumes, and the peer set in them is what performance and perception are graded against. The customer-facing copy can be retired; the data it carried cannot.
- **Process change under discussion:** curation before crawling. No detail yet.
- **Edge case in the next onboarding:** a customer with three properties, where two hotels share one building and need both sites crawled but are onboarded as one property.
- Engineering offered to include the onboarding owner in the next real onboarding so they can shadow it.

## What this means for our plan
1. The build can't be automated end to end until the one-button trigger exists. The shape to aim for is a skill that fills in the config (brand, industry, settings, measure date) and calls the trigger once it's an API or UI action.
2. The onboarding ticket should state the settings engineering needs to choose: properties to load, stages to skip, and the measure date. Added to the ticket template.
3. The 7-business-day promise depends on this automation. With each DAG triggered by hand, the pipeline is the bottleneck, not our handoff.
4. Final review candidates: latest-month time series point present, curation answers marked Unverified, verified records unchanged.

## Open questions
- Who owns the trigger and what is the target date for the one-button UI?
- Does the curation-before-crawl change alter the order, and the final review?
- How are two properties in one building represented in the sheet and in the platform?
