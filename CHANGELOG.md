# Changelog

Risk Studio uses [semantic versioning](https://semver.org): `MAJOR.MINOR.PATCH`.

- MAJOR: a change that stops older saved files or custom templates from opening.
- MINOR: new features, templates or library content.
- PATCH: bug fixes and wording.

The version and its release date are set in one place, `VERSION` and `RELEASE_DATE` in `shared/workspace.js`. To release: change it, add an entry below, run `python tools/sync_shared.py`, and tag the commit `vX.Y.Z`. The version is separate from the `version` number inside saved files, which is the file format and changes only when the format does.

## Unreleased

First page of a tab: when it finds the browser storage completely empty, it reloads once to check. Chromium can give a page opened from disk a blank, separate storage, and on the first page of a tab that couldn't be told apart from a new browser, so what was done there could be lost. A brand-new browser now loads its first page twice.

Settings lists stay in the browser: with **Keep work in this tab only** on, the Bowtie page's owners, custom applications and hosting choices now stay in the browser like the other settings, so a new tab has them. A tab that still holds them from an earlier version moves them once. Owner names therefore stay in the browser after the tab closes, until **Clear data from this browser…**.

Criteria and approver on decision steps: each decision can list its criteria, the evidence needed and its approver (the same levels as an action's approval, or none when it is automated on the criteria). The diagram shows the approver and the number of criteria. Walk through lets you tick the criteria that are met, asks who approved, and records both in the decision log and its export. The tabletop's facilitator guide and handout show them with a decision point linked to that step. The 15 barrier starter trees come with criteria and approvers, and AI drafts can include them.

Barrier starter trees: a new **Barrier decisions** category with 15 starter trees, each the decision to use one barrier (crisis communications, legal counsel, regulatory reporting, customer communications, bill hold, grid control room coordination, breach notification, emergency change, bulk meter command approval, cyber insurer notice, IR retainer, restore from backups, credential revoke, bulk reconnect, back-billing), with its criteria and approver. They reuse the starter actions (seven new ones added), so ratings match across trees. **+ New decision tree** on a barrier uses its starter tree when there is one, and a new end-to-end scenario adds one for each barrier in its bowtie that has one, linked to that barrier.

End-to-end sets: when **Start end-to-end →** on a set opens the guided builder (18 of the 23 sets do, to set hosting), the builder now says it starts a new scenario, names how many decision trees come with it, and its button reads **Create bowtie and start scenario**; started from standalone it also says that end-to-end mode turns on. The Decision trees page then opens on the set's first tree instead of its last.

Fix: leftover "New action" entries in the decision tree editor. Every new action step makes a blank library action, and **+ Yes / No** makes two, so picking an existing action for the step left the blank one behind in the **Library action** picker, the Table and the saved file. Now a blank action that nothing uses is removed when its step picks another action or makes a new one, when the step or its decision is deleted, or when the tree is deleted (Undo brings it back). Blank leftovers saved in older files are hidden from the picker. An action with any detail filled in, or one another step uses, is never removed.

Decision trees: the **Library action** picker in a step's panel now lists the built-in starter actions too, after this file's own actions. Picking one copies it, with its ratings and bowtie barrier links, into this file's library, so a new tree no longer starts with an almost empty picker. A starter action already in the file is listed only once.
Templates and the guided builder: the template list has a **Find a template** box that narrows the 39 templates by name, top event, hazard, source, category or system, and says when nothing matches. Each new dialog now opens at its top (the builder opened from a template card used to open scrolled down to where the template list was). Starting from a template, a blank bowtie or the builder now says what was started and that Undo brings the old bowtie back, and says nothing when the question about unsaved changes is cancelled (the builder's message used to show even then). In the builder, going back to a custom scenario keeps a title, hazard and top event you typed.

Tabletop decisions about a barrier: in Scenario, a barrier on the threat path left for players to decide has **+ Decision point**, and in Decision points a new **About a barrier** field does the same. When a decision tree starts from that barrier, it is linked and fills the question and options (an outcome option now reads "No: Do not use it now" rather than "No"). The decision point shows the barrier's implementation status and how it plays, the facilitator guide names it, and checks flag a barrier tree that no decision point uses or a decision about a barrier that left the bowtie. Linked trees now keep whether they start from a barrier.

Barrier status list: Tabletop **Present** has a new Word output listing every barrier in the linked bowtie, escalation barriers included, with its implementation status, and how it plays for barriers on the threat path. It is for information and separate from the other outputs. The exercise's bowtie copy now also keeps escalation barriers, with their factor and status.

Opening a file opens it in View: **File ▸ Open…** on the Bowtie, Decision trees and Tabletop pages switches the page to View (Table stays Table), and opening a scenario file sets every page to View, so a reader can't change shared work by accident. **Edit** switches back. Changes Claude makes in the AI edition stay in Edit.

Barrier decision trees: a decision tree can now start from a barrier (**Starts from** in the tree panel), to record the decision to use it. On the Bowtie page, a barrier's panel and right-click menu offer **New decision tree**, which opens the Decision trees page with a first draft of the decision (situation, criteria met?, the barrier's library action, outcomes); a barrier with a tree shows a small tree mark and offers **Open decision tree**, in View mode too. Saved tree files gain a `start` field; older files open as before.

Decision trees in their bowtie setting: with a bowtie linked, the tree panel (Edit and View), Walk through and the decision log show what the decision is about: the barrier, its threat or consequence with its likelihood or severity, the worst consequence for a prevention-side tree, and the top event. **Open in Bowtie ↗** (on the tree and on an action's barrier links) opens the Bowtie page with that box selected (`index.html#select=`). The linked-bowtie snapshot in tree files now also keeps likelihood, severity, the top event and the hazard.

Bowtie View arrow keys: up and down now follow the drawn order (a barrier, then its escalation controls, then the factor, then the next row) and pick the nearest column on screen; Up retraces the same steps. Left and right from an escalation box move along the row.

Docs: `docs/journeys/` documents 103 user journeys in seven areas (risk stakeholder, bowtie, decision trees, linking, tabletop, end to end, cross-cutting), each with its role, status, steps, result and tests, plus the barrier-first target model for decision trees. Journeys the app does not support yet are written as targets.

Bowtie page, View mode: right-click a box for **Show details** (opens the Panel; greyed out when it is already open) or **Edit** (switches to Edit mode with the box still selected). The arrow keys move the selection from box to box following the drawn layout, so the Panel updates as you go.

## 0.9.0 - 2026-12-24


First numbered version. Adds **File ▸ About Risk Studio…** (version, release date, copyright, links to the repository and license) on all three pages. Saved files (bowtie, decision trees, tabletop, scenario, settings and template files) now also record `appVersion`, the app version that wrote them; older files without it still open. The LICENSE copyright line now names Ben Kociubinski. Everything built before this (bowtie, decision trees, tabletop planner, end-to-end scenarios, AI edition) is part of this baseline. Starting below 1.0.0 is deliberate: 1.0.0 will mark the point where the saved-file formats are considered stable.
