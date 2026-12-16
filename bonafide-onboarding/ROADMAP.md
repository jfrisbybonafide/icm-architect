# Onboarding automation roadmap

Source: the Dec 15 call with your manager (`context/2026-12-15-onboarding-automation-call.md`).
**Target:** deal close → product turned over in **1–2 weeks by mid-January** (baseline about 4–5 weeks).

## The flow we're building

| # | Step | Trigger | Who/what does it | Status |
|---|---|---|---|---|
| 1 | Welcome email | HubSpot onboarding ticket created on closed-won deal | HubSpot workflow | **Draft emails:** `templates/welcome-email-*.md` |
| 2 | Turnover to development (≤ 24h after close) | Same ticket | `/onboarding-ticket` (you review, one approval) | Built; needs dress rehearsal |
| 3 | Engineering builds + creates subdomain(s) | Jira ticket in Scoping | Engineering | Needs engineering lead to agree subdomain is part of the build |
| 4 | Final review | Jira → Final Review | `/final-review KEY` | Built; needs dress rehearsal |
| 5 | Production push confirmed | Jira status (today: Chat message) | `/final-review KEY post-prod` | Built |
| 6 | Product turnover email | "Product turnover date" set in HubSpot | HubSpot workflow; skill sets the date after your yes | **Draft:** `templates/turnover-email*.md (new / existing customer)` |
| 7 | Baseline review call + subdomain check | Customer books from email; you chase strategic accounts | You | Manual |

**Where you see it:** the command center (https://claude.ai/artifact/L4YF8pTV4gqBqfi7TCe12k) is your personal view and approval queue; HubSpot is the record and the leadership reports (`HUBSPOT-SETUP.md`).

Every step logs its date to `runs/timeline.csv` (close, handoff to dev, final review, prod, turnover), so the before/after story for leadership is measured, not estimated.

## Phase 1: this week
1. **Welcome email drafts** (two versions: new vs existing customer). Review with your manager, then build them in HubSpot.
2. **HubSpot workflow:** trigger = onboarding ticket created in the customer success pipeline → send the right version based on a "new vs existing customer" property. Needs: the property (or derive from whether the company has earlier closed-won deals), the video links, and the meeting scheduler link.
3. **Start running `/onboarding-ticket` yourself** within 24h of every close. Dress-rehearse it on the Host Hotels request first.
4. Ask the onboarding owner: is the engineering onboarding sheet being retired, and when? (The skill keeps the sheet step separate, so it can be swapped for whatever replaces it.)

## Phase 2: next 1–2 weeks
1. **`/onboarding-ticket` reads the HubSpot ticket directly** (deal, company, contacts, properties, competitors) instead of a Chat task. The skill already tries this first; it needs the HubSpot connector to point at the company portal (today it's attached to an empty portal: see "Blockers").
2. **Subdomain plan in every dev ticket:** existing customer → add to their existing subdomain; new customer → property site first (if they control the domain), then ownership, then management. Engineering creates them during the build, so they're ready for the turnover email.
3. **Turnover email:** finalize `templates/turnover-email*.md (new / existing customer)`. Decide the standard first password policy, the login link and the alignment-score overview (document first, video later).
4. **Trigger from Jira instead of Chat:** `/final-review KEY post-prod` sets the HubSpot "product turnover date" after your approval, and the HubSpot workflow sends the email. Later, a scheduled run (morning and mid-afternoon) can find tickets that reached production and start post-prod on its own.

## The "handoff agent" (Dec 14 call), and how it maps
Leadership asked for an agent that, the moment a deal closes, pulls property name, address, parent, brand, subdomain and peers from the HubSpot record, writes the engineering sheet and kicks off engineering: target "within 30 seconds". That is `/onboarding-ticket`, not a separate tool. What it still lacks:
1. **The trigger.** Today you start it. Next: a scheduled run (e.g. hourly) that looks for new tickets in NEW CLOSED WON and prepares everything up to the approval gate, so you only click Approve in the command center. Fully hands-off (no gate) only after a few clean runs and the manager's OK.
2. **Contract fields.** Systems of record, parent and its role (owner / manager / brand), subdomain choice and strategic flag should be captured at contracting (HubSpot properties, see HUBSPOT-SETUP.md) so nothing has to be looked up afterwards.
3. **The peer prompt** the team uses today, saved in `config.md`.
4. **Who checks the bot's data before engineering** (proposed: the deal owner; missing fields go to the deal owner, never the customer).

The engineering sheet (`hospitalityOnboarding`) is still how engineering receives the build, so the skill keeps writing it. What's retired is the *customer-facing* onboarding sheet or form.

## Engineering build (next to automate)
Same method as the final review: record an engineer onboarding one client end to end (screen + narration), turn it into a skill, run it in **shadow mode** next to the engineer on 2–3 real tickets, then let it run with one approval gate. Needs: engineering lead to own it, which tools/APIs the build touches (prefer APIs over clicking), a non-prod place to test, and its own credentials (Keychain, never in files). Then the whole chain is: close → `/onboarding-ticket` → build skill → `/final-review` → turnover email, with you approving at each gate until the runs are clean.

**Update (Dec 16 walkthrough, `context/2026-12-16-engineering-onboarding-walkthrough.md`):** every pipeline step is triggered by hand from a terminal today, and a one-button UI is being built (target one to two weeks). So the build skill waits on that trigger. Until then, the useful work is (1) making the ticket say exactly what engineering needs to set (properties to load, stages to skip, measure date), (2) shadowing the next real onboarding (the engineering lead offered), and (3) adding the post-build checks to the final review (latest-month time series, curation answers Unverified, verified records unchanged).

## Phase 3: later, in parallel
- Reduce the dev handoff to "review and submit" (already the shape of `/onboarding-ticket`'s single approval gate).
- Customer-facing agent pointed at the help site and the Omni alignment dashboard. **Before building:** find out who (if anyone) is already working on it and when clients get the Omni dashboard in their own control panel.
- Customized alignment-score overview per customer at turnover.

## Blockers and open questions
| Item | Owner | Why it matters |
|---|---|---|
| HubSpot connector is attached to an empty, not-yet-set-up portal (0 tickets) | You: reconnect the HubSpot connector in claude.ai settings with your Bonafide company HubSpot login | The skills can't read the onboarding ticket or set the turnover date until then |
| HubSpot properties: "new vs existing customer", "strategic/pilot", "product turnover date" | Manager / HubSpot admin | The workflows branch and trigger on them |
| Engineering creates subdomain(s) as part of the build | Engineering lead | Removes the multi-week wait for subdomains |
| Engineering signals "in production" by Jira status, not just Chat | Engineering lead | Lets the turnover be triggered automatically |
| Standard first password for new users | Manager / engineering | Turnover email can be one template |
| Engineering onboarding sheet retired? | Onboarding owner | Changes Phase 3 of `/onboarding-ticket` |
| Onboarding owner's own skill (end of week) | Onboarding owner | Compare with ours; keep the better parts |
| Production control panel URL | Onboarding owner | Post-prod checks in production |
