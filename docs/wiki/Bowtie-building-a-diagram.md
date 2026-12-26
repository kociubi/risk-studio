This page is for risk profilers who build bowties. It covers the three ways to start (blank, template, guided builder), then how to add and edit boxes, use the library, the right-click menu and the keyboard, and write descriptions.

Everything here happens in **Diagram** with the **View** / **Edit** switch on **Edit**. In View the building tools are hidden so nothing changes by accident. If a term is new to you, see [Concepts and glossary](Concepts-and-glossary).

## The toolbar

The header runs along the top of the page. From left to right:

| Control | What it does |
|---|---|
| **Bowtie / Decision trees / Tabletop** | Moves between the three pages. On most screens the middle label reads **Trees**. |
| Mode button (round) | **Standalone** (gray) or **End-to-end** (purple). See [End-to-end scenarios](End-to-end-scenarios). |
| **Diagram / Table / Present** | The diagram, the same bowtie as a register ([Table and Excel](Bowtie-table-and-Excel)), and pages for PDF and PowerPoint ([Present](Bowtie-present-PDF-and-PowerPoint)). |
| **View / Edit** | View is read-only; Edit lets you change things. Moving to another page keeps the one you are using. |
| **File ▾** | New, templates, the guided builder, Open, Save As, templates, Draft with AI, **Auto-save every 5 minutes**, Settings, **Keep work in this tab only**, Clear data and About. In View, the items that change the diagram are hidden. |
| Disk button | Saves to a file (**Ctrl+S**). An orange dot means unsaved changes; hover to see the file name. See [Files and templates](Files-and-templates). |
| **↶ Undo** / **↷ Redo** | Step back and forward through changes (Edit only). |
| **+ Threat** / **+ Consequence** | Add a threat or consequence (Edit only). |
| **−**, zoom percentage, **+**, **Fit** | Zoom out, the current zoom, zoom in, and fit the whole diagram to the screen (**F**). Hidden in Table. |
| **Export SVG** / **Export PNG** | Save a picture of the diagram ([details](Bowtie-present-PDF-and-PowerPoint#export-svg-or-png-from-diagram)). Shown only in Diagram. |
| **Search** (magnifier) | Searches the diagram, the library and the templates (**Ctrl+K** or **/**). See [Search everything](Bowtie-view-filters-and-search#search-everything). |
| **? Help** | Help for the area you are in (**?**). It has tabs for every area. |
| **Panel ⟩** | Hides the side panel to give the diagram more room; it then reads **⟨ Panel**. The `\` key does the same, and the page remembers your choice. |

On narrower screens the toolbar shortens its labels: **Undo**, **Redo**, **Search** and **Help** show only their icons and **Export SVG** reads **SVG**. Hover over a button for its full name. In end-to-end mode a purple scenario bar appears under the header.

## The side panel

The panel on the right changes with what is selected:

- **Nothing selected (Edit):** the **Diagram** title and **Theme**, the **Show** options (what each box shows) with **Fill missing descriptions**, **Applications** (the application list and where each is hosted), **Owners** (the owner list), **Add threats & consequences** (the library), a **Summary** of counts, an **Implementation status** bar and **How to use** tips.
- **A box selected (Edit):** what the box is, coloured buttons to add, move, duplicate or delete, then every field for that box (label, description, ratings, owner, applications) and **Add from library** suggestions. See [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting).
- **View:** **Filter** at the top, then an **Overview** (hazard, top event, **At a glance** counts and every threat and consequence as a link) or the selected box's details. See [View, filters and search](Bowtie-view-filters-and-search).

Sections such as **Show**, **Applications** and **Owners** open and close with a click, and stay as you left them.

## Start from a blank bowtie

A new browser tab opens the Bowtie page with a blank bowtie: a title of "Untitled bowtie", a **Hazard**, a **Top event**, one threat (**Threat 1**) and one consequence (**Consequence 1**). You can start building straight away.

To start over later, open **File ▸ New blank diagram**. In end-to-end mode this item reads **New blank scenario** and starts a new scenario instead (see [End-to-end scenarios](End-to-end-scenarios)).

## Start from a template

Templates are complete bowties with descriptions, owners, application tags and framework references, ready for you to adjust.

1. Open **File ▸ New from template…**. The **Start from a template** dialog opens at its top.
2. Type in the **Find a template** box to narrow the list. Every word you type must appear in a card's name, top event, hazard, source, category or systems, so *head end* finds the head-end templates. The box says how many templates match, or that none do.
3. Or browse the categories: **Cybersecurity**, **Electric Utility - AMI**, **Electric Utility - Grid Modernization**, **Electric Utility - Other**, **Enterprise Data Platform** and **Process safety**.
4. Click a card. Each card shows the top event, the number of threats, consequences, barriers and escalation factors, and the template's source.

What happens next depends on the card:

- Most cards replace the open bowtie with the template. A message says which template started it and that Undo gets the old bowtie back.
- A card that says **Opens in the builder to set where N systems are hosted →** opens the guided builder with that scenario already picked, so you can set hosting first.
- A card marked **End-to-end set** comes with decision trees and a tabletop exercise. **Start end-to-end →** on that card starts it as a new end-to-end scenario.

At the bottom, **Start fresh** offers **Blank diagram** (one threat, one consequence) and **Guided builder →**. Barrier effectiveness starts as **Unknown** in every template so you can rate it for your own organization.

![The template dialog with the Find a template box](images/bowtie-template-picker.png)
*New from template: type in Find a template, or browse the category cards.*

Your own saved templates appear at the top of this dialog under **Custom templates**. See [Save your own template](#save-your-own-template) below.

## Use the guided builder

The guided builder makes a bowtie tailored to where your systems are hosted. Open **File ▸ Guided builder…**.

1. **Category** and **1 · Scenario**: pick a category and a scenario. Picking a scenario fills **Diagram title**, **Hazard** and **Top event**. Choose **— custom —** to write your own; if you go back to a custom scenario, a title, hazard or top event you typed stays.
2. **2 · Where are these systems hosted?**: the scenario lists its systems (for example the Head End System, the Meter Data Management System or the Enterprise Data Platform). For each one:
   - set **Hosted on**, for example **On-premise (utility data center)**, **Corporate cloud (Azure)**, **Vendor cloud (AWS)** or **Third-party SaaS** (the default is marked);
   - tick what it **Matters for**: **Availability**, **Security** and **Integrity**;
   - remove it with **✕**, or add another with **+ Add a system…** (a new system starts with Availability and Security ticked).
   Your hosting choices are remembered as defaults for next time.
3. **3 · Threats & consequences**: tick which to include. The scenario's own items are ticked already. Some threats say **Only if** a system is vendor-hosted or utility-hosted; they are included only when your hosting fits.
4. Set **Barriers per line for extra items** (0 to 4, default 3). It sets how many suggested barriers a threat or consequence gets when you tick one that isn't part of the scenario.
5. Leave **Escalation factors** ticked to include the scenario's escalation factors plus a few matching ones from the library, or untick it for a simpler bowtie.
6. Click **Create bowtie**.

A message says what was built and how many systems it was tailored to (and how many threats came from hosting), and that Undo gets the old bowtie back. What tailoring changes is explained in [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting#how-the-guided-builder-tailors-to-hosting).

![The guided builder with hosting choices](images/bowtie-guided-builder.png)
*The guided builder: pick a scenario, set where each system is hosted, then choose threats and consequences.*

When the builder was opened from **Start end-to-end →**, it says it starts a new scenario and its button reads **Create bowtie and start scenario**.

## One bowtie at a time

The Bowtie page shows one bowtie. **New blank diagram**, a template, the guided builder and **File ▸ Open…** all replace the bowtie on screen.

If the open bowtie has changes that are not saved to a file, you are asked first:

- **Cancel** keeps the open bowtie and does nothing.
- **Save first** saves it to a file, then replaces it. If the save doesn't happen, the open bowtie is kept.
- **Replace** replaces it now. The old bowtie stays in Undo until you close or leave the page, but nowhere else.

Nothing is asked when there is nothing to lose: a blank bowtie, or one unchanged since you opened or saved it. After a replace, **Undo** (or **Ctrl+Z**) brings the old bowtie back.

## Name the hazard and the top event

Double-click the hazard box or the top event knot and type a name, then press **Enter**. You can also select it and type in the side panel. The top event's panel field is **Top event (the moment control is lost)**.

With the hazard or top event selected, the panel's library offers **Common hazards** or **Common top events**. Click one to use its wording.

## Add threats and consequences

- Use **+ Threat** or **+ Consequence** in the toolbar. The new box is selected with its name ready to type.
- Or click the dashed **+ Threat** and **+ Consequence** buttons on the canvas, below the last threat and the last consequence.
- With a threat selected, **+ Threat below** in the panel adds one right after it. With a consequence selected, **+ Consequence below** does the same.

## Add barriers and escalation factors

Select a box. The colored buttons at the top of the panel add what fits there:

| Selected box | Buttons |
|---|---|
| Threat | **+ Preventive barrier** (green), **+ Threat below** (blue) |
| Consequence | **+ Mitigating barrier** (green), **+ Consequence below** (red) |
| Barrier | **+ Barrier after** (green), **+ Escalation factor** (amber) |
| Escalation factor | **+ Escalation barrier** (green), **+ Another factor** (amber) |
| Escalation barrier | **+ Barrier below** (green) |

A new box is selected with its name ready to type. The panel scrolls back to the top each time you pick a different box.

## Move, duplicate and delete

The second row of panel buttons works on the selected box:

- **← Move** and **Move →** move a barrier along its line. On other boxes the buttons read **↑ Move** and **↓ Move**.
- **Duplicate** copies the box with everything under it.
- **Delete** removes the box with everything under it. The hazard and top event can't be deleted.

**Ctrl+Z** undoes any of these.

## Edit text

- Double-click a box to edit its name in place, or select it and press **Enter** (or **F2**). Press **Enter** to keep the change or **Esc** to cancel.
- Every other field is in the side panel: the description, likelihood or severity, type, owner, effectiveness, implementation status, framework reference and applications. These are explained in [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting).

## Add from the library

The library suggests standard threats, consequences, barriers and escalation factors, with their descriptions and framework references.

- **Nothing selected**: the panel's **Add threats & consequences** lists library threats and consequences. Click one to add it. With **Include suggested barriers** ticked, it comes with up to three suggested barriers.
- **A threat or consequence selected**: **Add preventive barrier** or **Add mitigating barrier** lists **Suggested for this item** first, then all barriers of that kind.
- **A barrier selected**: **Add escalation factor**, with **Include suggested escalation barriers**.
- **An escalation factor selected**: **Add escalation factor barrier**.

Narrow any list with the category drop-down (for example **Electric Utility - AMI** or **Hosting & cloud**) or the **Search library…** box. Barriers and escalation factors already on the selected box are left out of its list. A message confirms what was added.

You can also add library items from the global search (**Ctrl+K**); see [View, filters and search](Bowtie-view-filters-and-search#search-everything).

## Use the right-click menu

Right-click a box in Edit for a quick menu. On a touch screen, press and hold; from the keyboard, press **Shift+F10** (or the Menu key) for the selected box.

- **On a barrier or escalation barrier**: **Implementation status**, **Effectiveness**, **Barrier type** and **Owner** (with **New owner…**), then **New decision tree** or, when it has one, **Open decision tree**.
- **On a threat**: **Likelihood** and **Threat type**. **On a consequence**: **Severity** and **Consequence type**.
- **Add**: the same add items as the panel buttons, for example **+ Preventive barrier** or **+ Escalation factor**.
- **Move up** / **Move down** (**Move left** / **Move right** on a barrier), **Duplicate** and **Delete**.
- **Edit text**.

Use the arrow keys to move in the menu, **→** to open a submenu, **Enter** to pick and **Esc** to close. Descriptions, references and applications stay in the side panel.

![The right-click menu on a barrier](images/bowtie-context-menu.png)
*Right-click a barrier to set its status, effectiveness, type or owner without opening the panel fields.*

## Work by keyboard

| Key | What it does in Edit |
|---|---|
| **Tab** | Add a child: threat or consequence → barrier → escalation factor → escalation barrier |
| **Enter** or **F2** | Edit the selected box's name |
| **Del** or **Backspace** | Delete the selected box |
| **Esc** | Deselect |
| **F** | Fit the diagram to the screen |
| **+** / **−** | Zoom in or out |
| **Ctrl+Z** | Undo |
| **Ctrl+Shift+Z** or **Ctrl+Y** | Redo |
| **Ctrl+S** / **Ctrl+Shift+S** | Save / Save As |
| **Ctrl+K** or **/** | Search |
| **\\** | Show or hide the side panel |
| **?** | Help |

Scroll to zoom, drag the background to pan, and hold **Shift** while scrolling to pan sideways. See [Keyboard shortcuts](Keyboard-shortcuts) for all three pages.

## Undo and redo

**↶ Undo** and **↷ Redo** in the toolbar (or **Ctrl+Z** and **Ctrl+Shift+Z**) step back and forward through your changes, up to 200 steps. Undo covers edits in the diagram, the table and the panel, and also a bowtie replaced by New, a template, the builder or Open. The undo history lasts until you close or leave the page.

## Write descriptions in Markdown

Each box has a **Description (Markdown)** box in the panel.

- Use `**bold**`, `*italic*`, `### heading`, `- list`, `1. list` and `[link](https://…)`.
- The **Edit** / **Preview** switch above the box shows the formatted text instead of the editor. It remembers your choice. Double-click the preview to edit again.
- To show the start of each description on the boxes, tick **Description summaries on boxes** in the panel's **Show** section.

Descriptions go into the Present pages, the PowerPoint deck and, if you choose, the Excel export.

## Fill missing descriptions

With nothing selected, click **Fill missing descriptions** in the panel's **Show** section. It writes a description for every box that has none (or only a very short one): library text for library items, and a description from the box's place in the bowtie for the rest. A message says how many were added. Undo takes them back.

Do this before you present or export, so every page has something to read.

## Draft with AI

**File ▸ Draft with AI…** writes a prompt from your description for Copilot, ChatGPT, Gemini, Claude or another chat AI your organization allows. You paste the AI's answer back and click **Build diagram**. Tick **Improve the open diagram** to revise the bowtie you have. The page never contacts the AI itself. See [Draft with AI and the AI edition](Draft-with-AI-and-the-AI-edition).

## Save your own template

**File ▸ Save as template…** saves the open bowtie as a reusable template, with a **Template name**, a **Category** and an optional **Description**. In Chrome and Edge you can save it into a templates folder you choose; otherwise it is kept in this browser.

In the template dialog, **Connect templates folder…** (Chrome and Edge) lists every template in a folder, such as a shared team folder, and **Import template files…** works in any browser. See [Files and templates](Files-and-templates) for the details.

## Save your work

Your bowtie is kept in this browser tab as you work, but it is gone when you close the tab unless you save it to a file. Click the disk button next to **File**, or press **Ctrl+S**, to save a `.json` file. An orange dot on the disk button means unsaved changes. See [Files and templates](Files-and-templates) and [Settings, storage and your data](Settings-storage-and-your-data).

**Related:** [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting) · [View, filters and search](Bowtie-view-filters-and-search) · [Table and Excel](Bowtie-table-and-Excel) · [Files and templates](Files-and-templates) · [Concepts and glossary](Concepts-and-glossary)
