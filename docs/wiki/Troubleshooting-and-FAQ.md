Answers to the questions people ask most, and what to do when something doesn't behave as expected. Most problems come down to where Risk Studio keeps your work, so [Settings, storage and your data](Settings-storage-and-your-data) is worth reading too.

## My work is gone after I closed the tab

By default (**Keep work in this tab only**), Risk Studio keeps your work in the browser tab you're using, and it's gone when the tab closes unless you saved it to a file. The browser asks before the tab closes when a document has changes that aren't saved to a file, but if you confirmed, the work can't be brought back.

To avoid it next time:

- Save often with the disk button next to **File**, or **Ctrl+S**. An orange dot on the disk button means there are unsaved changes.
- In Chrome or Edge, tick **File ▸ Auto-save every 5 minutes** once the document is linked to a file.
- For end-to-end scenarios, use **Scenario ▾ ▸ Save scenario file…**.
- If you'd rather keep work in the browser's storage after the tab closes, turn off **Keep work in this tab only** in **File ▸ Settings…**. Read [why it's on](Settings-storage-and-your-data#why-its-on) first.

## A new tab is blank

That's expected. Every page opens blank in a new browser tab, so what's on screen is always something you chose.

- With **Keep work in this tab only** on (the default), each tab has its own work. Go back to the tab you were working in, or save to a file there and open the file in the new tab.
- With it off, the last session's work is set aside, not lost. Use **File ▸ Restore last session** on each page (next question).

If you opened the new tab by accident, for example with **Ctrl+click** on the **Bowtie / Decision trees / Tabletop** switch, close it and carry on in the first tab.

## How do I get back my last session?

**File ▸ Restore last session** brings back the draft a page held the last time you used it in this browser. It appears only when there's such a draft, which happens when **Keep work in this tab only** is off and you're in standalone mode.

1. Open the page whose draft you want.
2. Choose **File ▸ Restore last session**.
3. If the page has unsaved changes, choose **Cancel**, **Save first** or **Replace**.

Each page restores its own draft. When the menu item isn't there, there's nothing to restore.

## I can't save back to the file in Firefox or Safari

Firefox and Safari don't let a web page write to a file you chose. In those browsers the disk button and **Ctrl+S** download a new copy each time, **Save As…** reads **Download a copy…**, and auto-save is greyed out.

- In Firefox, turn on **Settings ▸ General ▸ Files and Applications ▸ Always ask you where to save files** to choose where each copy goes.
- To save back to the same file and use auto-save, open the page in Chrome or Edge.

## Chrome or Edge asks where to save again

The link between a page and its file lasts until the page reloads. Moving between the Bowtie, Decision trees and Tabletop pages, reloading, and loading a settings file all reload the page. Your work is still there; the next save just asks where to save. Choose the same file to keep saving to it.

## A file was refused

You see a message when a file can't be opened, and the document on screen stays as it was.

- **"That file is … MB, larger than the … MB this page opens."** The limits are 8 MB for bowtie, decision trees and scenario files, 20 MB for tabletop files and 1 MB for settings files. Check that it's the right file.
- **"Could not open: this is a bowtie file. Open it on the Bowtie page."** (Decision trees page) Open it on the Bowtie page, or link it to your trees.
- **"Could not open: this is a bowtie file. Link it in step 2, Scenario."** or **"…this is a decision trees file. Link it in step 4, Decision points."** (Tabletop page) Link the file in the plan instead of opening it.
- **"Could not open: …"** with another reason: the file is damaged or isn't a Risk Studio file.
- Settings files: **"That is not a Risk Studio settings file"**, **"That settings file is from another version of Risk Studio"** or **"That settings file has no settings Risk Studio can use"**.

- **"Could not open: this is a decision trees file. Open it on the Decision trees page."**, **"…this is a tabletop exercise file. Open it on the Tabletop page."** or **"…this is a settings file…"** (Bowtie page) Open the file on its own page, or load a settings file with **File ▸ Settings… ▸ Load settings from a file…**. **"…that is not a Risk Studio bowtie file"** means the file isn't a bowtie at all. The bowtie on screen stays as it was.

## The page loads twice in a new browser

In a brand-new browser, the first Risk Studio page you open loads twice. That's a check: Chrome and Edge can give a page opened from disk a blank storage area of its own, and the first page of a tab reloads once to make sure the storage really is empty before you start working. A page you move to may also reload itself once or twice for the same reason. Nothing is wrong. Details are in [Settings, storage and your data](Settings-storage-and-your-data#why-a-new-browser-loads-its-first-page-twice).

## I can't edit a file I opened

Files open **in View**, so nobody changes shared work by accident. Click **Edit** in the toolbar. Editing buttons and the editing items in the File menu (such as New, templates and **Draft with AI…**) appear only in Edit.

## What does the "Replace the open …?" question mean?

Each page shows one document at a time. New, a template or starter, the guided builder, **Open…** and some links from other pages replace it. When the open document has changes that aren't saved to a file, you're asked first:

- **Cancel**: keep what's open.
- **Save first**: save it to a file, then replace it. If the save doesn't happen, nothing is replaced.
- **Replace**: replace it now. Undo brings it back until you close the page, but it's kept nowhere else.

Nothing is asked when nothing would be lost: a blank document, or one unchanged since you opened or saved it.

## How do I start over?

- For one page, use **File ▸ New blank diagram** (Bowtie), **New blank file** (Decision trees) or **New blank exercise** (Tabletop), in Edit mode.
- For everything, use **File ▸ Clear data from this browser…**. It removes the open documents, scenarios, settings, custom applications, owners, imported templates and the connected templates folder, on all three pages, after asking. It offers **Save first** when there are unsaved changes, then reloads blank. Saved files aren't touched.

## Which browser should I use?

**Chrome or Edge.** They can save straight back to the file you opened, offer **Save As…**, auto-save every 5 minutes, and connect a templates folder. Firefox and Safari work for everything else, but download a copy each time you save and can't connect a folder (use **Import template files…** instead).

## Where are the owners stored?

The Bowtie page's owner list is kept in this browser, with your custom applications and the hosting choices from the guided builder. It stays when the tab closes, even with **Keep work in this tab only** on, so a new tab has it. Owners from any diagram you open are added to the list.

The owners on each barrier are also saved in the diagram's file. To move the list to another computer, use **File ▸ Settings… ▸ Save settings to a file…**. To remove it, use **File ▸ Clear data from this browser…**. See [Bowtie barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting).

## How do I share work safely?

- Send the saved file: `.bowtie.json`, `.dtree.json`, `.tabletop.json` or `.scenario.json`. The person opens it with **File ▸ Open…**; it opens in View.
- For people who don't use Risk Studio, send an export: PDF, PowerPoint, Word or Excel. See [Files and templates](Files-and-templates#exports).
- Don't send a `.tabletop.json` or scenario file to exercise players: it holds the facilitator-only ground truth. Send the participant handout or the briefing deck.
- A settings file can hold owner names and internal system names. Share it as you would a diagram file.
- Share templates through a folder your team connects. See [Files and templates](Files-and-templates#use-a-templates-folder).

More in [Security and privacy](Security-and-privacy#share-files-carefully).

## Why don't I see Search on the Tabletop page?

The Tabletop page has no search. Search (**Ctrl+K** or **/**) is on the Bowtie and Decision trees pages.

## Which version do I have?

**File ▸ About Risk Studio…** shows the version and release date. See [Version history](Version-history).

## For maintainers: a page shows its header but nothing works

Each page's Content Security Policy allows only that page's own script, named by its hash. If a page's `<script>` or anything in `shared/` was edited without updating the hash, the browser refuses the script and the page doesn't run. Run `python tools/sync_shared.py` to copy the shared code into the pages and rewrite the hashes; `python tools/sync_shared.py --check` reports a stale hash without changing anything. See [Security and privacy](Security-and-privacy#for-maintainers).

**Related:** [Settings, storage and your data](Settings-storage-and-your-data) · [Files and templates](Files-and-templates) · [Keyboard shortcuts](Keyboard-shortcuts) · [Security and privacy](Security-and-privacy) · [Getting started](Getting-started)
