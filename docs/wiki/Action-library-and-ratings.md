Every decision trees file has one shared action library. Each action step in a tree points to an action in that library, and the action carries the ratings: how disruptive it is, how long it takes, whether it can be undone and who must approve it. This page lists every rating scale exactly as the app labels it, and shows how to manage the library in the panel and in **Table** mode. It is mainly for risk profilers; stakeholders reading the library will find the scales useful too.

## How the shared library works

- **Rate once.** An action is rated in one place. Every tree in the file that uses it shows the same ratings, badges and description.
- **Changes apply everywhere.** When you select an action step, the panel says "Used in 3 places. Changes below apply to all of them." or "Used only here."
- **Split when needed.** **Make a copy** in the step's panel gives this step its own copy of the action (named "(copy)"), so you can rate it differently.
- **Starter actions.** The page has 130 built-in starter actions, each rated and sourced from published guidance and linked to Bowtie library barriers. A starter action joins your file's library the first time a tree uses it.

Ratings are filters, not a score. The page doesn't rank actions or add the ratings up; responders filter by them and read the tree from the least drastic option to the most.

## Rate an action

1. In **Diagram** and **Edit**, select an action step.
2. Open **Action details** in the panel.
3. Set the name, phase, category and ratings described below.

You can also set **Disruption**, **Approval level**, **Phase**, **Time to implement** and **Reversibility** from the right-click menu on the step, or rate many actions at once in **Table** mode.

## The rating scales

Every scale starts unset ("Unknown" or "Not set") until you pick a value.

**Disruption (how drastic)**: how much the action disrupts the business. It colours the strip on the left of the action's box.

| Value | Meaning |
|---|---|
| Unknown | Not rated yet |
| 1 None | No noticeable effect on the business |
| 2 Minor | One team or system affected |
| 3 Moderate | A business process degraded |
| 4 Major | A critical service down |
| 5 Severe | Organization-wide or customer-facing outage |

**Time to implement**: how long the action takes to put in place. Compare it with the tree's RTO and MTD.

- Unknown · Under 15 min · Under 1 h · Under 4 h · Under 1 day · Over 1 day

**Reversibility**: whether the action can be undone.

- Unknown · Instant (toggle back) · Reversible with effort · Irreversible (shows as a red badge)

**Evidence impact**: what the action does to forensic evidence.

- Unknown · None · Some loss · Destroys volatile evidence (shows as a red "Loses evidence" badge)

**Adversary tip-off risk**: how likely the action is to alert an attacker.

- Unknown or n/a · Low · Medium · High

**Approval level**: who may authorize the action. The same levels are used for a decision step's approver.

- Not set · Responder · Incident lead · IT or OT manager · Executive · Executive plus legal or regulator

**Effort**: how many people it takes.

- Not set · S (one person) · M (a team) · L (several teams or outside help)

**Effectiveness**: how fully the action does its job.

- Unknown · Full · Partial

**Cost**

- Not set · Low · Medium · High

Reversibility, evidence impact and tip-off risk come from CISA's containment trade-offs. The approval levels follow NIST SP 800-61r3, where leadership may hold the authority for high-impact actions such as shutting down critical services. Time to implement is set against the recovery time objective and maximum tolerable downtime of NIST SP 800-34.

## Phase, category and other fields

- **Phase**: Investigate, Notify, Contain, Eradicate or Recover. It shows in colour in the caption above the action's name, and the Table sorts by it.
- **Category**: Network, Identity, Email, Endpoint, Application, Data and backups, Physical and field, or Communications.
- **Owner**: who carries the action out.
- **Framework reference (e.g. RS.MI-01 · CIP-008)**: a free-text reference to a framework control or standard, such as a NIST CSF 2.0 ID.
- **Barrier notes**: free text about barriers, kept alongside the real barrier links.
- A Markdown description, with the **Edit** / **Preview** switch.

## Link an action to bowtie barriers

Each action lists the bowtie barriers it supports, under **Bowtie barriers this action supports**. Starter actions come already linked to Bowtie library barriers, so they match any bowtie built from the Bowtie templates.

1. Select the action step (or the action's row in **Table**, **Edit**).
2. Click **+ Link a barrier…**. A picker opens with up to three tabs:
   - **This threat** (or **This consequence**): only the barriers on this tree's row of the linked bowtie.
   - **Linked bowtie**: every barrier in the linked bowtie, escalation barriers included.
   - **Library**: the Bowtie library, with a category list (Cybersecurity, Electric Utility - AMI and other, Electric Utility - Grid Modernization, Enterprise Data Platform, Hosting & cloud).
3. Type in **Search barriers…** to narrow the list, and click a barrier to add it. A barrier already linked shows a tick.
4. Remove a link with the **×** on its chip.

The first two tabs appear only when a bowtie is linked (see [Decision trees: building a tree](Decision-trees-building-a-tree#link-a-bowtie)). A link's chip shows whether the barrier is in the linked bowtie, only in the Bowtie library, or not found, and a barrier in the linked bowtie has a **↗** that opens it on the Bowtie page. On the Bowtie page, selecting a barrier lists the actions linked to it under **Response actions (decision trees)**, and **Open in Decision trees →** opens this page in **View**, filtered to them.

## Pick an action for a step

The **Library action** list in an action step's panel picks which library action the step uses.

1. Select an action step in **Edit**.
2. Open **Library action**. It has two groups:
   - **In this file**: the actions already in this file's library, with a count.
   - **Starter actions (copied into this file when picked)**: the built-in starter actions this file doesn't have yet.
3. Pick an action. A starter action is copied into this file's library with its ratings and barrier links, and the page says "Added … to this file's action library". A starter action already in the file is listed only once, under **In this file**.
4. To make a new one instead, click **+ New library action**.

Search (**Ctrl+K** or **/**) also finds starter actions: choosing one from the **Starter library** group adds it to the file's library.

Every new action step starts with a blank library action called "New action", and **+ Yes / No** makes two. When a step picks another action, gets a new one, or is deleted (or its decision or tree is deleted), a blank action that nothing else uses is removed. Undo brings it back. Blank leftovers in older files are hidden from the picker. An action with any detail filled in, or one another step uses, is never removed.

## Edit the library in Table mode

**Table** shows the library as a register, one row per action, so you can rate every action on the same scales side by side.

![The action library in Table mode](images/dtree-table.png)
*Table mode: one row per library action, rated on the same scales.*

1. Click **Table** in the toolbar, then **Edit**.
2. Choose what the table shows:
   - **Actions in "…"**: only the actions used in the tree picked in the toolbar drop-down (the default). Pick another tree there to switch.
   - **Whole library**: every action in the file, including ones no tree uses yet.
3. Change names and text in place, and ratings from each cell's list.
4. Click **+ Action** to add a row. New actions go into the shared library, and the table switches to **Whole library** to show it. Use the action in a tree from the Diagram.
5. Click **✕** at the end of a row to delete an action. Steps that used it are left without an action. Undo restores it.
6. Click a row to see all its fields in the panel, including the description and barrier links.

The columns are Action, Phase, Category, Disruption, Time, Reversibility, Evidence, Tip-off, Approval, Effort, Effectiveness, Cost, Owner, Reference, Bowtie barriers, Barrier notes and Used (how many steps use the action). Rows are sorted by phase, then least drastic first. Barrier links are edited in the panel, not in the cell.

The table edits actions and their ratings, not a tree's steps, questions or order, so a tree can't be built in Table mode.

## Read the library in Table View

In **Table** and **View**, the table is read-only text. Click a row to read the action's ratings, the trees it is used in, its barriers, reference, owner and formatted description in the side panel. This suits a stakeholder comparing measures, or a reviewer checking that the ratings are consistent.

## Export to Excel

1. In **Table**, pick **Actions in "…"** or **Whole library**.
2. Tick **with long descriptions** to add each action's full description as a last column.
3. Click **⤓ Export to Excel**.

The page downloads an `.xlsx` workbook named after the file, ending in `-actions.xlsx`, with one sheet called "Action library". Its top rows give the file title, what is showing (the tree's actions or the whole library) and the number of actions, then the same columns as the table. In the workbook the first column, the action's name, is headed "Action description". The workbook is built in the browser, and cell text is never written as a formula. It works in **View** and **Edit**.

## Ratings are a default

A barrier tree reuses the library action's ratings, so "Restore data from offline backups in priority order" has the same disruption and approval level in every tree. That is a default, not a rule. A complex decision can rate its parts differently: use **Make a copy** on the step and change the copy's ratings, or rate a separate action for that part of the flow.

**Related:** [Decision trees: building a tree](Decision-trees-building-a-tree) · [Starter trees](Starter-trees) · [Decision trees: view and walk through](Decision-trees-view-and-walk-through) · [Barrier decision trees](Barrier-decision-trees)
