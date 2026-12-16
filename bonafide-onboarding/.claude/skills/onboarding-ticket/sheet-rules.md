# Sheet rules (customer sheet → hospitalityOnboarding)

From the onboarding owner's walkthrough (Dec 7 recording) and the existing rows.

1. **Never work from edits the customer makes later.** (Legacy requests only. For HubSpot-sourced requests, see rule 10.) The customer-facing sheet is link-shared and customers sometimes edit it without understanding the peers. Use the rows customer success points to; if something looks changed or unclear, raise it at the gate.
2. **Column C (brandName) is always the customer** (e.g. "Host Hotels & Resorts", "Pyramid Global Hospitality"), never the hotel brand. Marriott is also a customer, so a "Marriott International" value in C for a non-Marriott customer is wrong. The hotel brand goes in **column D (subBrandName)**.
3. **The comp set must end with the property itself.** Y onward lists the peers, then the property's own name as the last entry (the prompts rank this exact set, so the property must be in it). If the self entry is missing, add it.
4. **Peers:** record the count. Flag a peer that is the property itself (besides the final entry), a duplicate peer, or a peer clearly in another city.
5. **Test/control (F) and pre-sales (G)** only apply to some customers. Leave them blank unless the customer uses test and control groups. Check the ticket history for the customer (e.g. Pyramid dropped test/control in ADHOC-372).
6. **Category (I)** was used for Marriott; usually blank.
7. **Required:** E propertyName (exact official name), J description, O domain (the official property page), P city, Q state, W marketName, X industry = "Hospitality", H entityType = "Property". Contact fields may be "Not available".
8. **Duplicates:** if the property already has a row for the same customer, don't add another. Report the existing row number.
9. Rows go at the **bottom** of the tab, in the request's order.
10. **HubSpot-sourced requests: no customer sheet row is needed, and a missing row is never a blocker.** The deal and its property company in HubSpot are the source (this is the Dec 14 "handoff agent": data comes from the contract record, the customer is never asked). Fill the row like this, and list every generated item at the gate as "generated, for the CS lead to check":
   - **E propertyName, P city, Q state, W marketName:** from the HubSpot property company (name, address, city, state). Use the exact official name.
   - **O domain (official page):** the HubSpot company's website or domain is the candidate. Confirm it with the crawl check. Use a brand-page URL (for example the franchisor's hotel page) only if the property's own site fails the crawl, and say so.
   - **J description:** one or two factual sentences written from the official page (what and where, no marketing claims). Do not invent amenities.
   - **Peers (Y onward):** until the team's peer prompt is saved in `config.md`, build a set of the property's closest competitors: same city or submarket, same class and brand tier, open and operating, each verifiable with a web search. Match the peer count of the customer's existing rows (check `hospitalityOnboarding`; if unsure, 5 to 8). Give the source for each, then end with the property itself (rule 3). Never copy a peer that is the same property under another name.
   - **Systems of record and brand role (owner, manager or brand):** look them up, cite the source, and flag anything uncertain. These are questions for the deal owner, not for the customer.
