# Email 2: platform access, new customer (DRAFT v3)

**Sent:** when the properties are in production (HubSpot: Send Platform Access), once per deal, from the CS owner's inbox, **as a reply-all on the email 1 thread**, so the domain contact and added teammates are already on it.
Goal: "done when a customer can access and understand the release without attending a call."
The login line is a single button. The starting-score line follows the middle option in open question 10; change it once that's decided.

---

**Subject:** {{company.name}} is live in Bonafide
**Preview text:** Your login, your starting point, and the two things to do first.

Hi {{contact.firstname}},

{{company.name}} is live in Bonafide.

**[ Log in to Bonafide ]**

[IF THE PLATFORM CAN GIVE US A ONE-TIME LOGIN LINK, IT GOES HERE. OTHERWISE: "Your login invite comes in a separate email from [PLATFORM SENDER]. If it isn't in your inbox in a few minutes, check spam."]

**Your starting point.** Each property has an AI Alignment Score from 200 to 850, a bit like a credit score: [STARTING SCORES OR RANGE]. Most properties start low, because AI hasn't had verified information about them before. The score rises as you do the two things below, and at your 30-day check-in we'll show you how far it has moved. [What the score measures](SCORE-GUIDE-LINK)

**Two things to do first**

1. **Review your answers** ([REVIEW TIME] in total). We've drafted answers to the questions guests ask AI about your properties. Answers from your official sources are marked *System of record*. The rest are *Unverified* until you approve them, and only approved answers are shared with AI. Start with any question that has no answer yet. [AUTO-ACCEPT, IF APPROVED: "Anything you haven't reviewed by [DATE] will be accepted as is."] [How to review answers](CURATION-GUIDE-LINK)

2. **Connect your subdomain** (15 minutes, for your domain contact, copied here). In Bonafide, go to Orchestration, then Add subdomain, then Configure, and add the CNAME record it gives you with your domain provider. [Step-by-step guide](https://howto.bonafide.ai/setting-up-bonafide-hosted-content-cname) [IF THE RECORD EXPIRES: "Add it within [WINDOW]; if you miss it, just generate a new one."] Until it's connected, your content is live on your Bonafide-hosted page, so nothing waits on it.

**In 30 days** we'll show you where you started, where you are now, and how AI is using your information. I'll send a time for that check-in; it's the one call worth having.

Questions before then? Just reply, or [pick a time](BOOKING-LINK).

{{owner.firstname}}

*Signature as in `FORMATTING.md`.*
