What changed in Risk Studio, in plain language. The full, detailed record is [CHANGELOG.md](https://github.com/kociubi/risk-studio/blob/main/CHANGELOG.md) in the repository.

## Which version you have

Choose **File ▸ About Risk Studio…** on any page. It shows the version and its release date, the copyright, and links to this user guide, the source code and the license.

![About Risk Studio dialog](images/about.png)
*File ▸ About Risk Studio… shows the version and release date.*

The current version is **0.10.0**, released December 25, 2026. See [0.10.0](#0100-december-25-2026) for what it added.

## How version numbers work

Risk Studio uses [semantic versioning](https://semver.org): **MAJOR.MINOR.PATCH**.

- **MAJOR** goes up for a change that stops older saved files or custom templates from opening.
- **MINOR** goes up for new features, templates or library content.
- **PATCH** goes up for bug fixes and wording.

Starting below 1.0.0 is deliberate. Version 1.0.0 will mark the point where the saved-file formats are considered stable.

Every file Risk Studio saves (bowtie, decision trees, tabletop, scenario, settings and template files) records `appVersion`, the version that wrote it. That's separate from the file's own `version` field, which is the file format and changes only when the format does. Older files without `appVersion` still open. See [Files and templates](Files-and-templates#versions-inside-files).

## Changes since 0.10.0

These will be part of the next version.

- **Fix: panel sections stay open.** On the Bowtie and Decision trees pages, a side panel section could close again by itself if the panel redrew right after you opened it, for example pressing Enter to rename an owner straight after opening **Owners**. It now stays as you left it.
- **Fix: View or Edit follows you between the pages.** The page switch, the scenario bar and the links between the pages (**Open in Bowtie**, **Open in Decision trees**, **Open decision tree**, **Open tree**) now open the next page in the View or Edit you were using. Each page still keeps its own area (Diagram, Table, Plan or Present).
- **Help and this guide describe the whole toolbar**, including **Panel ⟩**, which hides the side panel.

## 0.10.0 (December 25, 2026)

Saved files from 0.9.0 open as before. **File ▸ About Risk Studio…** now also links to this user guide.

### Decision trees about barriers

- **Barrier decision trees.** A decision tree can now start from a barrier, to record the decision whether to use it. On the Bowtie page, a barrier's panel and right-click menu offer **New decision tree**, which opens the Decision trees page with a first draft. A barrier that has a tree shows a small tree mark and offers **Open decision tree**, in View too. Older tree files open as before. See [Barrier decision trees](Barrier-decision-trees).
- **15 barrier starter trees** in a new **Barrier decisions** category: crisis communications, legal counsel, regulatory reporting, customer communications, bill hold, grid control room coordination, breach notification, emergency change, bulk meter command approval, cyber insurer notice, incident response retainer, restore from backups, credential revoke, bulk reconnect and back-billing. They reuse the starter actions, so an action has the same ratings in every tree. **+ New decision tree** uses a barrier's starter tree when there is one, and a new end-to-end scenario adds one for each barrier in its bowtie that has one. See [Starter trees](Starter-trees).
- **Criteria and approver on decision steps.** Each decision can list its criteria, the evidence needed and who approves it (or no one, when it's automated on the criteria). The diagram shows the approver and how many criteria there are. Walk through lets you tick the criteria that are met, asks who approved, and records both in the decision log and its export.
- **Trees show what the decision is about.** With a bowtie linked, the tree panel, Walk through and the decision log show the barrier, its threat or consequence with its likelihood or severity, the worst consequence for a prevention-side tree, and the top event. **Open in Bowtie ↗** opens the Bowtie page with that box selected.
- **Library action picker lists starter actions.** In a step's panel, **Library action** now lists the built-in starter actions after your own. Picking one copies it, with its ratings and barrier links, into your file.
- **Fix: leftover "New action" entries.** Picking an existing action for a new step used to leave a blank "New action" behind in the picker, the Table and the saved file. Now a blank action that nothing uses is removed (Undo brings it back), and blank leftovers in older files are hidden.

### Tabletop

- **Decisions about a barrier.** In Scenario, a barrier on the threat path left for players to decide has **+ Decision point**, and in Decision points an **About a barrier** field does the same. When a decision tree starts from that barrier, it's linked and fills the question and options. The decision point shows the barrier's implementation status and how it plays, the facilitator guide names it, and checks flag a barrier tree that no decision point uses. See [Tabletop decision points](Tabletop-decision-points).
- **Criteria in the outputs.** The facilitator guide and participant handout show a linked decision step's criteria and approver.
- **Barrier status list.** Present has a new Word output listing every barrier in the linked bowtie, escalation barriers included, with its implementation status and how it plays on the threat path. It's for information, separate from the other outputs. See [Tabletop outputs](Tabletop-outputs).

### Templates, the guided builder and end-to-end sets

- **Find a template.** The template list has a search box that narrows the 39 templates by name, top event, hazard, source, category or system, and says when nothing matches.
- **Dialogs open at the top**, and starting from a template, a blank bowtie or the builder says what was started and that Undo brings the old bowtie back. In the builder, going back to a custom scenario keeps a title, hazard or top event you typed.
- **End-to-end sets that open the builder** now say they start a new scenario and how many decision trees come with it, and the button reads **Create bowtie and start scenario**. The Decision trees page then opens on the set's first tree. See [End-to-end scenarios](End-to-end-scenarios).

### Opening, viewing and moving around

- **Files open in View.** **File ▸ Open…** on all three pages opens the file in View, and opening a scenario file sets every page to View, so readers can't change shared work by accident. **Edit** switches back.
- **Bowtie View: right-click and arrow keys.** In View, right-click a box for **Show details** or **Edit**. The arrow keys move the selection from box to box following the drawn layout, and the side panel follows. See [Keyboard shortcuts](Keyboard-shortcuts).

### Storage

- **Owners and lists stay in the browser.** With **Keep work in this tab only** on, the Bowtie page's owners, custom applications and hosting choices now stay in the browser like other settings, so a new tab has them. It also means owner names stay in the browser after the tab closes, until **Clear data from this browser…**.
- **First-page check.** When the first page of a tab finds the browser storage completely empty, it reloads once to check, so work done on that page can't end up in a blank, separate storage and be lost. A brand-new browser now loads its first page twice. See [Settings, storage and your data](Settings-storage-and-your-data#why-a-new-browser-loads-its-first-page-twice).

### Fixes found while writing this guide

- The Starter trees dialog and search now name the threat or consequence each incident starter tree starts from (most used to read "undefined").
- In the tabletop, **+ Decision point** and **About a barrier** start at the barrier tree's first decision, so the facilitator guide shows its criteria, evidence and approver. A tree for a barrier you typed into the bowtie yourself is now found too, and **Fill options from the tree** no longer adds the same options twice.
- **File ▸ Open…** on the Bowtie page refuses a decision trees, tabletop, settings or other non-bowtie file with a message, instead of opening it as an empty bowtie.
- SVG and PNG exports include reference codes when they show on screen.
- A threat or consequence you add by hand gets a type from its name once you rename it.
- In View, the **+** and **−** keys zoom on the Bowtie and Decision trees pages, and **Ctrl+Y** redoes in the Decision trees Table.
- With **Keep work in this tab only** on, template cards say "Saved in this tab", and the Save as template dialog says such a template goes when the tab closes.
- Help, the README and the other repository docs now match the app on these points and on Restore last session, where display options are kept, the tabletop checks, the 22 ready-made exercises and what hosting adds to an exercise.

### Documentation

- **This user guide.** 27 pages with screenshots, kept in the repository's `docs/wiki/` folder and copied to the wiki on every change.
- The repository's `docs/journeys/` folder documents 103 user journeys for the two roles (risk profiler and risk stakeholder), each with its steps, result and tests.

## 0.9.0 (December 24, 2026)

The first numbered version. Everything built before it is part of this baseline:

- the **Bowtie** page: diagrams, templates and the guided builder, Table mode with Excel export, View filters and search, Present mode with PDF and PowerPoint
- the **Decision trees** page: trees with a shared, rated action library, starter trees, Table with Excel export, and Walk through with a decision log
- the **Tabletop** planner: the seven planning steps, the MSEL and the exercise package
- **end-to-end scenarios** that tie a bowtie, its trees and an exercise together
- **Keep work in this tab only**, **File ▸ Settings…** with settings files, and file size limits
- the **AI edition** for Claude

New in 0.9.0 itself:

- **File ▸ About Risk Studio…** on all three pages, with the version, release date, copyright and links to the repository and license.
- Saved files record `appVersion`, the version that wrote them.

**Related:** [Home](Home) · [Files and templates](Files-and-templates) · [Barrier decision trees](Barrier-decision-trees) · [Troubleshooting and FAQ](Troubleshooting-and-FAQ)
