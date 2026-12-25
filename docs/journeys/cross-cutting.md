# Cross-cutting journeys

Journeys that work the same way on all three pages: starting out, moving between pages, saving and opening, browser storage, settings, help and the AI edition. Flow diagrams for opening and replacing documents are in [USER-JOURNEYS.md](../USER-JOURNEYS.md) sections 1 and 2.

Back to [all journeys](README.md).

## X1 First run

**Risk profiler, Risk stakeholder · Works** · Tests: `blank_and_replace`, `blank_new_tab`, `about`

1. Open `index.html` (or any page) in Chrome or Edge. Other browsers work but download a copy each time you save.
2. The page opens blank: an untitled bowtie, one blank tree, or a new tabletop exercise.
3. Start from the File menu: a template or starter, the guided builder (Bowtie page) or **Open…**.

**Result:** what is on screen is always something you chose.

## X2 Move between pages

**Risk profiler, Risk stakeholder · Works** · Tests: `blank_new_tab`, `nav_storage_recovery`

1. Use the **Bowtie / Decision trees / Tabletop** switch at the top left.
2. Each page reopens what it held in this tab.

**Result:** the three tools used as one app in one tab.

## X3 Save to a file

**Risk profiler · Works** · Tests: `save_and_autosave`, `download_fallback`

1. Click the disk button next to **File**, or press **Ctrl+S**. An orange dot means unsaved changes; hover to see the file name.
2. In Chrome and Edge, it saves back to the file you opened or saved; **File ▸ Save As…** (**Ctrl+Shift+S**) picks a new file; **Auto-save every 5 minutes** keeps it up to date.
3. In other browsers it downloads a copy (**Download a copy…**); in Firefox, turn on "Always ask you where to save files".

**Result:** the document kept safely outside the browser tab.

## X4 Open a file

**Risk profiler, Risk stakeholder · Works** · Tests: `security_csp_and_bad_files`, `blank_and_replace`

1. **File ▸ Open…** on the page for that kind of file.
2. Files up to 8 MB open on Bowtie and Decision trees (scenario files too), up to 20 MB on Tabletop. A larger, damaged or unsafe file is refused with a message, and the document on screen stays as it was.

**Result:** the file's document on screen, checked like any other input.

## X5 Replace the open document safely

**Risk profiler · Works** · Tests: `blank_and_replace`

1. Pick New, a template or starter, the builder, Open, or follow a hand-over from another page.
2. If the open document has changes not saved to a file, choose **Cancel**, **Save first** or **Replace**. Nothing is asked when nothing would be lost.
3. Undo brings the old document back until the page is closed.

**Result:** nothing is lost without a question.

## X6 Undo and redo

**Risk profiler · Works** · Tests: `table_mode`, `dtree_basics`, `tabletop_basics`

1. **Ctrl+Z** undoes edits, deletes, replacements and settings changes; **Ctrl+Shift+Z** redoes.

**Result:** mistakes reversed without reloading.

## X7 Restore last session

**Risk profiler · Works** · Tests: `blank_new_tab`

1. A new browser tab opens every page blank, even when an earlier session left a draft.
2. **File ▸ Restore last session** brings that draft back (asking first if the page has unsaved changes).

**Result:** last session's work back after opening a new tab.

## X8 Keep work in this tab only

**Risk profiler · Works** · Tests: `tab_only_storage`

1. On by default: documents, scenarios, owners and custom apps are kept in the browser tab, where other tabs and pages can't read them.
2. Closing the tab ends them unless saved to a file; the page asks first when there are unsaved changes.
3. A browser that holds work from an earlier version asks once whether to move it into the tab. Turn the setting off in **File ▸ Settings…** to keep work in the browser's storage.

**Result:** work kept private to the tab, with a warning before it is lost.

## X9 Clear data from this browser

**Risk profiler · Works** · Tests: `clear_data`

1. **File ▸ Clear data from this browser…**
2. It offers **Save first** when there are unsaved changes, then removes only Risk Studio's own data and reloads blank. Saved files are not touched.

**Result:** a clean start.

## X10 Set options in Settings

**Risk profiler, Risk stakeholder · Works** · Tests: `settings_dialog`

1. **File ▸ Settings…** on any page.
2. Set the page's display options (what each box shows and the theme; see X17), **Auto-save every 5 minutes** and **Keep work in this tab only** (X8). **Clear data from this browser…** (X9) is here too. The Tabletop page has no display options.
3. Changes apply at once, and Undo takes them back. The same display options are also in the side panel's **Show** section when nothing is selected.

**Result:** the page set up the way you work; the settings stay in this browser.

## X11 Recover when work seems to vanish

**Risk profiler · Partly** · Tests: `nav_storage_recovery`, `blank_new_tab`

1. If a page opens onto an empty browser storage in a tab that has used Risk Studio, it reloads itself (up to three times) to show the work.
2. If a page switch opened a new tab (for example with Ctrl+click), use **File ▸ Restore last session**.

**Result:** work that seemed lost shows again.

**Gap:** on the first page of a brand-new browser profile opened from disk, work can still be lost when moving between pages.

## X12 Share work with a colleague

**Risk profiler · Works** · Tests: `save_and_autosave`, `custom_templates`, `e2e_mode`

1. Save the document (X3) or a scenario file (E5), or export a PDF, PowerPoint, Word or Excel file.
2. Send it; the colleague opens it (S1) or reads the export (S2).
3. For reusable content, share templates through a folder others connect (B16, D13).

**Result:** work shared as files; Risk Studio itself has no accounts or server.

## X13 Get help

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_basics`, `about`

1. **?** (or the **?** key) opens Help for the current area, with tabs for the others and **Standalone and end-to-end scenarios**.
2. **File ▸ About Risk Studio…** shows the version, copyright and links.

**Result:** answers in the app.

## X14 Search everything

**Risk profiler, Risk stakeholder · Partly** · Tests: `global_search`

1. On the Bowtie and Decision trees pages, **Search**, **Ctrl+K** or **/** (B14, D14).

**Result:** any item found across the open document, the library and the templates.

**Gap:** the Tabletop page has no search.

## X15 Use the AI edition in Claude

**Risk profiler · Works** · Tests: `ai_edition`, `tabletop_ai`

1. Open the AI edition (all three pages published as one Claude artifact; see [ai-edition/README.md](../../ai-edition/README.md)).
2. In Edit, **Ask Claude** builds or changes a bowtie, a tree or an exercise plan from a description; nothing is sent until **Build with Claude**.
3. Open and Save use an upload and a download; in the Claude desktop app, **File ▸ Install as desktop app**.

**Result:** the same tools with AI built in.

## X16 Work by keyboard or touch

**Risk profiler, Risk stakeholder · Works** · Tests: `context_menu`, `file_menu`

1. **Shift+F10** opens the quick menu for the selected item (long press on a touch screen).
2. Arrow keys move between boxes in View on the Bowtie page and through menus; **Tab** adds the next item in Edit; **\\** shows or hides the panel.
3. On narrow screens the toolbar shortens its labels.

**Result:** the app used without a mouse.

## X17 Change what boxes show and the theme

**Risk profiler, Risk stakeholder · Works** · Tests: `settings_dialog`, `table_view_toggle`

1. **File ▸ Settings…**, or the side panel's **Show** section with nothing selected.
2. Choose what each box shows (badges, descriptions, legend, reference codes, columns in Table) and the theme (light, dark or print).

**Result:** the diagram and table show what the audience needs.

## X18 Save settings to a file

**Risk profiler · Works** · Tests: `settings_file`

1. **File ▸ Settings… ▸ Save settings to a file…** on any page.
2. It writes `risk-studio.settings.json` with the settings for all three pages: the bowtie and tree display options, auto-save, the view each page remembers (Diagram, Table or Present, the side panel, open sections, table options), whether descriptions open on Edit or Preview, Keep work in this tab only, and the Bowtie page's lists: owners, custom applications and the guided builder's hosting choices.

**Result:** one small file with your whole setup and none of your documents, to keep, move to another computer or share with a team.

## X19 Load settings from a file

**Risk profiler, Risk stakeholder · Works** · Tests: `settings_file`

1. **File ▸ Settings… ▸ Load settings from a file…** on any page and pick a `risk-studio.settings.json`.
2. The page says what the file will change and asks first. When the file has owners, custom applications or hosting choices, choose **Add to my lists** (keeps yours and adds the file's) or **Replace my lists** (uses only the file's). Owners and applications used in the open bowtie stay either way.
3. The page reloads to apply it. Display options for another page apply the next time that page opens; turning Keep work in this tab only on or off still asks its own question.

**Result:** the same setup as on the computer or team the file came from. A file that isn't a Risk Studio settings file, or is over 1 MB, is refused, and anything that isn't a known setting with an allowed value is ignored.

## X20 Start with a team settings file automatically

**Risk profiler, Risk stakeholder · Partly** · Tests: `settings_autoload`

1. Save a settings file (X18), rename it `settings.json` and put it in the same folder as the pages on the web server (for example the GitHub Pages repository).
2. The first page someone opens in a tab reads it and uses it for anything that browser hasn't set itself: view choices, auto-save, display options for a page with no document yet, and any owners, custom applications or hosting choices list never saved there. If any of it applies to the open page, the page reloads once and says it used the file.
3. With no file, nothing happens. A file that isn't a usable settings file is not used, and the page says why.

**Result:** a team copy of Risk Studio starts with the team's owners, applications, hosting choices and display options, and each person's own changes still win.

**Partly:** pages opened from disk can't read a file next to them (browsers block it), so there the file is still loaded by hand (X19). **Keep work in this tab only** is never set from the file; it stays each person's choice.
