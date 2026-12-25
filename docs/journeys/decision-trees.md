# Standalone decision tree journeys

The Decision trees page (`decision-tree.html`) in standalone mode: one file at a time, holding one or more trees that share an action library. How trees connect to a bowtie is in [linking.md](linking.md); the target model for what a tree is for is in the [index](README.md#decision-trees-the-target-model).

Back to [all journeys](README.md).

## D1 Create a tree from scratch

**Risk profiler · Works** · Tests: `dtree_basics`, `dtree_insert_sequence`

1. Start from the blank tree a new tab opens with, **File ▸ New blank file**, or **+ Tree** to add a blank tree to the open file.
2. Name the trigger (what was observed).
3. Select a step and use the panel's buttons: **+ Next action**, **+ Decision** (or **+ Yes / No**), **+ Answer**, **+ Answer → decision**, **+ Outcome**, **+ Parallel action**, **+ If not possible…** for a more drastic fallback. **Tab** adds a next step.
4. Reorder with **← Move** / **Move →** and **↑ Move** / **↓ Move**; delete an action and the steps after it join the step before.
5. Rate each action in the library (D11).

**Result:** a tree read left to right from trigger to outcomes, with drastic options behind questions or fallbacks.

## D2 Create a tree from a starter tree

**Risk profiler · Works** · Tests: `dtree_basics`, `blank_and_replace`, `custom_templates`, `barrier_starters`

1. **File ▸ New from starter tree…** and pick one of the starter trees: 31 that start from a threat or consequence (cybersecurity, electric utility and data platform, built from CISA, NIST and NERC guidance where it exists) and 15 barrier starter trees under **Barrier decisions**, each the decision to use one barrier. Your own starter trees show too, through **Connect templates folder…** or **Import template files…**.
2. By default it starts a new file with just that tree (X5). Tick **Add the tree to the open file** to add it as one more tree instead.

**Result:** a complete tree with rated, sourced actions, already linked to Bowtie library barriers.

## D3 Create a tree with a builder

**Risk profiler · Target** · Tests: none

**Today:** there is no guided builder for trees. The nearest paths are starter trees (D2) and AI (D4).

**Intended flow**, mirroring the bowtie builder (B3) and the target model:

1. **File ▸ Guided builder…** on the Decision trees page.
2. Pick what the tree starts from: a barrier (the main case), an escalation factor, a threat or a consequence, from the linked bowtie or the library.
3. Pick the decision it supports, for example "use this barrier?", and the criteria and approvals involved.
4. Pick building blocks: questions, actions from the library, fallbacks and outcomes.
5. **Create tree**.

**Result:** a tree started from the right bowtie item with its criteria in place.

## D4 Create a tree with AI

**Risk profiler · Works** · Tests: `ai_draft`, `ai_edition`

1. **File ▸ Draft a tree with AI…**, describe the situation and pick the bowtie side (prevention from a threat, mitigation from a consequence). With a bowtie linked, the prompt lists its threats or consequences (otherwise the library's) and the AI picks the one the tree starts from.
2. Copy the prompt to your AI, paste the whole answer back and click **Add tree**.

**Result:** a new tree in the open file; starter actions it names are reused from the library. Undo removes it. In the AI edition, **Ask Claude** does the same.

## D5 View and navigate a tree

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_basics`, `table_view_toggle`, `zoom_and_desc_toggle`

1. Pick the tree in the toolbar drop-down.
2. Switch to **View**; zoom, pan and **F** to fit.
3. Click a step to read its description, ratings and sources. Red badges mark irreversible steps and steps that destroy evidence.

**Result:** the tree read safely.

## D6 Filter a tree

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_basics`

1. In **View**, open **Filter actions**.
2. Show only actions with certain ratings (for example reversible, under 1 hour, approved by an incident lead) or linked to one bowtie barrier. Other actions are dimmed.

**Result:** the actions that fit the moment stand out.

## D7 Create or edit a tree in table view

**Risk profiler · Partly** · Tests: `dtree_table_scope`, `table_mode`

1. Switch to **Table** and **Edit**: one row per library action, sorted by phase and then least drastic first.
2. Change ratings, **+ Action** to add an action, **✕** to delete one.

**Result:** the action library edited as a register.

**Gap:** the table edits actions and their ratings, not the tree's steps, questions or order, so a tree cannot be built in table view.

## D8 View a tree in table view

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_table_scope`, `table_view_toggle`

1. Switch to **Table** and **View**. By default it shows the actions used in the tree picked in the toolbar; **Whole library** shows every action in the file.
2. Click a row to read the action's ratings and description.

**Result:** every action compared on the same scales.

## D9 View and export a tree presentation

**Risk profiler, Risk stakeholder · Target** · Tests: none

**Today:** there is no Present mode. A tree can be shared as SVG or PNG (D15), the action library as Excel, and a walk-through as a Markdown log (D10).

**Intended flow**, mirroring the bowtie presentation (B9):

1. Switch to **Present**: an overview of each tree, then pages for its decisions with their criteria and approvers, and its actions with ratings.
2. **Save as PDF…** or **Export PowerPoint**.

**Result:** a document a stakeholder can read and an approver can follow without the app.

## D10 Walk through a tree

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_basics`

1. Switch to **Walk through**. Each card shows the current question or action with its ratings and guidance.
2. Answer the question, or mark the action **Done** or **Not possible** (a fallback then takes over). Add a note on who decided and why.
3. **↶ Back one step** undoes the last choice; **Restart** starts again.
4. **Export log** saves the timestamped decision log as Markdown.

**Result:** a decision made step by step, with a record for the after-action review.

## D11 Manage the action library

**Risk profiler · Works** · Tests: `dtree_basics`, `dtree_table_scope`, `blank_actions`

1. Select an action step: its ratings (disruption 1 to 5, time to implement, reversibility, evidence impact, tip-off risk, approval level, effort, effectiveness, cost) and framework reference are in the panel.
2. Rate once: every tree that uses the action shows the same ratings. **Make a copy** splits a step off when it needs different ratings.
3. **Library action** picks the step's action: this file's actions first, then the built-in starter actions, which are copied in with their ratings when picked. **+ New library action** adds a blank one; search also finds starter actions to add (D14). A blank action left unused when its step picks another, or is deleted, is removed.

**Result:** one consistent set of rated actions across every tree in the file.

## D12 Work with several trees in one file

**Risk profiler · Works** · Tests: `dtree_basics`, `dtree_delete_and_stale`

1. **+ Tree**, a starter with **Add the tree to the open file**, or **Draft a tree with AI…** adds a tree.
2. Switch trees with the toolbar drop-down or the side panel's **Trees in this file**.
3. **File ▸ Delete this tree**, the **✕** on a row, or **Delete all trees** removes trees; the last one is replaced by a blank tree, and Undo brings them back.

**Result:** one file holding all the trees for a bowtie. Tabletop decision points that used a deleted tree show a warning until another is picked.

## D13 Save a tree as a starter template

**Risk profiler · Works** · Tests: `custom_templates`

1. **File ▸ Save tree as template…** saves the tree shown, with its actions.
2. Share it through a templates folder or **Import template files…**.

**Result:** a reusable starter tree listed with the built-in ones; its actions merge into a file's library by key.

## D14 Search trees and the library

**Risk profiler · Works** · Tests: `global_search`

1. **Search**, **Ctrl+K** or **/**.
2. Results are grouped: In this file, Starter library, Starter trees, then by type.
3. Pick a step to open its tree and flash it, an action to go to where it is used (or its Table row), a starter action to add it to the library, or a starter tree to open its card.

**Result:** any question, answer, outcome, note or action found across every tree.

## D15 Export images and the library

**Risk profiler · Works** · Tests: `svg_export_wellformed`, `table_excel`

1. In **Diagram**, **Export SVG** or **Export PNG**; pick a light, dark or print theme first.
2. In **Table**, **⤓ Export to Excel**, with long descriptions if wanted.

**Result:** pictures of the tree and an `.xlsx` of the action library.
