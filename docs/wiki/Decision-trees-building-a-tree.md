The Decision trees page (`decision-tree.html`) is where a risk profiler draws how a decision is actually made: what was observed, the questions that are asked, the measures that can be taken and where each path ends. This page covers building and editing a tree in **Diagram** and **Edit**. Reading a tree, filtering it and walking through it are in [Decision trees: view and walk through](Decision-trees-view-and-walk-through).

![A decision tree in Edit mode with the side panel open](images/dtree-edit.png)
*A decision tree in Edit, with a step selected and its settings in the side panel.*

## The toolbar

The header runs along the top of the page. From left to right:

| Control | What it does |
|---|---|
| **Bowtie / Decision trees / Tabletop** | Moves between the three pages. On most screens the middle label reads **Trees**. |
| Mode button (round) | **Standalone** (gray) or **End-to-end** (purple). See [End-to-end scenarios](End-to-end-scenarios). |
| **Diagram / Table / Walk through** | The tree, the action library as a table ([Action library and ratings](Action-library-and-ratings)), and stepping through a tree ([View and Walk through](Decision-trees-view-and-walk-through)). |
| **View / Edit** | View is read-only; Edit lets you change things. Moving to another page keeps the one you are using. |
| Tree drop-down | The tree shown. A file can hold several trees. |
| **+ Tree** | Adds a blank tree to the file (Edit only). |
| **File ▾** | New blank file, **Delete this tree**, **New from starter tree…**, Open, Save As, **Save tree as template…**, **Draft a tree with AI…**, **Auto-save every 5 minutes**, Settings, **Keep work in this tab only**, Clear data and About. In View, the items that change the file are hidden. |
| Disk button | Saves to a file (**Ctrl+S**). An orange dot means unsaved changes. See [Files and templates](Files-and-templates). |
| **↶ Undo** / **↷ Redo** | Step back and forward through changes (Edit only). |
| **−**, zoom percentage, **+**, **Fit** | Zoom the tree and fit it to the screen (**F**). Hidden in Table. |
| **Export SVG** / **Export PNG** | Save a picture of the tree shown. Hidden in Table. |
| **Search** (magnifier) | Searches every tree in the file, the action library, the starter actions and the starter trees (**Ctrl+K** or **/**). |
| **? Help** | Help for the area you are in (**?**), with tabs for every area. |
| **Panel ⟩** | Hides the side panel; it then reads **⟨ Panel**. The `\` key does the same, and the page remembers your choice. |

On narrower screens **Undo**, **Redo**, **Search** and **Help** show only their icons; hover over a button for its full name. In end-to-end mode a purple scenario bar appears under the header.

## The side panel

The panel on the right changes with what is selected:

- **No step selected (Edit):** **Decision tree** counts (decisions, action steps, library actions, trees in the file), then the sections **This tree** (name, **Starts from**, what it starts from, RTO and MTD, owner, description), **Bowtie link**, **Trees in this file** (switch, add, duplicate or delete trees, and the file title), **Show** (what each box shows, the theme) and **How to read the boxes**, then tips.
- **A step selected (Edit):** what the step is, buttons to add the next steps, duplicate or delete, then its fields. A decision has **Criteria and approval**; an action has **Action details** with its library ratings. See [Add steps](#add-steps).
- **View:** **Filter actions** at the top, then the tree's summary or the selected step's details. See [View and Walk through](Decision-trees-view-and-walk-through).
- **Table:** the selected library action's fields, or a summary of the library.

Sections open and close with a click, and stay as you left them.

## What a decision tree shows

A tree is read from left to right, starting at the trigger. Each kind of step has its own colour and shape:

- **Trigger** (blue): what was observed or reported. Every tree has exactly one, at the far left.
- **Decision** (amber, six-sided): a question. Each answer leads to its own branch, labelled on the arrow.
- **Action** (white): a measure to take. The coloured strip on its left shows how drastic it is (its disruption rating), the caption above the name shows its phase, and small badges show time to implement, reversibility, who must approve it and whether it loses evidence. Irreversible steps and steps that destroy evidence get red badges.
- **Outcome** (green, rounded): an end state, or a hand-off to the next phase or another tree.

Arrows show how one step leads to the next. A plain arrow means "then" or an answer. A dashed amber arrow means **if not possible**: a more drastic or slower fallback that replaces the step before it, after which the tree carries on from that step's next step. An arrow labelled "in parallel" starts a branch that runs at the same time as the next steps.

The layout is automatic. You never place boxes by hand: the page lines up each column and centres a step on the steps that follow it, so the tree stays tidy as it grows.

## One tree per threat, consequence or barrier

Each tree starts from one bowtie item, set under **Starts from** in the tree panel:

- **A barrier**: the tree records the decision to *use* that barrier. This is the main starting point. See [Barrier decision trees](Barrier-decision-trees).
- **A threat (prevention)**: a prevention-side tree, for what to do while a threat is in play, before the top event.
- **A consequence (mitigation)**: a mitigation-side tree, for what to do once a consequence is under way.

Usually one tree starts from each item. If several do, links from the Bowtie page say how many and let you pick one in the tree list.

## Start a tree

There are several ways to get a tree on screen:

- In standalone mode, a new browser tab opens the page with one blank tree, whose trigger reads "What happened?". In end-to-end mode the scenario's trees are built for you (see [End-to-end scenarios](End-to-end-scenarios)).
- **+ Tree** in the toolbar adds a blank tree to the open file.
- **File ▸ New blank file** starts a new file with one blank tree. If the open file has changes that are not saved to a file, you are asked first (**Cancel**, **Save first** or **Replace**).
- **File ▸ New from starter tree…** starts from one of 46 ready-made trees. See [Starter trees](Starter-trees).
- On the Bowtie page, **+ New decision tree** on a barrier starts a barrier tree. See [Barrier decision trees](Barrier-decision-trees).
- **File ▸ Draft a tree with AI…** asks an AI chat tool for a draft (below).

These commands, like all editing, show only in **Edit**. In **View** the page hides them.

## Set up the tree

Click an empty part of the diagram so that nothing is selected. The side panel then shows the tree's own settings in the **This tree** section:

1. **Tree name**: the name in the toolbar drop-down and on exports.
2. **Starts from**: **A barrier**, **A threat (prevention)** or **A consequence (mitigation)**. Changing it clears the item picked below.
3. **Incident type**: **Cyber** or **Operational outage**.
4. The item the tree starts from: **Bowtie barrier**, **Bowtie threat** or **Bowtie consequence**, depending on **Starts from**. The list shows the linked bowtie's items first, then the Bowtie library. **— not linked —** leaves it open.
5. **Label shown on this tree**: the wording of the item as this tree shows it.
6. **RTO** and **MTD**: the recovery time objective and maximum tolerable downtime of the affected service (NIST SP 800-34). Compare them with each action's time to implement.
7. **Owner** and a description. Descriptions use Markdown; the **Edit** / **Preview** switch above the box shows the formatted text.

Then select the trigger and type what was observed in **What happened**.

The panel's stats line counts the tree's decisions and action steps, the file's library actions and the trees in the file.

## Add steps

Select a box and use the buttons at the top of the panel. Which buttons appear depends on the kind of box.

On a trigger or an action:

- **+ Next action** inserts an action right after the selected box. The steps that came next move along after the new one.
- **+ Decision** inserts a question right after the selected box. The steps that came next become its first answer (labelled "Yes" unless they already had an answer).
- **+ Outcome** adds an end state after the selected box.

On an action only:

- **+ If not possible…** adds a fallback: a more drastic or slower option to use when this step can't be done.
- **+ Parallel action** starts a branch after the selected box that runs at the same time as the next steps.

On a decision:

- **+ Answer** adds an answer leading to a new action. Type the answer's wording in the **Answer** field.
- **+ Yes / No** adds two answers at once, Yes and No, each leading to a new action.
- **+ Answer → decision** adds an answer that leads straight to another question.

Every step after the trigger has a **Reached by** field. For a step after a decision it is **Answer** or **If not possible**. For a step after a trigger or action it is **Then**, **If not possible** or **In parallel**. You can change it to turn an ordinary step into a fallback or a parallel branch.

An action step also has **Time box for this step (e.g. re-assess after 30 min)**. The time box shows in italics under the box on the diagram.

## Add criteria, evidence and an approver to a decision

A decision step can say what the decision is based on and who makes it. Select the decision and open **Criteria and approval** in the panel:

- **Criteria (one per line)**: the conditions the decision weighs.
- **Evidence needed**: what has to be known or shown before deciding.
- **Approver**: who approves, using the same levels as an action's approval: **Responder**, **Incident lead**, **IT or OT manager**, **Executive** or **Executive plus legal or regulator**. Choose **None (automated on the criteria, or no approval needed)** when a system decides on the criteria, or nobody has to sign off.

On the diagram the decision box then shows the approver and how many criteria there are, for example "Approver: IR lead" and "3 criteria". **Walk through** lists the criteria as tick boxes, shows the evidence needed, asks who approved and records it all in the decision log. A tabletop decision point linked to that step shows them too (see [Tabletop decision points](Tabletop-decision-points)).

![The Criteria and approval section of a decision step](images/dtree-step-criteria.png)
*A decision step's criteria, evidence needed and approver.*

## Pick the action a step uses

Action steps don't hold their own ratings. Each one points to an action in the file's shared action library, so an action rated once looks the same in every tree that uses it.

1. Select the action step.
2. In **Library action**, pick an action. The list shows this file's actions first, then the built-in starter actions. Picking a starter action copies it, with its ratings and bowtie barrier links, into this file's library.
3. Or click **+ New library action** to make a blank one, and fill in **Action details** below.
4. **Make a copy** splits this step off onto its own copy of the action, when it needs different ratings.

A new action step starts with a blank library action called "New action". If the step then picks another action, gets a new one, or is deleted, a blank action that nothing else uses is removed (Undo brings it back), so the library doesn't fill with leftovers. An action with any detail filled in, or one another step uses, is never removed. An action step with no action shows a red dashed border.

The ratings themselves, and linking an action to bowtie barriers, are covered in [Action library and ratings](Action-library-and-ratings).

## Move, copy and delete steps

Select a step and use the second row of buttons:

- **← Move** and **Move →** swap an action with the step before or after it in a sequence. Each keeps its own fallbacks.
- **↑ Move** and **↓ Move** reorder branches that start from the same box.
- **Duplicate** copies the step and everything after it.
- **Delete** removes the step. Deleting an action keeps the steps after it: they join the step before. Deleting a decision removes its answers too.

The trigger can't be moved or deleted.

## Edit text in place

Double-click a box to edit its text right on the diagram (or select it and press **Enter**). Press **Enter** to keep the change or **Esc** to cancel. For an action, this renames the library action, so the new name shows everywhere it is used.

## Use the right-click menu

Right-click a step (long press on a touch screen, or **Shift+F10** for the selected step) for a quick menu. For an action it offers its **Disruption**, **Approval level**, **Phase**, **Time to implement** and **Reversibility**. Every step offers the add buttons that fit it, the move commands, **Duplicate**, **Delete** and **Edit text**. The menu works in **Edit** only.

## Keyboard

In **Edit** with a step selected:

- **Tab** adds a next step (an answer on a decision)
- **Enter** or **F2** edits the text
- **Del** or **Backspace** deletes the step
- **Esc** deselects
- **F** fits the tree to the screen, **+** and **−** zoom

Anywhere on the page: **Ctrl+Z** undo, **Ctrl+Shift+Z** or **Ctrl+Y** redo, **Ctrl+S** save, **Ctrl+Shift+S** save as, **\\** show or hide the panel, **?** help, **Ctrl+K** or **/** search. The full list is in [Keyboard shortcuts](Keyboard-shortcuts).

## Undo and redo

**↶ Undo** and **↷ Redo** in the toolbar (or **Ctrl+Z** and **Ctrl+Shift+Z**) step back and forward through your changes, up to 200 steps. Undo covers adding and deleting steps, trees and actions, changing ratings, adding a starter tree and starting a barrier tree. The history lasts while the page is open.

## Keep several trees in one file

A file can hold many trees that share one action library, for example all the trees for one bowtie.

- Add a tree with **+ Tree**, **+ Blank tree** in the panel, a starter tree with **Add the tree to the open file** ticked, or **File ▸ Draft a tree with AI…**.
- Switch trees with the drop-down in the toolbar, or click a row in the panel's **Trees in this file** section. Each row says whether the tree is a Barrier, Prevention or Mitigation tree.
- **Duplicate** in that section copies the tree shown, named "(copy)".
- Delete a tree with **File ▸ Delete this tree**, **Delete tree** in the panel or the **✕** on its row. **Delete all trees** (shown when there is more than one) clears the list after asking. The last tree is always replaced by a blank one, and Undo brings deleted trees back.
- **File title** at the bottom of the section names the whole file.

Tabletop decision points that used a deleted tree keep their question and show a warning until another tree is picked.

## Link a bowtie

Trees can pick threats, consequences and barriers from the Bowtie library without any link, so they match any bowtie built from its templates. To pick from your own diagram, including items you added yourself, link it in the panel's **Bowtie link** section (with nothing selected):

- **Use the bowtie open on the Bowtie page** takes the bowtie open in this browser.
- **Link a bowtie file…** reads a saved bowtie `.json` file.
- **Unlink** removes the link. Links to library items stay.

The tree file keeps a trimmed copy of the linked bowtie, so the link still works after saving and reopening. The bowtie file itself is never changed. Once a bowtie is linked, the tree panel also shows what the decision is about (see [Barrier decision trees](Barrier-decision-trees#see-what-the-decision-is-about)).

In end-to-end mode the trees always use the scenario's bowtie, and this section says so instead of offering the buttons. See [End-to-end scenarios](End-to-end-scenarios). Linking in more detail is in [Linking pages by hand](Linking-pages-by-hand).

## Change how the diagram looks

The panel's **Show** section (also in **File ▸ Settings…**) has:

- **Theme**: Light, Dark or Print (mono). Exports use the theme shown.
- **Attribute badges on actions (time, reversibility, approval)**
- **Description summaries**: a short summary of each description under the box's name.
- **Key at the bottom**: the disruption colours and arrow types under the tree.

**How to read the boxes** explains the colours. Use the toolbar's **−**, **+** and **Fit** to zoom, drag the background to pan and use the mouse wheel to zoom. **Export SVG** and **Export PNG** save a picture of the tree shown.

## Draft a tree with AI

**File ▸ Draft a tree with AI…** writes a prompt from your description for Copilot, ChatGPT, Gemini, Claude or any other chat AI. Pick the **Bowtie side** and **Incident type**, click **Create prompt**, copy it into your AI, paste its whole answer back and click **Add tree**. The prompt gives the AI the threats or consequences to choose from (the linked bowtie's, or the Bowtie library's), and starter actions it names are reused from the library. The page never contacts the AI itself, and Undo removes the tree. AI drafts start from a threat or consequence, not from a barrier. More in [Draft with AI and the AI edition](Draft-with-AI-and-the-AI-edition).

## Save your work

Save with the disk button next to **File** or **Ctrl+S**. Your work is kept in this browser tab as you edit, so save to a file before you close the tab. See [Files and templates](Files-and-templates) and [Settings, storage and your data](Settings-storage-and-your-data).

**Related:** [Barrier decision trees](Barrier-decision-trees) · [Action library and ratings](Action-library-and-ratings) · [Starter trees](Starter-trees) · [Decision trees: view and walk through](Decision-trees-view-and-walk-through) · [Keyboard shortcuts](Keyboard-shortcuts)
