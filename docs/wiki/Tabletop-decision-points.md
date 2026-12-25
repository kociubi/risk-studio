A decision point asks players a question at a set moment in the exercise, and ties it to the decision tree your organization would really use. This page covers step 4 of the Tabletop plan, **Decision points**, and decisions about using a barrier. It is for risk profilers designing the exercise; see [Tabletop planning an exercise](Tabletop-planning-an-exercise) for the other steps.

![Decision points step](images/tabletop-decision-points.png)
*The Decision points step: the linked trees at the top, then each decision point with its tree, targets and options.*

## Link the decision trees

The top of the step shows the exercise timeline drawing and a **Decision trees** card.

1. Choose **Use the trees open in Decision trees** to take the trees open on the Decision trees page in this browser tab, or **Link a decision trees file…** to pick a saved file.
2. If the new trees share no tree with the ones already linked, the page asks first (**Cancel** or **Replace**), because decision points would lose the links to their old trees. Undo brings the old trees back.
3. The card then lists the trees and says that a copy is kept in the exercise.

**Open in Decision trees** shows the linked trees on the Decision trees page, and **Unlink** removes them. A toast tells you if any tree has no key yet; open and save that file on the Decision trees page to give it one.

In end-to-end mode the exercise always uses the scenario's trees. The card shows **Open Decision trees** instead of the link buttons, and you edit the trees on that page.

## Add a decision point

1. In Edit, click **+ Decision point** under a module (here or in the Timeline step).
2. Set its time (such as T+1:20) and type the question to put to players.
3. Fill in the fields below, then the options.

Each decision point has:

- **About a barrier (optional)**: see [Decisions about a barrier](#decisions-about-a-barrier) below.
- **Authority (who decides)**: one of the roles from Setup.
- **Decision tree**: one of the linked trees. Trees that start from a barrier are marked "(barrier tree)". **Open tree ↗** opens that tree, at the step the decision point starts from, on the Decision trees page.
- **Start at**: **The whole tree**, or one of its trigger, decision or outcome steps.
- **Recovery targets that bear on it**: one tick box for each RTO, RPO and MTD set in Setup.
- **Other factors (cost, safety, legal, customer impact)** and a **Facilitator note**.
- **Options**, each with its text, the **Tree action** it stands for and the track it **Leads to** (see below).
- **Objectives it exercises**: tick the objectives from Setup.

A **Tree excerpt** under the options shows the tree from the starting step down, so you can read the options in context.

## Time left against recovery targets

When you tick a recovery target, a pill shows how much time is left on it at the decision point's time, measured from T+0. For example, with an RTO of 8h and a decision at T+1:20, the pill reads "MDMS service RTO 8h: 6h 40m left". The pill is green with two hours or more left, amber with less than two hours, and red once the target has passed ("passed … ago"). An RPO shows its value only.

## Options from tree actions

An option can name the tree action it stands for. Pick it in the **Tree action** column, which lists the tree's action steps with their time to implement. Picking an action fills an empty option text with the action's name. Under the option, the action's ratings show: disruption, time to implement and whether it is reversible.

If the action's time to implement is longer than the time left before a ticked RTO or MTD, the option shows a "may pass …" warning, and **Checks** in the side panel list it too.

- **+ Option** adds a blank option (up to 12).
- **Fill options from the tree** adds options from the tree: one for each answer of the first decision step from the starting step (for example "Yes: Isolate the MDMS"), each linked to its action where the answer leads to one. If there is no decision step, it adds up to six of the tree's actions. It adds to the options already there and skips any option with the same text, so clicking it again adds nothing new. Clear the options first if you want only the tree's.

## Branches from options

An option can lead to a branch track. First add a branch in the Timeline step that forks on this decision point (**Forks on** ▸ **A decision**). Then, in the option's **Leads to track** column, pick the track it plays. The facilitator guide prints which track each option leads to.

## How links to trees survive changes

Decision points link to a tree by its stable key, not by its name or position. When you link an updated trees file (or the trees change in end-to-end mode):

- a decision point keeps its tree as long as a tree with the same key is in the file
- its starting step is matched again by type, label and answer if the step's id changed
- options keep their tree action by the action's library key

If the tree is gone, the decision point keeps its question and options, and **Checks** says "links to a tree that is not in the linked trees" until you pick another tree. The trees are copied into the exercise, so the facilitator guide still prints the tree excerpts when the trees file isn't open.

## Decisions about a barrier

![Scenario step with + Decision point](images/tabletop-scenario.png)
*In Scenario, a barrier left for players to decide offers + Decision point.*

Some barriers aren't simply there or not: using them is a decision, such as calling in legal counsel, holding bills or approving a bulk meter command. On the Decision trees page, a tree can start from a barrier (**Starts from** ▸ **A barrier**) to document that decision (see [Barrier decision trees](Barrier-decision-trees)). A decision point about the barrier lets the exercise test that decision process.

### From the Scenario step

1. In **Scenario**, under **Barriers on the path**, set the barrier to **Let players decide**.
2. If a tree starts from that barrier, its row says "has a decision tree". In Edit it also offers **+ Decision point**.
3. Click **+ Decision point**. A decision point is added to module 1, about that barrier, with the question "Use *barrier* now?". When the barrier has a tree, the tree is linked and the options are filled from it, for example "Yes: *the barrier's action*" and "No: Do not use it now".
4. The page jumps to the new decision point. Set its time and who decides.

Once a decision point is about the barrier, the Scenario row shows a **Decision point … ↗** link to it instead of the button.

### From the Decision points step

The **About a barrier (optional)** field does the same for any barrier in the linked bowtie. Its list has two groups: **On the threat path** and **Elsewhere in the bowtie**. Picking a barrier:

- links the barrier's tree, unless the decision point already uses another barrier tree, and sets **Start at** to the tree's first decision step
- fills the question if it is empty
- fills the options from the tree if there are none yet

A barrier's tree is a tree that starts from that barrier. A barrier from the Bowtie library (templates, the guided builder or library picks) is matched by its library key, and a barrier you typed in yourself is matched by the barrier itself, so a tree you started from it on the Bowtie page is found too.

### What the decision point shows

Under the field, a line shows:

- the barrier's **implementation status** from the bowtie: Implemented, In progress, Planned, Not implemented, or "Implementation status not set"
- how it plays: "plays: Let players decide" (or Holds, Degraded, Fails) when it is on the threat path, or "not on the threat path"
- its decision tree's name, or "no decision tree starts from this barrier yet (start one on the Bowtie page)"

Implementation status says whether the organization has the barrier at all. How it plays says what happens to it in this exercise. For the full list of every barrier's status, export the **Barrier status list** (see [Tabletop outputs](Tabletop-outputs)).

### Criteria, evidence and approver

On the Decision trees page, a decision step can list its criteria, the evidence needed and its approver (see [Decision trees: building a tree](Decision-trees-building-a-tree)). The 15 barrier starter trees come with them.

When a decision point's **Start at** is a decision step that has them, the facilitator guide prints **Criteria**, **Evidence needed** and **Approver** with the decision point. **+ Decision point** and **About a barrier** set **Start at** to the tree's first decision step, so they print without any extra step. If you change **Start at** to **The whole tree**, they aren't printed. The participant handout doesn't include decision points, so it doesn't show them.

The facilitator guide also prints **About the barrier** with the barrier's name, its status and how it plays, for example "Bill hold (Implemented; plays: Let players decide)".

### Checks for barrier decisions

Two checks in the side panel are about barrier decisions:

- "… is left for players to decide and has a decision tree, but no decision point is about it." This appears for a barrier on the threat path set to **Let players decide** whose tree no decision point uses. Click it to go to Scenario and use **+ Decision point**.
- "Decision … is about a barrier that is no longer in the linked bowtie." This appears after you link a bowtie that no longer has that barrier. The **About a barrier** field says the same.

## Who this is for

Risk profilers build decision points. Risk stakeholders meet them as participants: in the session, the facilitator reads the question and options from the guide or shows them on the briefing deck, and players choose. The live run isn't recorded in the planner; use the **Evaluator sheet**'s decision log, or the Decision trees page's **Walk through**, to record what was decided (see [Decision trees: view and walk through](Decision-trees-view-and-walk-through)).

**Related:** [Tabletop planning an exercise](Tabletop-planning-an-exercise) · [Barrier decision trees](Barrier-decision-trees) · [Tabletop outputs](Tabletop-outputs) · [Linking pages by hand](Linking-pages-by-hand)
