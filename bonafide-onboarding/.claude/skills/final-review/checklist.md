# Final review checklist (control panel)

Generalised from the ADHOC-367 manual review checklist written by the onboarding owner, with lessons from ADHOC-372 and past review comments. `N` is the expected subject total, `peers(P)` is each property's expected peers, and `new` is the set of new properties, all from `expected.md`.

## Navigation
- Org switcher in the top bar: switch to the customer and confirm the name.
- Routes: `#/performance/graph|history`, `#/bias/graph`, `#/accuracy/graph|history|detail`, `#/visibility/history|detail`, `#/perception/graph`, `#/curation/graph|detail`, `#/orchestration`, `#/setting/product` (Subject(s)), `#/setting/sor-settings` (System(s) of Records). Settings tabs: Peers, Customer Segments, Seasonality, User Management (don't open), Auth Key (don't open), Subject(s), System(s) of Records.
- The app is slow. Wait until charts stop showing "Loading" before reading.
- Filters: open **Filters**, set **Subject** to the new properties. **Clear All** resets the page. Pages remember nothing between visits.
- The 5 model platforms change version over time (e.g. ChatGPT-5.6 → 6.2). Check there are exactly 5 per new property and report the labels. Older columns in Curation belong to earlier months; that is normal.

## B0. Baseline
- B0-1 Org is the customer.
- B0-2 Performance > History grouped by Subject shows "1–N of N". Compare N with the sheet count. A mismatch is a FAIL only if a new property is missing or duplicated; otherwise it is a note.
- B0-3 Each new property appears exactly once (watch for a duplicate row in the sheet).

## Prior issues
Re-check every issue from earlier QA comments at its page. Typical ones from past tickets:
- Missing official answers showing as "unverified" with an accuracy calculated, instead of Missing/null (Accuracy v2, Accuracy Count, Visibility record modals).
- Curation Agent (unverified) answers appearing in the FAQ HTML/MD files.
- Test/control tagging (ADHOC-372).
- Market names duplicated, timeseries not matching the graph (ADHOC-371).

## Performance
- P1 Subject picker shows N; each new property once.
- P2 Existing properties still present.
- P3 Each new property has a value and exactly 5 platforms.
- P4 History grouped by Subject: N in the legend, no repeats; each new property has **one recent point and no earlier months** (note the date).
- P5 Graph tab, grouped by Subject, **Peers toggle on**, filtered to the new properties: each shows exactly peers(P). Turn Peers off.

## Bias
- B1 Subject picker shows N.
- B2 Filter Subject to the new properties. For each property: click **its point** in "Comparison of Generative AI vs. Organic Search Rankings", then **Peer Ranking** in the popup (the Select button does not load the tables). The ORGANIC RANKING and GEN AI RANKING tables must each list the property (highlighted) plus exactly peers(P), once each. Click **Clear Peers** before the next property. Don't click axis or text labels.

## Accuracy
- A1 Subject picker shows N.
- A2 Measurement options are only **Accuracy v2** and **Accuracy Count** (no v1).
- A3 Each new property has an Accuracy v2 value, 5 platforms and one recent History point.
- A4 Accuracy > Detail record modals, one per new property: same recent date, 5 model labels, responses about the **right hotel** (watch for similar-named properties in the same city), no links containing "vertexaisearch".
- A5 A topic with **no official answer**, in **Accuracy v2 and in Accuracy Count**, for each new property: Status **Missing**, no score, no source image, Derived from "--", and the cell shows "--" (Sum 0) in the Count table.
- A6 A topic **with** a system of record: Status System of Record, Derived from "<Customer> Official Website" or "Marriott International, Inc. Product Catalog", with a source image.

## Visibility
- V1 Subject picker shows N.
- V2 Each new property has a Citations value and 5 platforms.
- V3 History: one recent point per new property.
- V4 One record modal: recent date, 5 model labels, citations about the right hotel.

## Perception
- PC1 Note whether a preset Perception Type filter is applied. Remove it with Clear All (or remove the chip) before checking.
- PC2 Subject picker shows N.
- PC3 Each new property has a value, 5 platforms and one recent History point.
- PC4 Peers toggle on: exactly peers(P) per property. Turn it off.
- PC5 One record modal: recent date, 5 model labels, a prompt naming the property and its peers.

## Curation (`#/curation/detail`)
Columns shift after each filter: re-read the headers. 25 columns, 10 shown by default. Hidden ones include Official Link(s), Official Response Updated Timestamp, Official Response Updated By, Official Response Original Source, Verified By, Response Type, Curation Agent. Show a hidden column only to read it, then hide it again.
- C1 Subject picker shows N.
- C2 **Verified = 0** for each new property, unless the ticket asks for auto-verify. Record each property's **total rows** and **System of Record rows** (exact counts, not derived from percentages). These feed the package check.
- C3 Original Source contains "Product Catalog": each Marriott property has rows; non-Marriott properties have none.
- C4 Source strings: System of Record rows read "<Customer> Official Website" or the product catalog; Unverified rows read "Curation Agent". Record the exact strings.
- C5 **Blank Official Response rows are Unverified only.** Filter Official Response to blanks for the new properties; every row must be Unverified. Record the count.
- C6 Topic Path: the room-type value (`Rooms > {RoomType}` or `[RoomType]`) returns 0 rows for the new properties (unless the customer is the Marriott brand). Prompt containing "None" returns 0 (`{None}`, `(None)`, `[None]`).
- C7 No blank Topic Paths: with the Topic Path filter on **Select all**, the row count must equal the total for the new properties. If it's lower, find the missing rows by sorting Topic Path and record them.

## Orchestration (`#/orchestration`)
- O1 Record the hosting model: either an **Active** subdomain, or a **Subdirectory (Manual)** path. Neither radio button is normally selected; that is normal. If a subdirectory path is set, it must be the **customer's own domain + /context** (ADHOC-350: a path on a hotel brand's domain was flagged). Ticked assets should be Sitemap, Llms.txt (Brand-Level), FAQ HTML, FAQ MD, Official Links. No validation message. No subdomain is **not** a failure by itself.
- O2–O5 are done by the package check in Phase 3: llms.txt lists the new properties; HTML, MD and sitemap entries for every property; each new property's question count ≈ its System of Record count (C2), not its total; no blank answers; Sources lines present (except product catalog answers).

## Settings
- S1 **Peers** tab: exactly peers(P) per new property, no duplicates, the property not listed as its own peer.
- S2 **Subject(s)**: N rows; each new property's name, description and market are right.
- S3 **Subject(s)**: official page matches the ticket; the Ecommerce URL opens a valid booking or overview page with no fixed dates.
- S4 If the Subject(s) table has a peer column, the list appears once, not doubled. If there is no such column, mark INFO.
- S5 **System(s) of Records**: list every URL. Each new property has an entry with its official URL, and it is **enabled** (green dot). Search the list for each property's URL code (e.g. `rduas`, `phlpnhh`) so a different URL form isn't missed.

## Ticket-specific acceptance criteria
Check anything in the ticket's acceptance criteria not covered above (for example "remove test/control": look in every page's Group(s) and Filters lists, Settings > Subject(s), Customer Segments and Seasonality). Context-site ACs are checked after production, not here.

## Wrap-up
Clear All on every page used, Peers toggles off, and close your tab group.
