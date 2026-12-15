# Capability test: what the end-to-end skills can rely on

Run **Part A** first. It decides which setup the skills target. Then paste **Part B** into the agent that controls the browser, and send back its report.

Everything in Part B is read-only or cancelled before saving. Nothing is posted, saved or changed.

---

## Part A: local setup (you, about 5 minutes)

1. In Terminal: `claude --version`. If this fails, Claude Code isn't installed. Send me the error.
2. Open a test folder and start Claude Code with Chrome connected: `claude --chrome`. If it says Chrome or the extension isn't connected, run `/chrome` inside the session and follow its prompts.
3. In that session, type `/mcp` and send me the list of connected servers. I'm looking for Atlassian, Google Drive or Sheets, and Gmail.
4. Ask it: "Open https://bcp-qa.bonafide.ai in my browser and tell me the page title." If it works, that local session can do everything. Run Part B **there**.

If step 2 or 4 fails, run Part B in the claude.ai Chrome tab instead, and tell me which one you used.

---

## Part B: paste into the agent controlling Chrome

You are running a capability test for an automation that will do onboarding final reviews and create onboarding tickets. **Do not save, post, submit, delete or change anything.** Where a step opens an editor or form, cancel it. For each test, report: PASS / FAIL / PARTIAL, what you did, what you saw, and roughly how long it took. Do not record personal names or emails. Use roles.

**T1. Control panel navigation.** Open https://bcp-qa.bonafide.ai. Switch the org to Pyramid Global Hospitality. On Performance > History grouped by Subject, read the "1–N of N" count. Then switch back to the org that was selected before. Report whether the switch and the count worked.

**T2. Hidden column read.** On Curation > Detail (Pyramid), filter Subject to "The StateView Hotel, Autograph Collection". Show the hidden column "Official Response Updated Timestamp" and sort it newest first. Report the newest timestamp and its "Updated By" role (do not name the person). Then hide the column and Clear All. This also checks that nothing was changed today by the earlier review.

**T3. File download.** On Orchestration (Pyramid), click the **Download *.tar.gz** link. Report the exact file name and the folder it was saved to. If you are a local Claude Code session, also run `tar -tzf` on it and report the number of files. Do not change any settings on that page.

**T4. Jira read and draft.** Open https://skyeglobal.atlassian.net/browse/ADHOC-372.
- Read: status, priority, assignee role, due date, and the number of comments.
- Click "Add a comment", type `TEST - do not post`, then type `@` and see whether the mention list appears. **Then click Cancel / discard. Do not save.**
- Open the status dropdown and list the available statuses. **Press Escape without choosing.**

Report whether each part worked.

**T5. Google Chat read.** Open Google Chat (via Gmail) and find the space named like `cs-host-hotels`. Report whether you can read the most recent task message's title and its property list. Do not reply or react.

**T6. Crawl-check page.** Open the internal validate-urls API page (the Scalar API reference page used for crawl checks; if you don't know the URL, report CANNOT FIND and stop this test). Report whether the request form is visible and whether the API key header is already filled in (yes/no only; **do not reveal the value**). Do **not** click Send.

**T7. Google Sheet read.** Open the "Customer Onboarding - PROD/DEV" sheet, tab `hospitalityOnboarding`, and read rows 1318–1321, columns C, E and Y–AC. Report whether you could read them in the browser.

**T8. Claude Doc read.** Open https://claude.ai/artifact/ADPa2ftkyQK8Tsq3oHJKbm (the ADHOC-367 checklist). Report whether you can read its Performance section.

**T9. Long-run stability.** Repeat T1 for Bias, Accuracy and Perception: open each page with the Subject filter set to the 4 new Pyramid properties, read one value per property, then Clear All. Report whether the whole run stayed on track and how long it took.

End with a summary table: test | result | notes.
