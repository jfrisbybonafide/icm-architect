---
name: onboarding-ticket
description: Turn a closed deal or customer success onboarding request into a ready Jira ticket end to end, within 24 hours of close. Reads the HubSpot onboarding ticket (or the Google Chat task), checks the properties' sites can be crawled, validates the customer's sheet rows, prepares the engineering-sheet rows, drafts the ADHOC ticket from the team template, and after one approval writes the rows and creates the ticket in Scoping. Use for "/onboarding-ticket", "create the onboarding ticket for <customer>", "new onboarding request".
---

# Onboarding ticket

Input (any of): a HubSpot onboarding ticket (link, ID or company name); a Google Chat task link or the pasted task text; or a customer name plus property names. If nothing is given, ask once.

Read `config.md` and `CLAUDE.md` in the workspace root first. Work in `runs/onboard-<customer>-<date>/`. One line of progress per phase. One approval gate at the end.

## Phase 1: the request → `request.md`
0. **HubSpot first.** Search the Customer Success pipeline (`config.md`) for the customer's tickets in **NEW CLOSED WON** or **Pre Initialization Tasks**: there is one ticket per property, subject `<Property> - <Customer>– Customer Success Onboarding`. Read each ticket and its associated deal and company with the HubSpot connector. Record the ticket IDs, the property names and addresses, the deal close date (for `runs/timeline.csv`), competitors or peers if listed, systems of record agreed at contracting, and Tier. Also record, per property, the **parent** (the company that signed), whether the parent is the **owner, manager or brand**, and the other two where known (e.g. parent = management group; brand = the chain; owner = an investment fund). Brand decides the instance and the system-of-record rule; the three together decide the subdomain options. A web search answers owner/manager/brand better than memory: note the source. If none are found, fall back to the Chat task.
   - This step *is* the "contract → engineering" handoff agent leadership asked for (Dec 14): the data comes from the HubSpot company/deal record, not from the customer. Never send the customer a sheet or form to confirm property data.
1. If given a Chat link, open it in Chrome (your own tab group, read-only: don't reply, react or type). Read the full task message; open the message or task details if the title is truncated. Record: the customer, every property named, the customer-facing sheet link, which rows are highlighted, any special asks (peers, extra sources such as PDFs, CMS, vanity sites, auto-verify, deadlines like "not needed until January").
2. Decide **new customer vs additional properties**: does the customer already have rows in `hospitalityOnboarding` (column C)? A new customer also needs brand data (step 3.5).
3. **Subdomain plan.** Existing customer: the new properties go on their existing subdomain (no permission needed). New customer: list the candidate sites in priority order (property website if they control its domain, then ownership, then management), and which one the customer has confirmed, if any. This goes into the ticket (see `ticket-template.md`).
4. **Strategic or pilot account?** If HubSpot or the request says so, flag it at the gate: you'll chase a kickoff call rather than wait for them to book.

## Phase 2: crawl check → `crawl.md`
The API key is in the macOS Keychain (see `config.md`). Never print it, echo it, put it in a file, or show it in chat or screenshots.

**Preferred: call the API directly from the shell.** Run it in one command so the key is never shown:

```bash
curl -sS -X POST "https://d1062zunpp347h.cloudfront.net/v1/instances/bonafidebot-1/validate-urls" \
  -H "accept: application/json" -H "content-type: application/json" \
  -H "x-api-key: $(security find-generic-password -s bonafide-crawl-api-key -w)" \
  -d '{"urls": ["<url 1>", "<url 2>"], "threads": 8, "timeout": 5, "user_agent": "", "undetected": false}'
```

- If `security` says the item isn't found, stop and tell the user to run the one-time Keychain setup in `CLAUDE.md`.
- If the call returns 403 or 404, the base path may differ: open the Scalar page in Chrome, read the server URL it shows, update `config.md`, and retry once.

**Fallback: the Scalar page in Chrome.** Open the crawl-check page. Set `instance_name` = `bonafidebot-1`. Click into the `x-api-key` value field, confirm it has focus, and enter the key using the form-input tool (read it with the `security` command; don't paste it into chat or notes). Set the request body `urls`, then click **Send**. Don't take screenshots while the key is visible.

Record each URL's status (OK, Redirect, Error, Timeout, Invalid) and the success rate from the response's "Validation Results" and "Summary".

Expected exceptions: hilton.com and hyatt.com pages block the crawler. Mark those as "blocked by brand, use ADHOC-256 approach", not as errors to fix.

## Phase 3: sheet rows → `rows.md`
1. Build the rows from `request.md` (HubSpot data). **A missing customer-sheet row or Chat task is not a blocker**: follow `sheet-rules.md` rule 10 and put what you generated at the gate. If peers are missing, generate them with the team's peer prompt (ask the onboarding owner for it once and save it in `config.md`) and list them at the gate. Only for legacy requests that still link a customer-facing sheet: read it with the Sheets connector (not the browser) and find the requested properties' rows.
2. Validate them with `sheet-rules.md`. Fix what the rules say to fix (customer column, compSet self entry, columns that don't apply), and list anything you can't fix as a question for the user.
3. Read `hospitalityOnboarding` (Sheets connector) and check the properties aren't already there. An existing row for the same customer and property is a **duplicate**: list it at the gate. Do not add a second row.
4. Build the rows in `hospitalityOnboarding` column order (A–AO).
5. New customer only: prepare the `brandData` row from what customer success provided. If they provided none, note it at the gate (some customers intentionally have none).

## Phase 4: ticket draft → `ticket.md`
Use `ticket-template.md`. Fill in from the request, the crawl results and the rows:
- summary in the standard form
- a system-of-record line per brand rule (official site always; Marriott product catalog; ADHOC-256 approach for blocked brands; any extra sources)
- special acceptance criteria from the request
- priority per `config.md` rules
- the sheet row numbers the rows will occupy (current last row + 1 …).

Do not carry over lines from older tickets that no longer apply (for example, never mention "accuracy v1").

## Phase 5: the approval gate (stop here)
Show in one message:
1. The crawl results.
2. The sheet rows to append (as a compact table: property, brand, market, peers count, official page), plus any fixes you made and any questions.
3. Duplicates or conflicts found.
4. The exact ticket: summary, priority, description.
5. The actions: append N rows to `hospitalityOnboarding`; create the ADHOC Task; move it to **Scoping**; move the N HubSpot tickets to **JIRA Ticket Created for Initialization**.

Ask: "Append these rows and create the ticket in Scoping?" Wait for an explicit yes. Apply any edits the user makes exactly.

**Command center (preferred when available):** write the gate as one queue item (`dashboard/QUEUE.md`): kind `onboarding-ticket`, the crawl results, rows table, duplicates and the exact ticket in `text` (`editable: true` so the description can be adjusted), no `actions`, and `manual`: "append the rows to hospitalityOnboarding, create the ADHOC Task, move it to Scoping". The page then marks it `approved`. **That click is the approval: do not ask again in the terminal.** Run Phase 6 straight away with the (possibly edited) text, then merge `status: done`. Tell the user once, right after writing the item, "waiting in the command center", and poll `db_get` every ~30 s; do not also print the "Append these rows...?" question.

## Phase 6: act (only after yes)
1. Append the rows with the Sheets connector (append after the last row; do not overwrite). Re-read the rows and confirm.
2. Create the Jira issue in project ADHOC, type Task, with the summary, description and priority. Then transition it to **Scoping**. Re-read and confirm the key, status and priority.
3. Move each property's HubSpot ticket to **JIRA Ticket Created for Initialization** (`hs_pipeline_stage` = `2399316720`) with `manage_crm_objects` (`confirmationStatus: CONFIRMED`; this is part of what the user approved at the gate, so list it there). Remind the user to attach the ADHOC issue on each ticket's Jira card so the integration syncs its status.
4. Append a line to `runs/timeline.csv` (create it with header `customer,ticket,close_date,dev_handoff,final_review,prod,turnover` if missing): customer, ticket key, close date (from HubSpot, or blank), and today as `dev_handoff`.
5. Report the ticket key and link, and remind the user that due date and assignee are set at the ad hoc standup (Tue/Thu/Fri). If they want to be a watcher, the creator is added automatically.
