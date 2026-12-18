# Onboarding flow: current vs goal

Sources: the Dec 11 and Dec 14/15 calls (`context/`), the Dec 16 engineering walkthrough, ROADMAP.md. Times marked ~ are estimates from those calls, not measurements.

## Current flow (close → platform access: ~4 to 5 weeks)

```
CLOSE (HubSpot deal, closed-won)
  │  manual: someone notices the ticket / Chat task
  ▼
CS fills the customer-facing onboarding sheet + asks the customer for property data   ← customer waits, chases
  │  manual: onboarding owner copies rows to the engineering sheet
  │  manual: crawl check in the Mongo UI
  ▼
Jira ADHOC ticket written by hand → Scoping                                              (~days after close)
  │  ad hoc standup assigns a developer (Tue/Thu/Fri)
  ▼
ENGINEERING BUILD (every stage triggered by hand from a terminal)
  config record → trigger master DAG → ingestion → brand DB → crawl → RAG
  → interrogate 5 models (24h provider SLA + retries) → extract → grade → metrics
  → post-process → validate → push                                                       (~72h target, longer in practice)
  │  manual scripts outside the DAGs are sometimes forgotten
  ▼
FINAL REVIEW (manual QA in the control panel) → Jira comment → fix loop
  ▼
"In production" announced in Google Chat
  ▼
Turnover email written by hand; login created by hand; subdomain set up AFTER turnover (DNS wait)
  ▼
Baseline review call (customer schedules)
```

Pain points: customer-facing data collection, copy/paste between three places, no trigger, manual terminal runs, Chat as the signal, subdomain wait at the end.

## Goal flow (close → platform access: ~5 to 7 business days)

```
CLOSE (HubSpot deal, closed-won; contract already captured sites, systems of record,
       parent + role, subdomain choice, strategic flag)
  │  automatic: HubSpot workflow
  ├──► Welcome email (CS owner's inbox, CC the account team) + "Getting started" page
  ▼
HANDOFF AGENT = /onboarding-ticket                                          target: ≤ 24h, aim "30 seconds"
  reads the HubSpot deal / company / property records (never asks the customer)
  → crawl check → fills engineering sheet rows → drafts the ADHOC ticket
  → writes ONE item to the command-center queue
  ▼
YOU: review + Approve (one click)                                           ← the only human gate here
  → sheet rows appended, Jira ticket created in Scoping, HubSpot ticket → "JIRA Ticket Created"
  ▼
ENGINEERING BUILD
  one-button trigger (UI in progress, 1 to 2 weeks) runs config → … → push
  ticket already states: properties to load, stages to skip, measure date, subdomain plan
  engineering creates the subdomain(s) during the build
  later: build skill in shadow mode, then one gate
  ▼
FINAL REVIEW  /final-review KEY → verdict → queue → Approve → Jira comment + status
  (+ post-build checks: latest time-series point, curation answers Unverified, verified records unchanged)
  ▼
PRODUCTION  Jira status change (not Chat) → /final-review KEY post-prod
  ▼
TURNOVER  Approve in queue → HubSpot ticket → "Send Platform Access" → workflow sends the turnover email
  (login in a separate email, no password in this one, score shown as the "before")
  ▼
30-day check-in = first real value call (baseline review call is optional)
```

## What changes, step by step

| Step | Current | Goal | Who owns the gap |
|---|---|---|---|
| Customer data | Customer fills a sheet/form | Captured at contracting, read from HubSpot | Deal owner + HubSpot admin |
| Handoff | Hand-built ticket, 3 copy/pastes | Agent drafts, you approve once | `/onboarding-ticket` (built; needs a dress rehearsal) |
| Trigger | A person notices | Scheduled run on NEW CLOSED WON | Next build step |
| Peers / description | CS supplies, or you wait | Generated + flagged at the gate | Needs the team's peer prompt |
| Build | Terminal, stage by stage | One button | Engineering lead (1 to 2 weeks, verbal) |
| Subdomain | After turnover, DNS wait | Created in the build, DNS codes with a fail-safe | Engineering lead |
| Final review | Manual | `/final-review` + queue | Built |
| Prod signal | Chat message | Jira status | Engineering lead |
| Turnover | Hand-written email | Workflow on a HubSpot stage | HubSpot admin |
| First value call | At turnover | 30 days | Decided |

## Open items that block the goal
1. One-button trigger ETA and what it reads (open question logged Dec 16).
2. Curation-before-crawling: does it change the handoff fields?
3. Two hotels in one building: how to represent it (pending three-property customer).
4. The 7-business-day promise, auto-accept for unreviewed curation answers, login sender (see `templates/OPEN-QUESTIONS.md`).
5. HubSpot admin work in `HUBSPOT-SETUP.md`.
