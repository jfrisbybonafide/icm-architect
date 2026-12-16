# Ticket template (ADHOC onboarding)

Based on ADHOC-367 and ADHOC-372 as created by the onboarding owner.

## Summary
`Onboard <Property 1>, <Property 2> and <Property 3> (<Customer>)`

Append a short clause for an extra change, joined with "&": e.g. `… & remove test/control group distinction (<Customer>)`.

## Priority
High by default. See `config.md` for Highest and Medium.

## Description (markdown)

```
#### Background

Onboarding <N> additional properties for <Customer>.<One more sentence only if there's a special change, e.g. "and <Customer> no longer needs test/control groups.">

#### References

* <customer website, if new customer or if relevant>
* [Customer Onboarding - PROD/DEV](https://docs.google.com/spreadsheets/d/1IsyP51HGX6HS_kQiEV6HCsFQ2t4VY6F3ItwLcTp1zsw/edit?usp=sharing) sheet: hospitalityOnboarding, brand: <Customer>

#### Acceptance Criteria

- [ ] Use each property's official website as primary system of record:
- [ ] <Property 1>: <official URL>
- [ ] <Property 2>: <official URL>
- [ ] For <the Marriott properties, by name>, use the Marriott product catalog data as secondary system of record
- [ ] For <Hilton/Hyatt property>, follow the approach in https://skyeglobal.atlassian.net/browse/ADHOC-256 to capture property and room details from the brand website, since <Brand> blocks BonafideBot
- [ ] <Any special request, one line each>
- [ ] All modules including orchestration (confirm whether brand data should be included for orchestration)
- [ ] Add the properties to the context site (http://context.bonafide.ai )
- [ ] Subdomain: <existing customer: add the properties to <existing subdomain> | new customer: create <subdomain> on <site, in priority order: property → ownership → management>> and post it on this ticket before the production push
- [ ] Engineering config: <existing customer: load only the new properties | new customer: all properties>; stages to skip: <none, or list>; measure date: <today unless the customer needs a later date>
- [ ] Peers (see onboarding spreadsheet — compset already populated per property in the client data sheet)
```

Flag in the ticket (and at the gate) anything unusual about the properties, for example two hotels sharing one building that each need their own site crawled.

Leave out lines that don't apply (no Marriott properties → no product catalog line; no blocked brand → no ADHOC-256 line). Keep the wording otherwise as is: the team recognises it.

**Subdomain line:** include it only once engineering has agreed to create subdomains during the build (see `ROADMAP.md` Blockers). Until then, leave it out and put the subdomain plan in the gate summary for the user.
