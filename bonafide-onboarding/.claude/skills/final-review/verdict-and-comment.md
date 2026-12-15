# Verdict rules and comment style

## What can fail
A ticket fails final review **only** on:
1. an item in `checklist.md`, or
2. an acceptance criterion written in the ticket that can be checked before production, or
3. a prior QA issue that is not actually fixed.

Everything else (writing style of answers, things that look odd but aren't on the checklist, model version labels, older model columns) is a **note for the onboarding owner**. Notes are shown to the user at the gate and never put in the Jira comment.

## Not failures (learned from past tickets)
- **No subdomain configured**, when the Subdirectory (Manual) path is the customer's own domain + `/context`.
- **Context site not yet updated**: the developer updates it at the production push (ADHOC-367). Check it in post-prod.
- **Brand data in llms.txt**: present for customers that have brand data. Not something reviews raise.
- **Neither hosting radio button selected**: normal.
- **N differs from the sheet** while every new property appears exactly once: note it.
- **CANNOT VERIFY** is never a failure. If a CANNOT VERIFY item matters, say what would resolve it at the gate.

## Verdict
- Any failure → **Needs Fixing**, reassign to the developer.
- No failures → **Pending Push to Prod**, reassign to the developer.

## Comment style (match the team; don't sound generated)
The onboarding owner's final review comments are short. They tag the developer and the QA reviewer, then give a numbered list in the form "Area → or: what's wrong", using the names of pages and properties as they appear in the app. No greeting, no heading, no list of what passed, no bold, no sign-off beyond one closing line.

Real examples from ADHOC tickets (names removed):

> @[developer] 1. Orchestration: the subdirectory path is set to the Atlanta Marriott Marquis marriott.com page + /context. It should be the customer domain, https://www.newbond.com/ . 2. Visibility (Citations): Meta Muse Spark-1.3 shows 100.0% in the platform header and graph, but every Meta value is "--".

> @[developer] 1. Room-type prompts should be removed since it's showing the blank variable. 2. Topic path is missing for all records in curation

> @[QA] @[developer] Everything looks good except for the issue [QA] mentioned. Once that's resolved then we can push to prod

> 1. The Viceroy Santa Monica FAQ is empty (0 Q&As) despite 876 Verified Curation rows 2. Not seeing product catalog for marriott properties

Template for a failure:

> @[developer] @[QA reviewer] 1. <Page> → <section>: <what's wrong, with the property names and the number seen>. 2. ...
>
> Everything else looks good. Once that's fixed we can push to prod.

Template for a pass:

> @[developer] @[QA reviewer] Final review looks good, ready to push to prod.

Keep it to what the developer needs to act on. If an item needs evidence (a count, a property, a URL fragment), include it in the sentence, not as a separate block.
