# Command center approval queue

The page: https://claude.ai/artifact/L4YF8pTV4gqBqfi7TCe12k (slug `9a5c1ed6-de75-4e47-a4db-c539db0d3c1d`). Its source is `dashboard/index.html`; republish with `publish_files` after edits.

Skills put their single approval gate here instead of (or as well as) asking in the terminal. The page reads the `queue` collection live and shows Approve / Send back.

## Writing an item (from a skill)
Use the claude-artifacts tool `db_write` with the slug above, one `set` op on `queue/<id>`, no `ifVersion` (new doc). `<id>`: `<ticket-or-customer>-<kind>-<yyyymmddhhmm>`, letters, digits and dashes only.

```json
{
  "kind": "final-review | post-prod | onboarding-ticket | turnover-email",
  "title": "ADHOC-380: final review FAIL (1 issue)",
  "customer": "Pyramid Global Hospitality",
  "ticket": "ADHOC-380",
  "summary": "One or two lines: the verdict or what will happen.",
  "text": "The exact text to approve (comment, email, ticket description).",
  "editable": true,
  "actions": [
    {"server": "Atlassian MCP", "tool": "addOrEditJiraIssueComment", "textField": "commentBody",
     "input": {"cloudId": "skyeglobal.atlassian.net", "issueIdOrKey": "ADHOC-380", "contentFormat": "html", "commentBody": ""}},
    {"server": "Atlassian MCP", "tool": "transitionJiraIssue",
     "input": {"cloudId": "skyeglobal.atlassian.net", "issueIdOrKey": "ADHOC-380", "targetStatus": {"name": "Needs Fixing"}}},
    {"server": "Atlassian MCP", "tool": "editJiraIssue",
     "input": {"cloudId": "skyeglobal.atlassian.net", "issueIdOrKey": "ADHOC-380", "assignee": {"id": "<developer accountId>"}}}
  ],
  "manual": "Optional: what Claude does after approval that the page can't (e.g. send the cs- chat message in Chrome, append sheet rows).",
  "status": "pending",
  "created": "2026-12-16T09:30:00-08:00"
}
```

- `actions` run in order when the user clicks Approve, with the user's own connectors. `textField` names the input field that receives the (possibly edited) `text`.
- Only use actions whose input you know exactly (the three above, and HubSpot `manage_crm_objects` with `confirmationStatus: "CONFIRMED"`). Anything else goes in `manual`.
- If `text` is HTML (mentions), say so in `summary`; editing it in the page edits the raw HTML.

## Statuses the page writes
| status | meaning | what the skill does |
|---|---|---|
| `pending` | waiting | poll with `db_get queue/<id>` (every ~30 s while the session is open, or when the user says "approved") |
| `done` | approved, all actions ran | re-read Jira/HubSpot to confirm, log `runs/timeline.csv`, report |
| `approved` | approved, item has `manual` steps | do the manual steps now, then `db_write` merge `{status:"done"}` (needs `ifVersion` from `db_get`) |
| `returned` | sent back with `note` (and maybe edited `text`) | revise per the note, write a new item |
| `failed` | an action errored (`error`, `results` show which ran) | re-read the ticket to see what took effect; tell the user; never blindly retry |

The `turnover` collection holds `turnover/<KEY> {key, date}` written by "Mark turned over"; post-prod reads it to fill `turnover` in `runs/timeline.csv`.

## If the claude-artifacts tools aren't available in the local session
Fall back to the terminal gate exactly as before. Check once with `db_query` on `queue`; if the tool doesn't exist, say so in the first progress line.

## One approval, not two
The Approve click is the only approval. Two things make it feel like two:
1. A skill asking "yes?" in the terminal after the click. Skills must not (see their Phase 5).
2. Claude Code's own tool-permission prompt when the skill then calls a write tool (sheet append, Jira create, HubSpot update), because the page can't run those chained steps. Fix on your machine: accept "always allow" once for each of those tools, or run `/fewer-permission-prompts`, or add them to your own `.claude/settings.local.json` allow list.

When an item's steps are all `actions` (final-review, post-prod comment/transition/reassign), the page runs them itself and the terminal is not involved. Only `manual` steps (sheet append, Jira create + transition, chat send) run from the terminal.
