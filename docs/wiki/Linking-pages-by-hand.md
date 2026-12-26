In standalone mode, each page keeps its own document, and you connect them yourself: a decision trees file links to a bowtie, and a tabletop exercise links to a bowtie and a trees file. This page shows every link you can make by hand, how to follow links between pages, and what is copied versus referenced. It is for risk profilers; stakeholders mostly follow the links (see [For risk stakeholders](For-risk-stakeholders)). If you'd rather have the pages linked for you, use [End-to-end scenarios](End-to-end-scenarios).

## How the links work

There are four kinds of link:

- A decision tree **starts from** a bowtie threat, consequence or barrier.
- A library action in a trees file **supports** one or more bowtie barriers.
- A tabletop exercise uses a **bowtie** (for its scenario) and a **trees file** (for its decision points).
- A tabletop decision point uses one **tree**, starting at one of its steps.

Links use stable keys rather than names, so they survive renaming, saving and reopening. Items that come from the Bowtie library (through templates, the guided builder or library picks) carry a library key; items you typed in yourself are linked by their id in the file.

"The bowtie open on the Bowtie page" and "the trees open in Decision trees" mean the documents those pages hold in this browser. With **Keep work in this tab only** on (the default), that means in this tab, so do the linking in one tab, or link the saved files instead.

## Link a bowtie to a trees file

On the Decision trees page:

1. Choose **Edit** and click an empty part of the diagram, so nothing is selected. The side panel shows **This tree**, **Bowtie link** and **Trees in this file**.
2. Under **Bowtie link**, choose **Use the bowtie open on the Bowtie page**, or **Link a bowtie file…** to pick a saved bowtie `.json` file. The section then says "Linked to *bowtie*: *n* threats, *m* consequences".
3. Under **This tree**, set **Starts from** to **A barrier**, **A threat (prevention)** or **A consequence (mitigation)**.
4. Pick the item in the list below it (**Bowtie barrier**, **Bowtie threat** or **Bowtie consequence**). The list shows the linked bowtie's items first, then a **Bowtie library** group.

The Bowtie page now lists the tree on that item. **Unlink** removes the bowtie link; links to Bowtie library items stay, so a tree built from starter trees still matches any bowtie built from templates.

Without a linked bowtie, threats, consequences and barriers come from the Bowtie library only. Link your own bowtie when it has items that aren't in the library.

### When the bowtie changes

After you edit the bowtie (rename a threat, change a barrier), link it again with **Use the bowtie open on the Bowtie page** or **Link a bowtie file…**. Links follow the keys, so renamed items stay linked. A barrier that is no longer in the linked bowtie shows on its action as not found, or as in the Bowtie library only. A root that is gone shows as "(not linked)" in the tree panel.

## Link a response action to a barrier

1. On the Decision trees page, in Edit, select an action step.
2. In the panel, under **Bowtie barriers this action supports**, click **+ Link a barrier…**.
3. Pick a scope: **This threat** (or **This consequence**), the barriers on the tree's own row of the linked bowtie; **Linked bowtie**, all its barriers; or **Library**, the Bowtie library by category.
4. Type in **Search barriers…** to narrow the list, and click a barrier to link it.

Each linked barrier is a chip. Its color shows whether it was found in the linked bowtie, is in the Bowtie library only, or wasn't found. **↗** on a found chip opens it on the Bowtie page, and **×** removes the link. The link belongs to the library action, so every tree that uses the action shows it.

## Open the trees from the Bowtie page

![Right-click menu on a barrier](images/bowtie-context-menu.png)
*Right-click a barrier for New decision tree or Open decision tree.*

On the Bowtie page, select a box and look at its panel. The Bowtie page reads the trees open on the Decision trees page in this browser.

**From a barrier or escalation barrier:**

- **Decision tree for this barrier** lists the trees that start from it. **Open decision tree →** opens it; this works in View too, so a stakeholder can open it. Without a tree, **+ New decision tree** (in Edit) starts one: the Decision trees page opens with the barrier's starter tree if there is one, or a first draft linked to the barrier. If the trees file has no bowtie linked yet, it links the bowtie open on the Bowtie page. See [Barrier decision trees](Barrier-decision-trees).
- **Response actions (decision trees)** lists the library actions linked to the barrier and the trees that use them. **Open in Decision trees →** opens that page in View, filtered to those actions, showing a tree that uses them.
- A barrier with a tree shows a small tree mark on its box. Right-click it for **Open decision tree** (in View, the menu also has **Show details** and **Edit**). In Edit, a barrier without a tree offers **New decision tree**.

**From a threat or consequence:**

- **Decision trees** lists the trees that start from it, and **Open in Decision trees →** opens the tree. If several start there, the page says how many so you can pick one in the tree list.
- If none does but a starter tree starts from that item, the Decision trees page asks **No tree for this bowtie item yet**: **Add the starter tree** or **Not now**. (In an empty file, the starter tree starts the file.)
- If no starter tree fits either, the page says to use **+ Tree** to start one; then link it as described above.

## Go back from a tree to the bowtie

![Barrier tree with its bowtie setting](images/dtree-barrier-tree.png)
*A barrier tree shows what the decision is about, with Open in Bowtie ↗.*

With a bowtie linked, the Decision trees page links back in three places:

- **Open in Bowtie ↗** in the tree panel's box that shows what the decision is about (the barrier or item, its threat or consequence, the top event)
- **↗** on each found barrier chip of an action, in Edit
- **Open in Bowtie:** with the action's barriers, in View

The Bowtie page opens with that box selected and in view. It uses the bowtie open there: if the item isn't in it, the page says "That item is not in the bowtie open here". Open the right bowtie first.

## Link a bowtie and trees to a tabletop exercise

On the Tabletop page:

1. In step 2, **Scenario**, choose **Use the bowtie open on the Bowtie page** or **Link a bowtie file…**. A bowtie about a different top event asks first (**Cancel** or **Replace**).
2. In step 4, **Decision points**, choose **Use the trees open in Decision trees** or **Link a decision trees file…**. Trees that share no tree with the ones linked now ask first (**Cancel** or **Replace**).
3. Give each decision point its tree and starting step. Decision points link a tree by its stable key and a step by its id, so linking an updated trees file later keeps them connected. A tree with no key yet is reported when you link; open and save its file on the Decision trees page to give it one.

Each page refuses the wrong kind of file with a note: a bowtie file is linked in step 2, a trees file in step 4. See [Tabletop decision points](Tabletop-decision-points) for barrier decisions.

## Open the exercise's bowtie or trees

**Open in Bowtie** (in Scenario) shows the exercise's bowtie on the Bowtie page:

- If the Bowtie page already has a bowtie with the same top event, it says so and leaves it.
- If its bowtie has no unsaved changes, the exercise's bowtie opens straight away.
- Otherwise it asks **Replace the open bowtie?**: **Cancel**, **Save first** (saves the open bowtie to a file, then replaces it) or **Replace**. Undo on the Bowtie page brings the old one back.

**Open tree ↗** on a decision point shows its tree, at its starting step, on the Decision trees page. **Open in Decision trees** (in Decision points) shows all the exercise's trees there. If the open trees file already has that tree, it is just shown. Otherwise the exercise's trees replace the open file, asking **Cancel**, **Save first** or **Replace** if it has unsaved changes. Either way the page opens in View or Edit, whichever the Tabletop page was in.

A very large bowtie or trees file can't be handed over this way; the page says to open its file on the other page instead.

## What is copied and what is referenced

| Link | What is stored | Where |
|---|---|---|
| Trees file to a bowtie | A trimmed copy: title, hazard, top event, threats with likelihood, consequences with severity, and their barriers, escalation barriers included | In the trees file |
| Tree to its starting item | The item's key or id, and the label shown on the tree | In the tree |
| Action to barriers | Each barrier's key or id and label | In the action, in the trees file |
| Exercise to a bowtie | A copy of the bowtie's threats, consequences and barriers with implementation status and escalation barriers, the hosting choices, and the whole bowtie file (to open it again with **Open in Bowtie**) | In the exercise |
| Exercise to trees | A copy of each tree (key, name, start, steps, action ratings, criteria and approvers), and the whole trees file (for **Open tree ↗**) | In the exercise |
| Decision point to tree | The tree's key, the starting step's id, and each option's action key | In the decision point |
| Bowtie page to trees | Nothing stored: it reads the trees open on the Decision trees page | Nowhere |

Because of the copies, a trees file shows what its decisions are about, and an exercise prints its package, even when the other files aren't open. The linking never changes the bowtie or trees files. If a source changes, link it again to refresh the copy.

## Keep the chain in three files

In standalone mode, the chain is three separate documents. Save each to its own file (Ctrl+S on each page): the bowtie `.json`, the decision trees `.json` and the `.tabletop.json`. To keep all three together as one file instead, use end-to-end mode and **Scenario ▾ ▸ Save scenario file…**.

**Related:** [End-to-end scenarios](End-to-end-scenarios) · [Barrier decision trees](Barrier-decision-trees) · [Decision trees: building a tree](Decision-trees-building-a-tree) · [Tabletop decision points](Tabletop-decision-points) · [Files and templates](Files-and-templates)
