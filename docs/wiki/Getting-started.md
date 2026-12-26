This page takes you from nothing to a saved bowtie, a linked decision tree and a first look at a tabletop exercise. It takes about ten minutes. Each step links to the page that covers it in full.

## What you need

- **Chrome or Edge** on a computer. Firefox and Safari work too, but they download a new copy of your file each time you save, and they can't auto-save or connect a templates folder.
- A copy of Risk Studio. Download or clone [the repository](https://github.com/kociubi/risk-studio) (on GitHub, **Code ▸ Download ZIP**), and unzip it somewhere you can find it again.

There is nothing to install. Risk Studio has no server, no account and no network access.

## 1. Open the app

Open `index.html` from the folder in Chrome or Edge (double-click it, or drag it into a browser window). The Bowtie page opens with a blank bowtie.

![The blank Bowtie page](images/bowtie-blank.png)
*A new tab opens blank. The page switch is at the top left, with the round mode button beside it and File ▾ next to them.*

Along the top you'll see:

- the **Bowtie / Decision trees / Tabletop** switch, which moves between the three pages (on most screens the middle label is shortened to **Trees**);
- the round **mode button**: gray **Standalone** (the default) or purple **End-to-end** (see step 6);
- **Diagram / Table / Present** with a **View / Edit** switch;
- **File ▾**, with the disk button beside it for saving;
- **↶ Undo** and **↷ Redo** (in Edit);
- **+ Threat** and **+ Consequence** (in Edit);
- **−**, the zoom percentage, **+** and **Fit**, to zoom the diagram;
- **Export SVG** and **Export PNG**, which save a picture of the diagram;
- **Search** (the magnifier, or **Ctrl+K**), which searches the diagram, the library and the templates;
- **? Help** for whatever you are looking at. Every page and area has its own Help;
- **Panel ⟩**, which hides the side panel on the right (it then reads **⟨ Panel**; the `\` key does the same).

On narrower screens some labels shorten (Undo, Redo and Search show only their icons, Export SVG reads SVG); hover over a button to see its full name. In View, the editing buttons are hidden. Each page's toolbar is described in full on its own page: [Bowtie](Bowtie-building-a-diagram#the-toolbar), [Decision trees](Decision-trees-building-a-tree#the-toolbar) and [Tabletop](Tabletop-planning-an-exercise#the-header).

## 2. Start a bowtie from a template

1. Open **File ▸ New from template…**.
2. Type in **Find a template** to narrow the list, for example *disconnect* or *ransomware*.
3. Click a card. The bowtie appears, laid out automatically: the hazard and top event in the middle, threats on the left, consequences on the right, barriers between them.

If you'd rather tailor a bowtie to where your systems are hosted, use **File ▸ Guided builder…** instead. Both are covered in [Bowtie: building a diagram](Bowtie-building-a-diagram).

## 3. Change something

1. Click a barrier (a white box on a line). The side panel shows its details.
2. Set its effectiveness and implementation status in the panel, and pick an owner.
3. Double-click a box to edit its text, or press **Enter** with it selected.
4. Right-click a box for a quick menu of the common settings.

Made a mistake? **Ctrl+Z** undoes it. Barriers and their ratings are explained in [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting).

## 4. Save to a file

Click the disk button next to **File ▾**, or press **Ctrl+S**, and choose where to save. In Chrome and Edge, later saves go straight back to that file. An orange dot on the disk button means there are changes you haven't saved yet.

> **Save before you close the tab.** Your work is kept in this browser tab only (**Keep work in this tab only**, on by default). Closing the tab ends it unless you saved a file, and a new tab always opens blank. See [Settings, storage and your data](Settings-storage-and-your-data).

To open the file later, use **File ▸ Open…**. A file you open opens in **View**, so nobody changes shared work by accident; click **Edit** to change it. More in [Files and templates](Files-and-templates).

## 5. Add a decision tree for a barrier

Decision trees record the decision to use a barrier: the criteria, the choices and who approves.

1. On the Bowtie page, in **Edit**, select a barrier.
2. Click **+ New decision tree** in the panel, or right-click the barrier and pick **New decision tree**.
3. The Decision trees page opens with a first draft of the decision, linked to that barrier. Where there is a starter tree for the barrier, it is used.
4. Add criteria, evidence needed and an approver to the decision step in the panel.
5. Click **Open in Bowtie ↗** to go back. The barrier now shows a small tree mark.

The details are in [Barrier decision trees](Barrier-decision-trees) and [Decision trees: building a tree](Decision-trees-building-a-tree). To rehearse a tree, use **Walk through** ([View and Walk through](Decision-trees-view-and-walk-through)).

## 6. Try one scenario across all three pages

The quickest way to see everything working together is an end-to-end set: a bowtie, its decision trees and a tabletop exercise that belong to one scenario.

1. On the Bowtie page, open **File ▸ New from template…**.
2. Find a card marked **End-to-end set** and click **Start end-to-end →** on it. Some sets open the guided builder first so you can set hosting; its button then reads **Create bowtie and start scenario**.
3. A purple bar appears under the header, naming the scenario and linking **1 Bowtie → 2 Decision trees → 3 Tabletop**.
4. Click **2 Decision trees** to see the scenario's trees, then **3 Tabletop** to see its exercise, built for you.

![The end-to-end scenario bar](images/e2e-bar.png)
*In end-to-end mode, the purple bar names the scenario and links its three pages in order.*

To keep the whole scenario, use **Scenario ▾ ▸ Save scenario file…**, which saves all three parts in one `.scenario.json` file. See [End-to-end scenarios](End-to-end-scenarios).

## Where to go next

- **Building content?** [For risk profilers](For-risk-profilers) walks through the full path from a bowtie to an exercise package.
- **Reading content someone shared?** [For risk stakeholders](For-risk-stakeholders) shows how to open, read, filter and walk through it.
- **Keyboard user?** [Keyboard shortcuts](Keyboard-shortcuts).

**Related:** [Home](Home) · [Concepts and glossary](Concepts-and-glossary) · [Files and templates](Files-and-templates) · [Troubleshooting and FAQ](Troubleshooting-and-FAQ)
