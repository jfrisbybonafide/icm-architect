# Product turnover email (DRAFT v0: Phase 2)

Sent by HubSpot when "product turnover date" is set (after `/final-review KEY post-prod` and your approval).

**Subject:** {{company.name}}: your Bonafide product is ready

Hi {{contact.firstname}},

Your Bonafide product is live.

**1. Log in:** [CONTROL PANEL LINK]
- Username: your email address
- First-time password: [STANDARD FIRST PASSWORD POLICY: to be decided]; you'll be asked to change it at first login.

**2. Connect your subdomain:** [SUBDOMAIN(S) created by engineering]
Your domain contact needs to add this DNS record: [RECORD]. [Note: the code is valid for six hours (to confirm).] Instructions: [HELP SITE LINK]

**3. Understand your AI alignment score:** [OVERVIEW DOCUMENT / VIDEO LINK]

**4. Review your baseline with us:** [MEETING SCHEDULER LINK]

{{owner.firstname}}

---
Decisions needed before this can be automated: first-password policy, the DNS validity window, where the subdomain value comes from (Jira ticket field or comment), the alignment-score overview.
