---
name: final-review
description: Run the manual final review (QA) of a Bonafide hospitality onboarding ticket end to end. Reads the Jira ticket and onboarding sheet, checks every module in the QA control panel through Claude in Chrome, downloads and checks the FAQ package, applies the verdict rules, and after one approval posts the Jira comment and moves the ticket. Use for "/final-review ADHOC-123", "final review ADHOC-123", "review this onboarding ticket". Add "post-prod" after the developer has pushed to production.
---

# Final review

Argument: a Jira key (e.g. `ADHOC-372`), optionally followed by `post-prod`.

Before anything else, read `config.md` and `CLAUDE.md` in the workspace root (the `bonafide-onboarding` folder Claude was started in). Work in `runs/<KEY>/` (create it). Write each phase's output to a file there, so a run can be resumed and the user can see state.

Tell the user one line per phase as you go (e.g. "Phase 2/5: checking Accuracy"). Do not ask questions mid-run unless you are blocked. Collect everything for the single approval gate in Phase 5.

## Phase 0: preflight
1. Confirm Claude in Chrome is connected. Open the QA control panel in your own tab group. If it shows a login page, stop and ask the user to log in, then continue.
2. Confirm the Atlassian and Google Sheets connectors respond (read the ticket in Phase 1).
3. If the argument is `post-prod`, skip to the **Post-production** section.

## Phase 1: expected values → `runs/<KEY>/expected.md`
1. **Ticket** (Atlassian connector): summary, description, status, assignee, priority, due dates, and **all comments** with authors and dates. Use the changelog if available to see assignment history.
2. From the description, extract:
   - the customer (Background, and the References line "brand: …")
   - each new property, its official URL, and its hotel brand
   - system-of-record rules (product catalog for Marriott; the ADHOC-256 approach for Hilton or Hyatt)
   - any special acceptance criteria (auto-verify, test/control changes, context site, brand data, extra sources such as PDFs, CMS or vanity sites).
3. **Sheet** (Sheets connector, never the browser): read `hospitalityOnboarding` columns C:AO in one call. If the result is too large, save it and filter it with a script. Find rows where column C = the customer and column E matches each new property. If a property appears more than once, use the **last** row and record the duplicate as a note. For each property, record: brand (D), official page (O), market (W), description (J, first sentence), test/control (F), and **peers** = the compSet entries excluding the final self entry. Record the peer count per property; it varies by customer.
4. **Baseline:** count the customer's rows in the sheet (column C). This is the expected subject total N (existing + new). Confirm it in Phase 2 B0.
5. **Prior QA issues:** list every issue raised in earlier comments ("Seeing the following issues…") and whether the developer said it was fixed. Each one is re-checked in Phase 2.
6. **People to tag:** the **developer** (who picked it up, said "ready for your review in QA", or said "fixed") and the **QA reviewer** (who posted the issue list or "Assigning for final review"). Record their Jira account IDs from the comment mentions or assignee history. Show them at the gate so the user can confirm.
7. Give each new property a 2–3 letter short name for the report.

## Phase 2: control panel checks → `runs/<KEY>/evidence.md`
Follow `checklist.md` exactly, section by section, using the expected values from Phase 1. Record every check as `ID | PASS / FAIL / CANNOT VERIFY / INFO | evidence`. Re-check each prior QA issue from Phase 1 at the matching page.

## Phase 3: FAQ package → `runs/<KEY>/package.md`
1. On Orchestration, click the **Download: \*.tar.gz** link (in the Subdirectory (Manual) row). Click nothing else on that page.
2. Find the newest `faq*.tar.gz` in `~/Downloads` (check its modified time is from this run).
3. Run:
   `python3 scripts/check_faq_package.py <file> --new "<Property 1>" ... --sor "<Property 1>=<System of Record rows>" ...`
   using the exact app names and the System of Record counts from the Curation checks.
4. Spot-check 2–3 Q&As per new property in the MD file: right hotel, and a Sources line (product catalog answers have none; that is normal).

## Phase 4: verdict → `runs/<KEY>/report.md`
Apply `verdict-and-comment.md`. Produce:
- the summary table (all checks)
- **Failures** (checklist items only)
- **Notes for the onboarding owner** (real observations that are not checklist failures, if any)
- the draft Jira comment
- the proposed Jira actions.

## Phase 5: the approval gate (stop here)
Show the user, in one message:
1. PASS / FAIL / CANNOT VERIFY counts and the failures with evidence.
2. Any CANNOT VERIFY items, and what would resolve each.
3. The **exact** Jira comment text, with the people it tags.
4. The **exact** actions: the status transition (Needs Fixing, or Pending Push to Prod) and who the ticket is reassigned to.
5. Notes for the owner (not posted to Jira).

Ask: "Post this comment, move ADHOC-xxx to <status>, and reassign it to <developer>?" Wait for an explicit yes. If the user edits the text, use their version exactly.

**Command center (preferred when available):** instead of waiting in the terminal, write the gate as one queue item, as `dashboard/QUEUE.md` describes: kind `final-review`, the verdict in `summary`, the exact comment in `text` (HTML with mentions), and actions comment → transition → reassign. Tell the user it's waiting in the command center (link in `config.md`), then poll the item. Approval there is the only gate: never repeat the question in the terminal. On `done`, skip to Phase 6 step 4 (re-read and confirm). On `returned`, apply the note and queue a new item. On `failed`, re-read the ticket and report what took effect.

## Phase 6: act (only after yes)
1. Post the comment with the Atlassian connector. For @-mentions use HTML content format with `<span data-type="mention" data-user-id="ACCOUNT_ID">@Name</span>`.
2. Transition the status, using the transition the connector lists for the target status. Fill `final_review` with today in `runs/timeline.csv` for this ticket (add the row if missing).
3. Reassign to the developer.
4. Re-read the ticket and confirm all three took effect. Report the result. Close your browser tab group.

## Post-production (`/final-review <KEY> post-prod`)
1. Read the new comments. Confirm the developer says it is in production, and whether context sites were updated (if the ticket has a context-site AC and they didn't say so, draft a one-line reply asking).
2. If the last review had failures, re-check only those items in the QA control panel (and in production if `config.md` has its URL).
3. Draft the customer chat message for the `cs-<customer>` space, in the team's usual form: "<Property list> onboarding data is in production" tagging the account contact and the Omni engineer. Find who to tag from earlier "in production" messages in that space (read in Chrome; do not type there).
4. Approval gate (one queue item of kind `post-prod` when the command center is available: the chat message in `text`, the Jira reply and status change as actions, the chat send as `manual`): show the reply comment (if any), the chat message, and the proposed status (ask the user whether to close it as Closed: Done or leave it for the developer). After yes: post the Jira reply via the connector. For the chat message, open the space in Chrome, click into the message box, confirm focus, paste the approved text, and send. Then report what was done and remind the user to mark the customer success task done if you could not.
5. **Product turnover.** At the same gate, also show:
   - the turnover email filled in from `templates/turnover-email*.md (new / existing customer)` (subdomain from the Jira ticket; leave any `[ ]` still undecided visibly unfilled), and
   - the proposed HubSpot update: move each property's Customer Success ticket (find them by property name in the pipeline in `config.md`) to **Send Platform Access** (`2403540694`). In the queue, that's one `manage_crm_objects` action with `updateRequest.objects` = each ticket `{objectType: "tickets", objectId, properties: {hs_pipeline_stage: "2403540694"}}` and `confirmationStatus: "CONFIRMED"`. Once a HubSpot workflow sends the turnover email on that stage, approving this sends it; until then, send the approved email by hand.
   After yes, move the tickets and fill `prod` and `turnover` in `runs/timeline.csv` for this ticket. Report the close-to-turnover days if the close date is known.
