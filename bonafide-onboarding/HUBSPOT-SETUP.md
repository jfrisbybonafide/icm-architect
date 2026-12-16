# HubSpot setup for onboarding automation

Account **243812876**. Most of what we need already exists: a **Customer Success** ticket pipeline (one ticket per property, created on closed-won) and a **Jira integration** on tickets. This doc is the short list of changes to make it the tracker and the email trigger.

## What's there today (Dec 16)
- 161 tickets in the Customer Success pipeline. Active onboarding: NEW CLOSED WON 2, Pre Initialization Tasks 4, Followup Email 21, Receive Confirmation of Completed Instance and Baseline Setup 10, Send Platform Access 5, UI Release/Training 2, Begin Subdomain 4.
- **JIRA Ticket Created for Initialization has 0 tickets**, and no ticket has a Jira issue attached, so the stage most tickets should be in is skipped and the Jira status sync isn't used.
- No ticket property for customer type (new vs existing), tier, or subdomain.
- "Pre Initialization Tasks" is marked as a *closed* stage, so tickets there count as closed in reports. It should probably be open.
- Subdomain comes after platform access and training. The plan from the Dec 15 call moves subdomain creation into the engineering build, so it's ready at turnover.

## Changes
### 1. Use the stages we have
| When | Stage | Who moves it |
|---|---|---|
| Deal closes | NEW CLOSED WON | Already automatic |
| ADHOC ticket created | JIRA Ticket Created for Initialization | `/onboarding-ticket` (after approval) |
| Engineering building | Receive Confirmation of Completed Instance and Baseline Setup | Workflow on Jira status (below) or manual |
| In production, turnover email | Send Platform Access | `/final-review KEY post-prod` (after approval) |
| Baseline call | UI Release, Show Baseline, and Training | You |

### 2. Attach the ADHOC issue to each ticket
Use the Jira card on the ticket (the installed integration). That fills `si_jira_issue_key` / `si_jira_issue_status`, so HubSpot always shows the engineering status. Then a workflow can react to it:
- Jira issue status is any of In Development, In QA, Final Review, Needs Fixing, Pending Push to Prod → stage *Receive Confirmation…*
- Jira issue status = Closed: Done → create task "Run post-prod / send platform access" for the ticket owner.

### 3. New ticket properties
| Label | Type | Why |
|---|---|---|
| Customer type (New / Existing) | Dropdown | Picks the welcome email version |
| Tier (1 / 2 / 3) | Dropdown | Kickoff call and monthly calls (stages already reference tiers); copy from the deal or company if it lives there |
| Planned subdomain | Text | Goes in the turnover email |
| Strategic / pilot | Checkbox | Chase a kickoff call proactively |

### 4. Workflows
- **A. Welcome email:** ticket enters NEW CLOSED WON → branch on Customer type → send the matching welcome email (`templates/welcome-email-*.md`) to the deal's primary contact. Because there's one ticket per property, **send once per deal**: enroll on the deal (closed won) instead, or only the first ticket per company that day.
- **B. Platform access email:** ticket enters Send Platform Access → send `templates/turnover-email*.md (new / existing customer)` once per deal (same de-duplication).
- **C. Overdue alerts** to the ticket owner: NEW CLOSED WON or Pre Initialization > 1 business day; Receive Confirmation… > 7 days; Send Platform Access > 1 day.
- Check the account's Service Hub tier supports ticket-based workflows.

### 5. Leadership dashboard
- Median days: ticket created (deal close) → entered Send Platform Access, by month (baseline 4–5 weeks).
- Time in each stage (HubSpot stage-calculated properties are already on for these stages).
- Tickets reaching Send Platform Access this month.
