Risk Studio keeps your work in the browser while you edit, but the only copy that lasts is a file you save. This page covers saving and opening files on all three pages, the kinds of file Risk Studio uses, your own templates, and where to find each export.

It is mostly for risk profilers, who create and share files. Risk stakeholders who only open files a colleague sent can skip to [Open a file](#open-a-file).

## Save your work

Every page has a disk button just right of **File ▾**. Click it, or press **Ctrl+S**, to save the document on that page to a `.json` file.

1. Click the disk button (or press **Ctrl+S**).
2. The first time, the browser asks where to save. Risk Studio suggests a name from the document's title, such as `mdms-compromise.bowtie.json`.
3. After that, each save goes straight back to the same file (in Chrome and Edge).

Hover over the disk button to see which file the page is linked to, when it was last saved, and whether auto-save is on. **An orange dot on the disk button means there are changes not saved to the file yet.** Until the page is linked to a file, the tooltip says "Not saved to a file yet; your work is kept in this browser."

To save a copy under a new name, use **File ▸ Save As…** (**Ctrl+Shift+S**). From then on, the page saves to the new file.

> **Save before you close the tab.** By default Risk Studio keeps your work in the browser tab only, and it is gone when the tab closes unless you saved it to a file. See [Settings, storage and your data](Settings-storage-and-your-data).

## Chrome and Edge versus Firefox and Safari

Use Chrome or Edge if you can. They let a web page write back to a file you chose, which the other browsers don't.

| | Chrome and Edge | Firefox and Safari |
|---|---|---|
| Disk button and **Ctrl+S** | Save back to the file you opened or saved | Download a new copy each time |
| **File ▸ Save As…** | Pick a new file to save to | Shown as **Download a copy…** |
| **File ▸ Open…** | The browser's Open dialog, linked to the file | A file upload (a copy, not linked) |
| **Auto-save every 5 minutes** | Available | Greyed out |
| **Connect templates folder…** | Available | Not available; use **Import template files…** |

The first time Firefox or Safari saves, Risk Studio explains in a **Saved as a download** note that each save downloads a new copy. In Firefox, turn on **Settings ▸ General ▸ Files and Applications ▸ Always ask you where to save files** so you can choose where each copy goes.

## Auto-save to the file

In Chrome and Edge, tick **File ▸ Auto-save every 5 minutes** (also in **File ▸ Settings…**) to keep the linked file up to date.

- It saves only to a file you opened or saved on this page, and only when something changed.
- It never shows a permission prompt. If the browser no longer allows writing to the file, auto-save just skips; the next **Ctrl+S** asks.
- A message "Auto-saved" and the file name appears each time it saves.
- The choice is remembered for each page in this browser.

The link between the page and the file lasts until the page reloads. Moving to another page with the **Bowtie / Decision trees / Tabletop** switch, reloading, or loading a settings file all reload the page. Your work is still there, but the next save asks where to save again. Pick the same file to keep saving to it.

## Open a file

1. Choose **File ▸ Open…** on the page for that kind of file.
2. Pick the `.json` file.
3. The document opens **in View**, so nothing in it changes by accident. A message says "Opened … in View. Choose Edit to change it." In Table mode it stays in Table.
4. To change it, click **Edit** in the toolbar.

Each page refuses another page's file with a message that says where it belongs, for example "Could not open: this is a decision trees file. Open it on the Decision trees page." The document on screen stays as it was.

![File menu on the Bowtie page](images/file-menu.png)
*The Bowtie page's File menu: New, templates and the guided builder, Open, Save As, Save as template, Draft with AI and the settings items.*

Opening a file replaces the document on that page. If the open document has changes that aren't saved to a file, you're asked first: **Cancel**, **Save first** or **Replace**. **Replace** keeps the old document in Undo until you close the page, but nowhere else. Nothing is asked when there's nothing to lose (a blank document, or one unchanged since you opened or saved it).

A scenario file (`.scenario.json`) can be opened with **File ▸ Open…** on any of the three pages. It's added as a new end-to-end scenario and opens in View on every page. See [End-to-end scenarios](End-to-end-scenarios).

## File types

All Risk Studio files are JSON. Each has a `format` field that says what it holds.

| File | Saved from | Name ends in | Largest file that opens |
|---|---|---|---|
| Bowtie diagram | Bowtie page | `.bowtie.json` | 8 MB |
| Decision trees (one or more trees and their action library) | Decision trees page | `.dtree.json` | 8 MB |
| Tabletop exercise | Tabletop page | `.tabletop.json` | 20 MB |
| End-to-end scenario (bowtie, trees and tabletop in one file) | **Scenario ▾ ▸ Save scenario file…** | `.scenario.json` | 8 MB |
| Settings | **File ▸ Settings… ▸ Save settings to a file…** | `risk-studio.settings.json` | 1 MB |
| Bowtie template | **File ▸ Save as template…** | `.bowtie-template.json` | 5 MB (in a templates folder or imported) |
| Decision tree template | **File ▸ Save tree as template…** | `.dtree-template.json` | 5 MB (in a templates folder or imported) |

A file over the limit is refused with a message such as "That file is 9.2 MB, larger than the 8 MB this page opens. Check that it is the right file." The document on screen stays as it was. A templates folder simply skips files over 5 MB.

The Decision trees page refuses a bowtie file ("this is a bowtie file. Open it on the Bowtie page."), and the Tabletop page refuses bowtie and decision trees files, telling you to link them in step 2 (Scenario) or step 4 (Decision points) instead. The Bowtie page doesn't check the kind of file, so open each file on its own page.

A tabletop file keeps trimmed copies of the bowtie and trees it links, so it opens and prints on its own. It also holds the facilitator-only ground truth and expected actions, so don't send the `.tabletop.json` to players; send them the participant handout instead (see [Tabletop outputs](Tabletop-outputs)).

## Versions inside files

Every file Risk Studio saves records two numbers:

- `version`: the file format. It changes only when the format does.
- `appVersion`: the Risk Studio version that wrote the file, such as `0.10.0`.

Files from before `appVersion` was added still open. See [Version history](Version-history).

### Why some names say bowtie-studio

Risk Studio was first called Bowtie Studio. Bowtie files still use `"format": "bowtie-studio"`, and the browser storage still uses names that start with `bowtie-studio.`, `decision-trees.` and `tabletop.`. They were kept on purpose so that older files and links keep working. You don't need to do anything about them.

## Your own templates

You can save a diagram or a tree as a template and start new work from it later, next to the built-in templates. The Tabletop page has starter exercises but no custom templates.

### Save a template

1. Build the bowtie or the tree you want to reuse.
2. Choose **File ▸ Save as template…** (Bowtie page) or **File ▸ Save tree as template…** (Decision trees page, saves the tree shown with the library actions it uses).
3. Fill in **Template name**, **Category** (it starts as *Custom*; pick an existing category or type a new one) and, if you like, **Description (optional)**.
4. In Chrome and Edge, leave **Save into a templates folder (you choose it next; it is remembered)** ticked to write the template into a folder. Untick it to keep the template in this browser.
5. Click **Save template**.

When a folder is connected, the template is written there as a file (for example `outage-playbook.bowtie-template.json`), with a number added if the name is taken.

### Use a templates folder

A templates folder lets a team share templates: point everyone at the same shared folder (for example on OneDrive or SharePoint). The repository has a `custom-templates` folder with two examples you can use.

1. Open the template list: **File ▸ New from template…** (Bowtie) or **File ▸ New from starter tree…** (Decision trees).
2. Under **Custom templates** (Bowtie) or **Custom starter trees** (Decision trees), click **Connect templates folder…** (Chrome and Edge).
3. Choose the folder. Every matching `.json` file in it is listed: bowtie files on the Bowtie page, decision tree files on the Decision trees page. Any saved bowtie file works as a template too; its title is used as the name.
4. Click a card to use it. A tree template's actions are reused when the open file already has an action with the same library key.

The folder is remembered. The browser may ask once per session to allow access again; click **Allow access to "…"**. **Reload**, **Change folder…** and **Disconnect** sit next to the folder name.

![New from template dialog](images/bowtie-template-picker.png)
*The template list, with Find a template at the top and the Custom templates section with Connect templates folder… and Import template files….*

### Import template files (any browser)

**Import template files…** in the same section adds one or more template files to the browser. They show as "Saved in this browser" (or "Saved in this tab" while **Keep work in this tab only** is on), and the ✕ on a card removes one.

Templates saved or imported into the browser are stored with your other work. With **Keep work in this tab only** on (the default), that means this tab: they're gone when the tab closes. To keep templates for good, use a templates folder or keep the template files and import them again.

Templates are plain data. They go through the same checks as opening a file, and no code is ever loaded from a template or a folder. More detail for template authors is in [custom-templates/README.md](https://github.com/kociubi/risk-studio/blob/main/custom-templates/README.md).

## Exports

Files you save can be reopened in Risk Studio. Exports are for people who don't use it. Each is described on its own page.

| Page | Export | Where | More |
|---|---|---|---|
| Bowtie | SVG and PNG of the diagram | **Export SVG**, **Export PNG** in the toolbar (Diagram only) | [Building a diagram](Bowtie-building-a-diagram) |
| Bowtie | Excel workbook of the register | **⤓ Export to Excel** in Table | [Table and Excel](Bowtie-table-and-Excel) |
| Bowtie | PDF pages and PowerPoint deck | **Save as PDF…** and **Export PowerPoint** in Present | [Present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint) |
| Decision trees | SVG and PNG of the tree | **Export SVG**, **Export PNG** (Diagram only) | [Building a tree](Decision-trees-building-a-tree) |
| Decision trees | Excel workbook of the action library | **⤓ Export to Excel** in Table | [Action library and ratings](Action-library-and-ratings) |
| Decision trees | Decision log (Markdown) | **Export log** in Walk through | [View and walk through](Decision-trees-view-and-walk-through) |
| Tabletop | Facilitator guide, participant handout, evaluator sheet, after-action report, barrier status list (Word), briefing deck (PowerPoint), MSEL (Excel) | Present, plus **Guide (Word)** and **Deck (PowerPoint)** in the toolbar | [Tabletop outputs](Tabletop-outputs) |

**Related:** [Settings, storage and your data](Settings-storage-and-your-data) · [End-to-end scenarios](End-to-end-scenarios) · [Starter trees](Starter-trees) · [Troubleshooting and FAQ](Troubleshooting-and-FAQ) · [Security and privacy](Security-and-privacy)
