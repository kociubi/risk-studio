Risk Studio has no server and no account. Everything you do is kept in your own browser until you save it to a file. This page explains where your work and settings are kept, how to change that, how to start over, and how to carry your settings to another computer.

It matters most to risk profilers, who keep work in progress. Risk stakeholders who only read files can rely on the defaults.

## The Settings dialog

**File ▸ Settings…** on any page puts the page's display options and the saving and privacy choices in one dialog. Changes apply at once. Display option changes can be undone with Undo.

![Settings dialog](images/settings-dialog.png)
*File ▸ Settings… on the Bowtie page: Show, Saving and privacy, Settings file, and Data in this browser.*

The dialog has these sections:

- **Show** (Bowtie and Decision trees pages only): what the boxes show and the theme. The same options are in the side panel's **Show** section when nothing is selected.
  - Bowtie: **Theme** (Light, Dark, Ocean, Print (mono)), **Barrier type**, **Barrier owner**, **Implementation status badges**, **Hosting on application tags**, **Framework references (CIS / NIST / NERC)**, **Description summaries on boxes**, **Reference codes (T1.2, C3…)**, **Application tags & key**, **Threat & consequence type icons**, **Effectiveness legend**. In Table mode the same options choose the columns.
  - Decision trees: **Theme** (Light, Dark, Print (mono)), **Attribute badges on actions (time, reversibility, approval)**, **Description summaries**, **Key at the bottom**.
  - The Tabletop page has no display options, so its dialog starts at the next section.
- **Saving and privacy**: **Auto-save every 5 minutes to the open file** (Chrome and Edge only; see [Files and templates](Files-and-templates)) and **Keep work in this tab only**.
- **Settings file**: **Save settings to a file…** and **Load settings from a file…**.
- **Data in this browser**: **Clear data from this browser…**.

Click **Done** to close it.

The Show options and theme belong to the document. They are saved with the bowtie or the trees (and in their files), so a colleague who opens your file sees what you chose. A new blank document starts with the default options.

## Keep work in this tab only

**Keep work in this tab only** is on by default. It's in the File menu and in **File ▸ Settings…**.

### Why it's on

Chrome and Edge give every HTML page you open from your disk one shared storage area. Any other HTML file you open in the same browser could read what Risk Studio keeps there. With this setting on, Risk Studio keeps your work in the browser tab you are using instead, where other tabs and other pages can't read it.

It is not encryption. Anyone using your computer while the tab is open can see your work, and it doesn't protect against malware. See [Security and privacy](Security-and-privacy).

### What it means for you

- The Bowtie, Decision trees and Tabletop pages still share your work while you move between them in that tab.
- **When you close the tab, the work in it is gone** unless you saved it to a file. For end-to-end scenarios, use **Scenario ▾ ▸ Save scenario file…**.
- If a document has changes that aren't saved to a file, the browser asks before the tab closes (its own question about leaving the page). Moving between the three pages doesn't ask.
- A new tab starts empty. To carry on in another tab, save to a file and open it there.

### What stays in the tab, and what stays in the browser

| Kept in this tab (gone when it closes) | Kept in the browser (stays after the tab closes) |
|---|---|
| The bowtie, trees and exercise you have open, and whether they have unsaved changes | The **Keep work in this tab only** choice itself |
| Your end-to-end scenarios, and whether end-to-end mode is on | Auto-save on or off, for each page |
| Templates saved or imported into the browser | The view each page remembers: Diagram, Table or Present, View or Edit, the side panel open or closed, which sections are open, table options, the tabletop step |
| What you typed in a **Draft with AI** dialog | Whether descriptions open on **Edit** or **Preview** |
| Hand-overs between pages (for example **Open in Bowtie**) | The Bowtie page's lists: your **owners**, your custom applications, and the hosting choices from the guided builder |
| | The templates folder you connected |

The Bowtie page's lists are settings, not documents, so a new tab has them. It also means **owner names stay in this browser after the tab closes**, until you use **Clear data from this browser…**. Owners from any diagram you open are added to your list.

### The one-time question about older work

If your browser already holds Risk Studio work from before this setting existed, nothing is moved without your say. The first page you open in each tab asks **Keep your work in this tab only?**, with three choices:

- **Ask me later**: nothing changes now; you're asked again in the next tab.
- **Keep using the browser's storage**: the setting stays off. Your work stays in the browser's storage, as before.
- **Move it into this tab**: the work moves into this tab and the setting turns on. Save your documents (and scenarios) to files before you close the tab.

### Turn it off or on

1. Untick **Keep work in this tab only** in the File menu or in **File ▸ Settings…**.
2. Confirm with **Keep in the browser**. Your work in this tab moves back into the browser's storage, where it stays after the tab closes (and other pages opened from disk can read it).

Ticking it again asks **Keep your work in this tab only?**; **Keep in this tab only** moves what the browser holds into this tab. Either question has **Cancel**.

## Restore last session

**File ▸ Restore last session** brings back what a page held the last time you used it in this browser. It only shows in standalone mode, when there is such a draft, which happens when **Keep work in this tab only** is off.

With the setting off, in standalone mode, every page still opens blank in a new tab: the first page you open in a tab sets the three pages' drafts aside. End-to-end scenarios are left alone, and in end-to-end mode nothing is set aside. To get a draft back:

1. Open the page whose draft you want (Bowtie, Decision trees or Tabletop).
2. Choose **File ▸ Restore last session**.
3. If the page has changes not saved to a file, you're asked first: **Cancel**, **Save first** or **Replace**.

The page reloads with the draft. Each page restores its own draft.

With the setting on, a closed tab's work is gone, and there's nothing to restore. Save to a file.

## Clear data from this browser

To start over, use **File ▸ Clear data from this browser…** (also in **File ▸ Settings…**). It removes everything Risk Studio keeps in this browser, on all three pages:

- the diagram, trees and exercise you have open, and your scenarios
- settings, custom applications, owners, imported templates and the connected templates folder

It asks first (**Clear Risk Studio data from this browser?**). If the open document has unsaved changes it says so and offers **Save first**; **Clear data** goes ahead. The page then reloads blank.

Files you saved or downloaded are not touched, and nor are other sites. Your **Keep work in this tab only** choice is kept.

## Save your settings to a file

Use a settings file to move your setup to another browser or computer, or to give a team the same owner list and hosting choices.

1. Choose **File ▸ Settings…** on any page.
2. Click **Save settings to a file…**. In Chrome and Edge you choose where; other browsers download it.
3. The file is `risk-studio.settings.json`.

It holds the settings for all three pages: the bowtie and tree display options, auto-save, the view each page remembers, whether descriptions open on Edit or Preview, **Keep work in this tab only**, and the Bowtie page's owners, custom applications and hosting choices. It holds none of your documents.

A settings file can name your owners (teams or people) and internal systems, so share it as carefully as a diagram file.

## Load settings from a file

1. Choose **File ▸ Settings…** on any page, then **Load settings from a file…**.
2. Pick a `risk-studio.settings.json`. The page lists what the file will change, under **Load these settings?**.
3. If the file has owners, custom applications or hosting choices, pick one:
   - **Add to my lists**: keeps yours and adds the file's. For the same application or system, the file's wins.
   - **Replace my lists**: uses only the file's, for each list the file has.

   Otherwise click **Load settings**. **Cancel** changes nothing.
4. The page reloads to apply the settings.

Things to know:

- Owners and applications used in the bowtie you have open stay either way.
- The lists take effect the next time the Bowtie page opens.
- Display options for another page are applied to the document open there the next time you open that page.
- If the file turns **Keep work in this tab only** on or off, that still asks its own question.
- If you opened a file with **File ▸ Open…**, open it again afterwards to keep saving to it (the reload ends the link to the file).

A file that isn't a Risk Studio settings file, comes from another settings version, has nothing usable, or is larger than 1 MB is refused with a message. Anything in it that isn't a known setting with an allowed value is ignored.

Settings files are always loaded by hand. Risk Studio doesn't pick one up automatically.

## Why a new browser loads its first page twice

The first time you open Risk Studio in a brand-new browser (or after you clear the browser's own site data), the first page loads, then loads again a moment later. That's a check, not a fault.

Chrome and Edge can sometimes give a page opened from disk a blank storage area of its own instead of the real one. On the first page of a tab, Risk Studio can't tell that apart from a brand-new browser, so when it finds the storage completely empty it reloads once to look again. If the storage is still empty, it really is new, and the page carries on. This stops work done on that first page from being lost.

For the same reason, a page you move to may reload itself once or twice if it opens onto an empty storage in a tab that has used Risk Studio. It stops after three tries.

**Related:** [Files and templates](Files-and-templates) · [Security and privacy](Security-and-privacy) · [Troubleshooting and FAQ](Troubleshooting-and-FAQ) · [End-to-end scenarios](End-to-end-scenarios) · [Bowtie barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting)
