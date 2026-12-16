# How the onboarding emails should look and send

The aim: each email reads like a short note from a person, not a newsletter, and every link opens cleanly for someone outside Bonafide.

## Sending
- **Send from the CS owner's own inbox** (HubSpot 1:1 email from the ticket owner, connected inbox), not as a marketing email. It lands in Primary, not Promotions, and replies come back to a person and stay on the thread.
- **Email 2 is a reply-all on email 1's thread.** Two emails in one conversation, with everyone the customer CC'd already on it.
- Plain layout: no banner, no header image, no colored blocks. Bold only for the action in each paragraph. At most one button (email 2's login).

## Links
- **Descriptive link text, never a bare URL.** "Getting started with Bonafide", not `https://...`.
- **No more than four links in an email.** Every extra link is something to ignore, and link-heavy emails score worse with spam filters.
- **No link shorteners** (bit.ly and similar): spam filters penalize them and customers distrust them.
- **Only bonafide.ai links** (howto.bonafide.ai, the platform, the booking page). Customers see a familiar domain, and it looks like one product.
- **Never link Google Drive files to customers.** Outside Bonafide, a Drive link usually shows a "request access" screen, which is the least professional moment in the whole flow. The kickoff video and the client FAQ are in Drive today: move them to howto.bonafide.ai or HubSpot Files first.

## One "Getting started" page instead of a list of links
Email 1 links to one page on howto.bonafide.ai that holds: the 5-minute video (playing on the page), the FAQ as a page rather than a PDF, the guides in the order they'll need them (log in, add users, review answers, connect subdomain), and the booking link. One link in the email, and when a guide changes, no template has to.

## Video
Email can't play video. If the video shows in the email at all, use a still from it with a play symbol, linking to the Getting started page. Host it on the page (or HubSpot video), not Drive or a raw .mp4, so it plays in the browser and HubSpot can tell us who watched.

## Attachments
- **None by default.** Attachments are what trigger spam filters and "is this safe to open?" moments, they can't be updated after sending, and we can't see whether they were opened.
- The baseline report lives in the platform; link to it. If a PDF is ever needed (for example, a customer who wants to forward it), keep it under 2 MB and name it plainly: `{{Company}} Bonafide baseline report.pdf`.

## Subject and preview text
- Subject under 50 characters, with the customer's name, no "Welcome to" boilerplate in both emails.
- Always set preview text (the grey line inboxes show after the subject); otherwise inboxes show "Hi Name, ..." or a link.

## Signature (the same on every email)
```
First Last
Customer Success, Bonafide
Book time with me · howto.bonafide.ai
```
Small logo optional. No quotes, no badges, no social icons, no confidentiality footer.

## Personalization tokens
Every `{{ }}` token needs a fallback in HubSpot (e.g. first name → "there"), so nobody receives "Hi ,". The workflow should not send if `company.name` or the owner is empty.

## Before switching it on
Send each email to a Gmail and an Outlook address and read it on a phone: check the preview text, that every link opens without a login or access screen, and that the button shows in Outlook.
