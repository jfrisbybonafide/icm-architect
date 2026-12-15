---
name: onboarding-ticket
description: Turn a customer success onboarding request into a ready Jira ticket end to end. Reads the Google Chat task, checks the properties' sites can be crawled, validates the customer's sheet rows, prepares the engineering-sheet rows, drafts the ADHOC ticket from the team template, and after one approval writes the rows and creates the ticket in Scoping. Use for "/onboarding-ticket", "create the onboarding ticket for <customer>", "new onboarding request".
---

# Onboarding ticket

Input (any of): a Google Chat task link or the pasted task text; or a customer name plus property names. If nothing is given, ask once for the task link or text.

Read `config.md` and `CLAUDE.md` in the workspace root first. Work in `runs/onboard-<customer>-<date>/`. One line of progress per phase. One approval gate at the end.

## Phase 1: the request → `request.md`
1. If given a Chat link, open it in Chrome (your own tab group, read-only: don't reply, react or type). Read the full task message; open the message or task details if the title is truncated. Record: the customer, every property named, the customer-facing sheet link, which rows are highlighted, any special asks (peers, extra sources such as PDFs, CMS, vanity sites, auto-verify, deadlines like "not needed until January").
2. Decide **new customer vs additional properties**: does the customer already have rows in `hospitalityOnboarding` (column C)? A new customer also needs brand data (step 3.5).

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
1. Read the customer-facing sheet with the Sheets connector (not the browser). Find the requested properties' rows.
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
5. The actions: append N rows to `hospitalityOnboarding`; create the ADHOC Task; move it to **Scoping**.

Ask: "Append these rows and create the ticket in Scoping?" Wait for an explicit yes. Apply any edits the user makes exactly.

## Phase 6: act (only after yes)
1. Append the rows with the Sheets connector (append after the last row; do not overwrite). Re-read the rows and confirm.
2. Create the Jira issue in project ADHOC, type Task, with the summary, description and priority. Then transition it to **Scoping**. Re-read and confirm the key, status and priority.
3. Report the ticket key and link, and remind the user that due date and assignee are set at the ad hoc standup (Tue/Thu/Fri). If they want to be a watcher, the creator is added automatically.
