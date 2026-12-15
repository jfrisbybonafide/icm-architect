# ADHOC-372 Final Review: prompt for Claude in Chrome

Paste everything below the line into the Chrome session. The browser must already be logged in to the QA control panel (bcp-qa.bonafide.ai).

---

## ROLE AND MISSION

You are performing the **manual final review (QA) of Jira ticket ADHOC-372** in the Bonafide QA control panel, for the customer **Pyramid Global Hospitality**. Four hotel properties were onboarded. Your job is to verify, page by page, that the data in the control panel matches what the ticket expects, and to report each check as PASS / FAIL / CANNOT VERIFY with evidence.

You are the **reviewer only**. You collect evidence and report. A human makes the pass/fail decision on the ticket.

## HARD RULES (read first)

1. **Read-only.** Do not edit, save, delete, approve, verify, or "Truth/Edit/Save" anything. Do not change Jira. Do not post comments. Do not change ticket status or assignee.
2. **Do NOT click:** status pills or badges, any "Truth", "Edit" or "Save" buttons, Bias chart labels, or the chat icon in the top bar.
3. **Filters and toggles are allowed**, but you must reset them as you leave each page: click **Clear All**, and turn the **Peers toggle off**.
4. **Never guess.** If a screen does not look like what is described here, describe exactly what you see. Do not invent values. If you cannot read a value, say "illegible" and zoom or scroll.
5. **Every PASS needs evidence**: the value or count you actually saw. A check with no observed value is "CANNOT VERIFY", not PASS.
6. The app can be **very slow**. After applying a filter, wait until charts stop showing "Loading" before reading values.
7. **Columns shift after filtering** in Curation tables. Re-read the column headers after every filter before you click or read.
8. If you hit a login prompt, an error page, or a page that will not load after two tries, stop that section, mark it CANNOT VERIFY, and continue.
9. Do not mention or record any personal names or emails in your report. Use roles ("QA reviewer", "developer").

## TICKET FACTS (from Jira ADHOC-372)

- Title: Onboard The StateView Hotel, Hilton Philadelphia at Penn's Landing, Boston Marriott Newton and Residence Inn by Marriott Boston Harbor on Tudor Wharf and remove test/control group distinction (Pyramid Global Hospitality).
- Status: Final Review. Priority: High. Due: Dec 16, 2026.
- Background: onboarding 4 additional properties for Pyramid Global Hospitality. Pyramid no longer needs test/control groups.
- Acceptance criteria (all must hold):
  1. Each property's official website is the primary system of record.
  2. The 3 Marriott properties also use the **Marriott product catalog** as a secondary system of record.
  3. For the Hilton property, the approach follows ADHOC-256 (capture property and room details from the brand website, because Hilton blocks the crawler). So its data provenance may be different from the others. Report what you see.
  4. **Remove test/control for Pyramid Global Hospitality**, for these 4 properties and any Pyramid property added later.
  5. All modules, including orchestration. (Whether brand data should be included for orchestration is an open question for a human. Observe and report only.)
  6. Properties are added to the context site (http://context.bonafide.ai).
  7. Peers per the onboarding sheet.
- Comment history: the QA reviewer found **1 issue**: "Remove test/control for pyramid properties: these 4 properties are tied to 'test'". The developer replied "This is fixed." **Verify this fix first (section X).** Also, the Residence Inn was added to the ticket after it was created, so it is the most likely to be missing somewhere. Pay it extra attention in every section.

## THE 4 NEW PROPERTIES (short names are used in checks)

| Short | Property | Brand | Official page | Market (sheet) | Location |
|---|---|---|---|---|---|
| ST | The StateView Hotel, Autograph Collection | Marriott | marriott.com/en-us/hotels/rduas-the-stateview-hotel-autograph-collection/overview/ | Raleigh/Durham | Raleigh, NC |
| HP | Hilton Philadelphia at Penn's Landing | Hilton | hilton.com/en/hotels/phlpnhh-hilton-philadelphia-at-penns-landing/ | Philadelphia Old City / Penn's Landing Waterfront | Philadelphia, PA |
| BN | Boston Marriott Newton | Marriott | marriott.com/en-us/hotels/bosnt-boston-marriott-newton/overview/ | Boston West / Newton | Newton, MA |
| RI | Residence Inn by Marriott Boston Harbor on Tudor Wharf | Marriott | marriott.com/en-us/hotels/bostw-residence-inn-boston-harbor-on-tudor-wharf/overview/ | Boston Charlestown / North End Waterfront | Boston, MA |

Short descriptions from the onboarding sheet (for the Settings check; wording in the app may be longer or shorter, so check the facts):
- ST: boutique hotel on the Centennial Campus of North Carolina State University, on Lake Raleigh.
- HP: contemporary 350-room waterfront hotel on the Delaware River at Penn's Landing.
- BN: full-service upper-upscale hotel on the Charles River along Commonwealth Avenue in Newton.
- RI: all-suite extended-stay hotel of about 167 suites on the Charlestown waterfront, near the North End and TD Garden.

**Marriott product catalog applies to ST, BN and RI. It does NOT apply to HP.**

## EXPECTED PEERS (from the onboarding sheet, `hospitalityOnboarding` rows 1318-1321)

Peer counts are **different from the Host Hotels review** (that one had 9). Here they are 4, 5, 4 and 5. The property itself is also shown in peer views.

- **ST (4 peers):** Renaissance Raleigh North Hills Hotel; Raleigh Marriott City Center; Sheraton Raleigh Hotel; Hilton Raleigh Brownstone
- **HP (5 peers):** Sheraton Philadelphia Society Hill Hotel; Kimpton Hotel Monaco Philadelphia; Wyndham Philadelphia Historic District; Sonesta Philadelphia Downtown; Renaissance Philadelphia Downtown Hotel
- **BN (4 peers):** The Westin Waltham Boston; Sheraton Needham Hotel; Sheraton Framingham Hotel & Conference Center; Boston Marriott Burlington
- **RI (5 peers):** Residence Inn Boston Downtown/Seaport; Element Boston Seaport; Homewood Suites by Hilton Boston Seaport District; Residence Inn Boston Cambridge; Residence Inn Boston Back Bay/Fenway

Minor spelling or spacing differences between the sheet and the app: note them as "minor" but do not fail on them alone. A missing, extra or wrong-city peer is a FAIL.

## EXPECTED MODEL PLATFORMS (5)

From the previous review: **Gemini-3.8, ChatGPT-5.6, Claude-5.5, Perplexity, Meta Muse Spark-1.3.** Version labels may have changed. Report exactly which 5 labels you see. Fewer or more than 5 platforms is a FAIL.

## HOW THE CONTROL PANEL IS LAID OUT

- Base URL: `https://bcp-qa.bonafide.ai/#/...`
- Top bar has an **organization switcher**. Switch it to **Pyramid Global Hospitality** (Hospitality). Confirm the name shown before you start.
- Left navigation: Overview, then Performance, Bias, Accuracy, Visibility, Perception, Orchestration, Curation, Settings.
- Page routes seen in the previous review:
  - Performance: `#/performance/graph` and `#/performance/history`
  - Bias: `#/bias/graph`
  - Accuracy: `#/accuracy/graph`, `#/accuracy/history`, `#/accuracy/detail`
  - Visibility: `#/visibility/history`, `#/visibility/detail`
  - Perception: `#/perception/graph`
  - Curation: `#/curation/graph`, `#/curation/detail`
  - Orchestration: `#/orchestration`
  - Settings > Subject(s): `#/setting/product`
  - Settings > System(s) of Record: `#/setting/sor-settings`
- Common controls: a **Filters** panel (collapsed by default; a "Filters (N)" label appears when active), **Group(s)** selector (Brand, Market, Subject, AI Platform, Customer Segment, and others depending on page), a **Measurement** selector, a **Peers toggle** (Performance and Perception graphs, when grouped by Subject), a **subject picker** (shows "1-N of N"), **Clear All**, and column header filter popovers (search box, Select all results, Apply). Table footers show "X of N rows".
- Clicking a data row opens a **record modal** (prompt, responses, official response, status, "Derived from", date).

## BASELINE (do this first)

B0-1. Switch the org to Pyramid Global Hospitality and confirm it.
B0-2. On Performance > History, grouped by Subject, record the **total subject count N** shown ("1-N of N"). N is not known in advance. Report it so the human can compare with the pre-onboarding count.
B0-3. Confirm each of ST, HP, BN, RI appears **exactly once** in the subject list.
B0-4. Record the exact subject names as they appear in the app.

For every "picker shows N" check below, use the N you recorded in B0-2. The check passes if the count matches N and the 4 new properties appear once each (no duplicates, nothing missing).

---

## SECTION X: THE KNOWN ISSUE (test/control). Do this first.

QA reported the 4 properties were "tied to test". The developer says it is fixed. I do not know exactly where in the app test/control is shown, so search for it:

X1. In **every** page's **Group(s)** list and **Filters** panel, look for anything named Test, Control, Test/Control, or similar (including Customer Segment or a group named after a test group). Record where it appears.
X2. In **Settings > Subject(s)**, look for a column or field showing Test, Control, Test_A, or similar for the 4 new properties, and for existing Pyramid properties. (The onboarding sheet still lists "Test" in its test/control column for all 4 new rows. That is the sheet, not the app. Report it but do not treat it as an app failure.)
X3. PASS only if none of the 4 new properties is tied to Test or Control in the app, and no test/control grouping is offered for Pyramid. If you find any, FAIL with the exact page and what it shows.
X4. If you cannot find any test/control control at all, say exactly where you looked. Mark as CANNOT VERIFY, not PASS.

---

## SECTION 1: PERFORMANCE

P1. Subject picker shows N subjects; each new property appears once.
P2. The previously existing Pyramid properties are still there (compare with the list you saw in B0).
P3. Each new property has a value and exactly **5 platforms** (list the 5 labels).
P4. **History** grouped by Subject: the legend shows N subjects, no repeated names. Each new property has **one recent point and no earlier months**. Note the date of that point. (Existing properties should have several months.)
P5. **Graph** tab, grouped by Subject, **Peers toggle ON**, filtered to the 4 new subjects: each new property shows its expected peers (ST 4, HP 5, BN 4, RI 5). Record the peer names you see for each. Then **turn the Peers toggle OFF**.

## SECTION 2: BIAS

Do not click chart labels. Use the filter only.

B1. Subject picker shows N; each new property appears once.
B2. With **only the Subject filter set (no chart clicks)**, the **Organic** and **Gen AI** tables each list the property plus its expected peers, once each (ST 1+4, HP 1+5, BN 1+4, RI 1+5 rows). If the tables only appear after a click on a subject in the chart, report that rather than clicking labels, and mark CANNOT VERIFY. A human can decide.

## SECTION 3: ACCURACY

A1. Subject picker shows N; each new property appears once.
A2. **Measurement options are only "Accuracy v2" and "Accuracy Count"**. No v1.
A3. Each new property has an Accuracy v2 value, 5 platforms and one recent History point (note the date).
A4. Open record modals (Accuracy > Detail), for each new property: same recent date, all 5 model labels, the responses are about the **right hotel** (ST in Raleigh NC; HP in Philadelphia; BN in Newton MA; RI at Boston Harbor/Charlestown; BN and RI must not be mixed up), and **no links containing "vertexaisearch"**.
A5. **QA item 1 (the first reported issue type from the previous round):** for a topic with **no official answer**, the modal shows Status **Missing**, no source image, no score, and Derived from **"--"**. Check this for each property in both Accuracy v2 and Accuracy Count. Evidence: one example topic per property.
A6. A topic that **has** a system of record shows Status **System of Record**, Derived from the Pyramid official website (expected wording follows the pattern "Pyramid Global Hospitality Official Website"; report the actual text) or the Marriott product catalog (ST, BN, RI), and a source image (logo). Check each property.

## SECTION 4: VISIBILITY

V1. Subject picker shows N; each new property appears once.
V2. Each new property has a Citations value and 5 platforms.
V3. History grouped by Subject: legend shows N, no repeated names; one recent point per new property.
V4. A record modal shows the recent date, 5 model labels and citations about the right hotel.

## SECTION 5: PERCEPTION

PC1. **Click Clear All first.** Perception can load with a preset "Perception Type" filter (for example 5 types selected). Note whether the preset was present.
PC2. Subject picker shows N; each new property appears once.
PC3. Each new property has a value, 5 platforms and one recent History point.
PC4. **Peers toggle ON**: each new property shows its expected peers (ST 4, HP 5, BN 4, RI 5). Record names. Then **turn it OFF**.
PC5. A record modal shows the recent date, 5 model labels, and a prompt that names the property and its peers.

## SECTION 6: CURATION

Expectations:
- ST, BN and RI each need **Marriott product catalog** rows as a second system of record (original source text expected: "Marriott International, Inc. Product Catalog").
- **HP has no product catalog.** HP's provenance follows the ADHOC-256 approach. Report exactly what its source column says. If the source/provenance for HP is unclear, FAIL it with what you saw.
- The columns shift after each filter, so re-read the headers.

Fill this table as you go (System of Record row count per property):

| Property | System of Record rows |
|---|---|
| ST | |
| HP | |
| BN | |
| RI | |

C1. Subject picker shows N; each new property appears once.
C2. **Verified is 0** for each new property. Record each property's System of Record count in the table above. (The ticket does not ask for auto-verify, so anything above 0 is a FAIL to report.)
C3. **Original Source contains "Product Catalog"**: ST, BN and RI each have rows. HP has none. Record the counts.
C4. System of Record rows say "Pyramid Global Hospitality Official Website" (or the exact wording shown) or the product catalog. **Unverified rows say "Curation Agent".** Report the exact source strings you see for each property, including HP.
C5. **Blank Official Response rows are Unverified only.** Filter Official Response to blanks for the 4 properties; every row must be Unverified. Record the row count (X of total rows).
C6. Topic Path contains **"["** returns 0 rows for the new properties. Also test **"{"** (the checklist text uses a curly bracket, while the screen in the previous review showed square-bracket room-type placeholders like "Rooms > [RoomType]"). Both should return 0 rows. Also: Prompt contains "(None)" or "{None}" or "[None]" returns 0; no blank Topic Paths. If any returns rows, report which ones and FAIL. (Room-level prompts exist only for the Marriott brand customer, so Pyramid should have none. If you see room-type rows for ST, BN or RI, report them for a human to judge rather than failing automatically.)

## SECTION 7: ORCHESTRATION

O1. In the FAQ Hosting Model panel: the Pyramid subdomain is **Active**; **Sitemap, Llms.txt, FAQ HTML, FAQ MD, Official Links** are ticked; **no validation message** is shown. Record the subdomain name shown.
O2. Try to verify the published files by opening them in the browser, using the subdomain from O1 (for example `/llms.txt`, `/faq-sitemap.xml`, and the FAQ pages). In the previous review the package contained: `llms.txt`, `faq-sitemap.xml`, `html/properties/<slug>.html` and `md/properties/<slug>.md`, one HTML and one MD file per property.
   - `llms.txt` must list the 4 new properties.
   - The sitemap must contain entries for the 4 new properties.
   - Each new property must have an HTML and an MD file.
   - If the files cannot be reached in the browser (you cannot read downloaded archives), mark O2-O5 **CANNOT VERIFY** and say "needs manual package download". Do not guess.
O3. **QA item 2:** each new property's FAQ question count is **close to its System of Record count from the Curation table** (not its total), and no Curation Agent (Unverified) answers appear. Record both numbers per property.
O4. No blank answers. Spot-check a few Q&As per new property for the right hotel and a "Sources" line (product catalog answers have none; that is normal).
O5. The brand data question (AC 5): note whether brand data appears in the orchestration output. Report only. A human decides.

## SECTION 8: SETTINGS

S1. **Peers tab:** the expected peers per new property (4, 5, 4, 5), no duplicates, and the property is **not** listed as its own peer.
S2. **Subject(s):** N rows; each new property's name, description and market are correct (use the table at the top).
S3. **Subject(s):** official page matches the table above; the **Ecommerce URL** opens a valid booking or overview page with **no fixed dates** in the URL. Record each Ecommerce URL.
S4. **Subject(s):** the peer column shows the list **once, not doubled**.
S5. **System(s) of Record** (`#/setting/sor-settings`): each new property has an entry with its official URL (the 4 URLs in the table above), and it is **enabled** (green dot).

## SECTION 9: EXTRA ACCEPTANCE CRITERION (new for this ticket)

K1. **Context site:** open http://context.bonafide.ai and check whether the 4 new properties are present. I do not know that site's layout. Describe what you did and saw. If you cannot tell, mark CANNOT VERIFY.

## WRAP-UP

W1. On every page you used: click **Clear All** and turn the **Peers toggle off**.
W2. Output the report in the format below. Do not post anything to Jira.

## REPORT FORMAT

Start with a one-paragraph summary: overall verdict suggestion (all PASS / has FAILs / has CANNOT VERIFY), count of PASS / FAIL / CANNOT VERIFY, N from B0-2.

Then a table with one row per check:

| ID | Check | Result (PASS/FAIL/CANNOT VERIFY) | Evidence (exact values, counts, names seen) |
|---|---|---|---|

Then:
1. **Numbered flags**: every FAIL and CANNOT VERIFY, with the page, what you saw, and what was expected.
2. **Draft Jira comment** (do not post): a short numbered list of issues for the developer in the same style as earlier comments, or "No issues found" if all clear.
3. **Items for a human to decide**: the open questions (test/control location, brand data in orchestration, HP provenance wording, context site, any room-level rows).
