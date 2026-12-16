# HubSpot setup for onboarding automation

For whoever administers HubSpot. This turns the onboarding ticket that's already created on every closed-won deal into the tracker, the email trigger and the report source.

## 1. Ticket pipeline: "Customer onboarding"
Use the existing customer success pipeline if it's only used for onboarding; otherwise add these stages to a new one.

| # | Stage | Entered when | Set by |
|---|---|---|---|
| 1 | Closed: welcome sent | Ticket created from closed-won deal | Workflow A |
| 2 | Handed to dev | Jira ADHOC ticket created | Skill (`/onboarding-ticket`) |
| 3 | In development | Jira: In Development / In QA | Jira sync |
| 4 | Final review | Jira: Final Review / Needs Fixing | Jira sync |
| 5 | In production | Jira: Pending Push to Prod → Closed: Done | Jira sync |
| 6 | Product turned over | Turnover date set | Skill (post-prod), after approval |
| 7 | Subdomain live | Subdomain resolves | Scheduled check (later) / manual |
| 8 | Done | Baseline call held or declined | Manual |

## 2. Ticket properties
| Label | Internal name (suggested) | Type | Filled by |
|---|---|---|---|
| Customer type | `onboarding_customer_type` | Dropdown: New customer, Existing customer | Workflow A (company has an earlier closed-won deal → Existing) or manual |
| Strategic / pilot | `onboarding_strategic` | Checkbox | Sales at close |
| Jira ticket | `onboarding_jira_key` | Single-line text | Skill |
| Planned subdomain(s) | `onboarding_subdomain` | Single-line text | Skill / engineering |
| Dev handoff date | `onboarding_dev_handoff_date` | Date | Skill |
| Production date | `onboarding_prod_date` | Date | Jira sync |
| Product turnover date | `onboarding_turnover_date` | Date | Skill (triggers Workflow B) |
| Subdomain live date | `onboarding_subdomain_live_date` | Date | Check / manual |
| Kickoff call booked | `onboarding_kickoff_booked` | Date | Meetings workflow |

Deal close date already exists on the associated deal.

## 3. Workflows
**A. Welcome email** (ticket-based)
- Enroll: ticket created in the onboarding pipeline.
- Branch on Customer type → send *Welcome: new customer* or *Welcome: existing customer* (`templates/welcome-email-*.md`) to the deal's primary contact, from the ticket owner.
- If Strategic / pilot is checked → create a task for the ticket owner: "Book kickoff call (strategic)".
- Set stage 1.

**B. Product turnover email**
- Enroll: Product turnover date is known.
- Send *Product turnover* (`templates/turnover-email.md`), set stage 6.
- Create a task 5 days later: "Check subdomain is live".

**C. Meeting booked**
- Enroll: a meeting is booked through the onboarding scheduling link with a contact associated to an open onboarding ticket → set Kickoff call booked to the meeting date.

**D. Overdue alerts** (internal notification to ticket owner)
- Stage 1 for more than 1 business day (no dev handoff yet).
- Stage 4 for more than 2 business days.
- Stage 5 and no turnover date after 1 business day.

## 4. Jira → HubSpot
First check whether the HubSpot–Jira integration (HubSpot App Marketplace) is available on the plan and can update ticket stages from Jira status. If not, a scheduled Claude task does it twice a day (morning and mid-afternoon) using the Jira ticket property to match.

## 5. Dashboard: "Onboarding speed" (share with leadership)
| Report | Type |
|---|---|
| Median days: deal close → product turnover, by month (baseline 4–5 weeks) | Line |
| Average time in each stage, last 90 days | Bar (HubSpot "time in stage") |
| Onboardings turned over this month | Number |
| % meeting targets (≤ 1 day to dev, ≤ 10 business days to turnover) | Number / gauge |
| Open onboardings by stage | Funnel / board |

## 6. Connector
The Claude HubSpot connector must point at this portal (claude.ai Settings → Connectors → HubSpot: disconnect and reconnect with the Bonafide HubSpot login). The command center's HubSpot section and the skills' HubSpot steps depend on it.
