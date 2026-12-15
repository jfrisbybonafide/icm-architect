# Sheet rules (customer sheet → hospitalityOnboarding)

From the onboarding owner's walkthrough (Dec 7 recording) and the existing rows.

1. **Never work from edits the customer makes later.** The customer-facing sheet is link-shared and customers sometimes edit it without understanding the peers. Use the rows customer success points to; if something looks changed or unclear, raise it at the gate.
2. **Column C (brandName) is always the customer** (e.g. "Host Hotels & Resorts", "Pyramid Global Hospitality"), never the hotel brand. Marriott is also a customer, so a "Marriott International" value in C for a non-Marriott customer is wrong. The hotel brand goes in **column D (subBrandName)**.
3. **The comp set must end with the property itself.** Y onward lists the peers, then the property's own name as the last entry (the prompts rank this exact set, so the property must be in it). If the self entry is missing, add it.
4. **Peers:** record the count. Flag a peer that is the property itself (besides the final entry), a duplicate peer, or a peer clearly in another city.
5. **Test/control (F) and pre-sales (G)** only apply to some customers. Leave them blank unless the customer uses test and control groups. Check the ticket history for the customer (e.g. Pyramid dropped test/control in ADHOC-372).
6. **Category (I)** was used for Marriott; usually blank.
7. **Required:** E propertyName (exact official name), J description, O domain (the official property page), P city, Q state, W marketName, X industry = "Hospitality", H entityType = "Property". Contact fields may be "Not available".
8. **Duplicates:** if the property already has a row for the same customer, don't add another. Report the existing row number.
9. Rows go at the **bottom** of the tab, in the request's order.
