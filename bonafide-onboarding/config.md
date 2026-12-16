# Config

Edit this file when something changes. Values marked **TBD** are asked once and then written here.

## Systems
| What | Value |
|---|---|
| Control panel (QA) | https://bcp-qa.bonafide.ai |
| Control panel (production) | **TBD**: ask the onboarding owner, then fill in |
| Jira site | skyeglobal.atlassian.net |
| Jira project | ADHOC (Ad Hoc board), issue type Task |
| Engineering onboarding sheet | "Customer Onboarding - PROD/DEV", spreadsheet ID `1IsyP51HGX6HS_kQiEV6HCsFQ2t4VY6F3ItwLcTp1zsw` |
| Hospitality tab | `hospitalityOnboarding` (header in row 1, columns A–AO) |
| Brand data tab (new customers only) | `brandData` |
| Crawl-check page | https://d1062zunpp347h.cloudfront.net/scalar#POST/v1/instances/{instance_name}/validate-urls (Scalar API reference, used as the fallback) |
| Crawl-check API (direct) | `POST https://d1062zunpp347h.cloudfront.net/v1/instances/bonafidebot-1/validate-urls` (unconfirmed base path: if it returns 403/404, read the server URL from the Scalar page and update this line) |
| Crawl-check API key | macOS Keychain, service `bonafide-crawl-api-key`. Read it with `security find-generic-password -s bonafide-crawl-api-key -w`. **Never** print, echo, log, write to a file, or show it in chat. |
| Crawl-check instance | `bonafidebot-1` |
| Crawl-check body | `{"urls": [...], "threads": 8, "timeout": 5, "user_agent": "", "undetected": false}` |
| Customer chat spaces | Google Chat, named `cs-<customer>` (for example `cs-host-hotels`) |
| Command center | https://claude.ai/artifact/L4YF8pTV4gqBqfi7TCe12k (artifact slug `9a5c1ed6-de75-4e47-a4db-c539db0d3c1d`; queue format in `dashboard/QUEUE.md`) |
| HubSpot | Account `243812876` (app-na2). Customer Success ticket pipeline `1492255427`: **one ticket per property**, subject `<Property> - <Customer>– Customer Success Onboarding`. Tickets: `https://app-na2.hubspot.com/contacts/243812876/record/0-5/<id>`. Stage IDs in the table below. |
| HubSpot Jira integration | Ticket properties `si_jira_issue_key`, `si_jira_issue_status`, `si_jira_issue_link` (an installed Jira integration; attach the ADHOC issue to each ticket from the ticket's Jira card in HubSpot; don't write these properties directly) |
| Context site | https://context.bonafide.ai (updated by the developer at the production push) |

## hospitalityOnboarding columns
A propertyID · B bonafideID · **C brandName (= the customer, never the hotel brand)** · D subBrandName (hotel brand, e.g. Marriott International, Hilton) · **E propertyName** · F testControl · G preSales · H entityType · I category · J description · K email · L phone · M ownerName · N operatorName · **O domain (official page)** · P city · Q state · R stateCode · S countryCode · T country · U globalRegion · V zipcode · **W marketName** · X industry · **Y–AN compSetIncluded[0..15]**. The last non-empty compSet entry is the property itself; the peers are the entries before it.

## Jira statuses (ADHOC)
Proposed → Scoping → To Do → In Development → In QA / Pending Push to QA → Final Review → Needs Fixing (back to the developer) or Pending Push to Prod → Closed: Done. Also Blocked.

## Team conventions
- **Final review failures:** comment tagging the developer and the QA reviewer, move to **Needs Fixing**, reassign to the developer.
- **Final review pass:** move to **Pending Push to Prod**, reassign to the developer.
- **After production:** log out and in to production (cache). Post in the customer's `cs-` chat space that the properties are in production, tagging the account contact and the Omni engineer. Mark the customer success task done.
- **Onboarding priority:** High by default. Highest for bugs and very large onboardings (hundreds of properties). Medium when the customer has said it can wait (for example "not needed until January").
- **Peer changes after work has started** become a new ad hoc ticket, not a change to the current one.
- **Brands whose sites block the crawler:** Hilton and Hyatt. Use the ADHOC-256 approach (capture property and room details from the brand website).
- **Marriott properties** get the Marriott product catalog as a secondary system of record ("Marriott International, Inc. Product Catalog").
- **Room-level prompts** exist only for the Marriott brand customer. For everyone else, room-type topic paths (`Rooms > {RoomType}`) and `{None}` prompts must return 0 rows.
- Ad hoc standup: Tuesday, Thursday, Friday. Due dates and assignees are set there.

## HubSpot Customer Success pipeline stages
| Stage | ID | Onboarding step |
|---|---|---|
| NEW CLOSED WON | 2399316718 | Deal closed; welcome email (planned) |
| Pre Initialization Tasks | 2399316721 | Prep (note: HubSpot treats this stage as *closed*) |
| Host Kickoff Call (if new Tier 1 and 2) | 4426494692 | Kickoff for Tier 1/2 |
| Followup Email | 2403540697 | Follow-up sent |
| JIRA Ticket Created for Initialization | 2399316720 | `/onboarding-ticket` created the ADHOC ticket |
| Receive Confirmation of Completed Instance and Baseline Setup | 2403540691 | Waiting on engineering (In Development → Closed: Done) |
| Send Platform Access | 2403540694 | Post-prod: turnover email |
| UI Release, Show Baseline, and Platform and Curator Training | 2403540692 | Baseline call |
| Begin Subdomain Process Creation | 2403540696 | Subdomain |
| Apply Curation Agent Post Initialization | 4422540014 | After onboarding |
| (later stages) | | Monthly calls, QBR, reports, maintenance, renewal |
