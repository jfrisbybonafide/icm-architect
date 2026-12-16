# Email drafts: decisions needed before automating

Found in the Dec 11–15 meeting notes and working docs; these change what the emails can say.

| # | Question | Where the sources disagree | Affects |
|---|---|---|---|
| 1 | Turnaround promise | "72 hours" (CEO, engineering) vs "about a week" (working session) vs "7 business days / 1.5 weeks" (manager). Drafts say **7 business days**. | Both |
| 2 | Can the DNS step start before the build is done? | CEO: yes, with a "coming soon" page. Engineering: no, the CNAME only exists after onboarding. | If yes, email 1 can carry the setup step |
| 3 | DNS record validity window | 6 hours vs 72 hours vs about 1 hour in different notes; the help guide describes two codes, engineering describes one CNAME | Email 2, step 3 |
| 4 | Auto-accept unreviewed answers | 7 business days proposed, not final; old messaging said 30 days. **Email 2 now calls reviewing optional**, which is only true if curation answers are shared with AI without the customer approving them (auto-accept, or on by default). | Email 2 |
| 5 | What the score measures (wording) | Product hasn't confirmed; plan says don't call it a citation rate | Email 2, step 2 |
| 6 | Login | Separate platform invite (often lands in spam) vs login in our email. Preference: **one email from us**. Never a password in email; ask product whether the platform can give us a one-time invite/magic link to put in email 2, or send its invite from our address. | Email 2, step 1 |
| 7 | Who signs and owns replies | CS owner vs sales rep | Both |
| 8 | Strategic / large groups | Some say enterprise or "top six" customers still get a formal call | Whether they get a different email 1 |
| 9 | Customer-facing word for "live" | onboarded / live / released | Both |
| 10 | Show the baseline score at turnover, or hold it for the 30-day check-in? | Exec: send the baseline automatically and explain each section. CS proposal: lead with "what to expect", show growth at 30 days. Middle option: score shown as "day 0" with one line, no walkthrough; the 30-day check-in is the first value call (start vs now). | Email 2, step 2; the video |

**Assets needed:**
- Video and FAQ updated from "3–4 weeks" to the new promise.
- Public booking link.
- Short (~5 slide) baseline report.
- Score guide, add-users guide and curation guide links on howto.bonafide.ai.

**Not in the emails on purpose:**
- Requests for property data or the onboarding sheet (missing data goes to the deal owner).
- The Hilton/Hyatt crawler workaround (internal only).
- The word "kickoff".
