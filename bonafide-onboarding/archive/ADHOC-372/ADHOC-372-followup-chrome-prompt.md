# ADHOC-372 final review: follow-up prompt for Claude in Chrome

Paste everything below the line into the same Chrome session (still logged in to bcp-qa.bonafide.ai, org = Pyramid Global Hospitality).

---

This is a follow-up to your ADHOC-372 review. Same hard rules as before: **read-only**. Do not edit, save, verify, or click status pills, Truth/Edit/Save or the chat icon. Do not touch Jira. Do **not** open Settings > Auth Key or User Management. Reset filters (Clear All) and toggles when you leave a page. Every result needs the exact values you saw.

Properties: ST = The StateView Hotel, Autograph Collection; HP = Hilton Philadelphia at Penn's Landing; BN = Boston Marriott Newton; RI = Residence Inn by Marriott Boston Harbor on Tudor Wharf.
Expected peers: ST 4, HP 5, BN 4, RI 5 (same names as in your first report).

## F1. Bias compset tables (redo B2)

The reference review **did** click a subject in the Bias chart to see the rankings. Clicking a subject's **point** in the "Comparison of Generative AI vs. Organic Search Rankings" chart is allowed. Then use the **"Clear Peers"** link under the chart title.

For each of ST, HP, BN, RI: filter Subject to the 4 new properties, click that property's point, and read the **ORGANIC RANKING** and **GEN AI RANKING** tables on the right. Each table must list the property plus exactly its expected peers, once each (ST 5 rows, HP 6, BN 5, RI 6), with the property highlighted. Record the ranked names. Click **Clear Peers** before the next property.

## F2. Accuracy Count (redo A5b)

Switch Measurement to **Accuracy Count** (Accuracy > Detail). For each of ST, HP, BN, RI, open one topic that has **no official answer**. It must show Status **Missing**, no score, no source image, Derived from **"--"**. It must not be counted as an accuracy result. This is the exact area where the previous onboarding (ADHOC-367) had a bug, so be precise. Record the topic name per property.

## F3. Curation: the 4 rows with a blank or unlisted Topic Path (follow up C6d)

On Curation > Detail, filter Subject to the 4 new properties. Find the rows whose Topic Path is blank or not in the filter's value list. Try sorting the Topic Path column ascending and descending, and look at the top and bottom rows. For each such row, record: Subject, Topic Collection, Topic Path (as shown), Topic Name, Prompt, Official Response (blank or not), and Status. If you cannot find them, say exactly what you tried.

Also record exact counts (do not derive from percentages):
- Total rows per property (ST, HP, BN, RI).
- Rows with status System of Record per property, especially **BN and RI**.

## F4. Test/control: remaining places (finish X)

Check these places you did not check before, and report any mention of Test, Control, Test_A, Test/Control or a test group:
- The **Overview** page.
- Settings > **Customer Segments** and Settings > **Seasonality**.
- The last Curation column names you did not read (show all column names you see).

## F5. Settings > System(s) of Records (re-confirm S5)

List **all** URLs shown (there were 32). Then search the list for these fragments: `rduas`, `phlpnhh`, `bosnt`, `bostw`, and `hilton.com/en/hotels/phl`. Confirm whether any entry exists for ST, HP, BN or RI, including under a different URL form. Do not add or edit anything.

## F6. Orchestration: describe the page exactly (re-check O1)

Do not save or change anything. Record:
- What the Subdomain (Recommended) row shows (configured subdomains, status).
- Which radio button, if any, is selected.
- The Subdirectory (Manual) path and which asset boxes are ticked.
- Whether the "Download: *.tar.gz | *.zip" links are present.

Do not download the package. A human will download it.

## Output

A table: ID | Result (PASS / FAIL / CANNOT VERIFY) | Evidence. Then a short list of anything new you found.
