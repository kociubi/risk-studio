A barrier decision tree records how the decision to *use* one bowtie barrier is made: the situation that calls for it, the criteria, the choices and, when a person decides, who approves. This is the main way Risk Studio expects trees to be used. This page explains the idea, how to start a tree from a barrier on the Bowtie page, and how the two pages stay connected.

## The barrier-first model in plain words

A bowtie shows the barriers that stand between threats, the top event and consequences. Many barriers don't act on their own. Someone has to decide to activate the crisis communications plan, call in the incident response retainer or hold a batch of bills, and that decision follows criteria and often needs an approval. A barrier tree writes that decision down.

- **One kind of tree.** A tree documents an actual decision-making process. Mostly that is a human decision, such as an approval based on criteria. A decision that a system makes automatically on set criteria suits a tree too: it just has no approver.
- **A barrier is the main starting point.** The tree is about whether to use the barrier now, weighing how disruptive it is, how well it works and how severe the consequence is.
- **Consequence severity matters more than likelihood**, because the tree is deciding whether to act.
- **Threats and consequences are secondary starting points.** Trees that start from them, like most [starter trees](Starter-trees), work as incident playbooks. They stay.
- **Barrier type doesn't decide whether you need a tree.** A Hardware or Software / automation barrier can still have a decision behind its use, made by a person or automated on criteria. Procedural means procedure only. There is no separate setting for who decides.

A barrier tree belongs to its threat or consequence through the barrier: it sits on that bowtie row, so it always knows what is at stake.

## What is not a decision tree

Two things about a barrier are deliberately left out of trees:

- **Whether you have the barrier at all.** That is the barrier's implementation status on the Bowtie page, not a decision tree. The tree panel says so under **Bowtie barrier**.
- **Whether the barrier simply works or fails.** A plain success or failure is an outcome at most, and drawing it as a tree adds little. In a tabletop exercise, the barrier settings (holds, degraded, fails, players decide) cover it. See [Tabletop: planning an exercise](Tabletop-planning-an-exercise).

## Start a tree from a barrier

This is for risk profilers, on the Bowtie page in **Edit**.

1. Select a barrier (or an escalation barrier) whose use involves a decision.
2. In the panel's **Decision tree for this barrier** section, click **+ New decision tree**. Or right-click the barrier and choose **New decision tree**.
3. The Decision trees page opens in **Edit** with a tree for that barrier, linked to it. Its **Starts from** is set to **A barrier**.
4. Build the decision from there (below). **↶ Undo** removes the new tree if you didn't want it.

If the barrier already has a tree in the open trees file, that tree opens instead of a new one. In standalone mode, if the trees file has no bowtie linked yet, the bowtie open on the Bowtie page is linked for you, so the new tree shows its bowtie setting straight away. If the trees file held only an empty blank tree, the new tree replaces it.

![Right-click menu on a barrier on the Bowtie page](images/bowtie-context-menu.png)
*Right-click a barrier on the Bowtie page for New decision tree, or Open decision tree when it has one.*

## What the first draft contains

When the library has no starter tree for that barrier, the page builds a first draft for you:

- The tree is named "Use: " and the barrier's name.
- The trigger reads "Situation that may call for: " and the barrier's name.
- A decision asks "Are the criteria for using it met?".
- On **Yes**, an action step uses the barrier's library action: an action in the file already linked to that barrier, or else a new action named after the barrier and linked to it. It leads to the outcome "Barrier in use: monitor it and report".
- On **No**, the outcome reads "Do not use it now: keep monitoring and check the criteria again".

The draft's decision has no criteria or approver yet. Fill them in next.

## When there is a starter tree for the barrier

The **Barrier decisions** category has 15 starter trees, each the decision to use one barrier, such as **Activate crisis communications**, **Breach notification decision** or **Approve a bulk meter command**. When the barrier you start from has one, the page opens with that starter tree instead of the plain draft, linked to your barrier. Its first decision already has criteria, evidence needed and an approver. The full list is in [Starter trees](Starter-trees#barrier-decisions).

You can also add a barrier starter tree yourself with **File ▸ New from starter tree…**, category **Barrier decisions**, and then pick your bowtie's barrier under **Bowtie barrier**.

Barrier starter trees reuse the built-in starter actions, so an action such as "Prepare and approve a holding statement" has the same ratings in every tree that uses it. A complex decision can still rate its own parts differently: action ratings are a default, not one to one (see [Action library and ratings](Action-library-and-ratings#ratings-are-a-default)).

## Build out the decision

Edit the barrier tree like any other tree (see [Decision trees: building a tree](Decision-trees-building-a-tree)). For a barrier decision, the parts that matter most are:

1. Select the decision and open **Criteria and approval**. List the **Criteria (one per line)** and the **Evidence needed**.
2. Pick the **Approver**. Leave it at **None (automated on the criteria, or no approval needed)** when a system makes the decision on the criteria.
3. Add the choices as answers, with the action to take on each and an outcome at the end. Use **+ If not possible…** for a slower or more drastic fallback.
4. Rate the barrier's action in the library: disruption, time to implement, reversibility, approval level and so on.

## Make an existing tree a barrier tree

1. In **Edit**, with nothing selected, find **This tree** in the panel.
2. Set **Starts from** to **A barrier**.
3. Pick the barrier under **Bowtie barrier**. With a bowtie linked, its barriers are listed by threat or consequence first ("Threat: …", "Consequence: …"), then the whole Bowtie library. Picking a barrier from the linked bowtie also sets the tree's side.

The tree list in **Trees in this file** then marks the tree as Barrier.

## See which barriers have a tree

On the Bowtie page, a barrier that has a decision tree shows a small tree mark at the bottom right of its box ("Has a decision tree" on hover). The mark shows in **Edit** and **View**.

To open the tree from the bowtie:

1. Select the barrier. The panel's **Decision tree for this barrier** section lists its trees.
2. Click **Open decision tree →**, or right-click the barrier and choose **Open decision tree**.

This works in **View** too, so a risk stakeholder reading the bowtie can open the decision process behind any barrier. The tree opens in **View**. The Bowtie page reads the trees file open on the Decision trees page in this browser, so the mark appears once the tree exists there.

## See what the decision is about

With a bowtie linked, a tree shows its bowtie setting, so whoever makes the decision sees what is at stake:

- **Barrier**: the barrier the tree starts from.
- **On the threat** with its likelihood, or **On the consequence** with its severity.
- **Worst consequence** with its severity, for a prevention-side tree.
- **Top event**.

A tree that starts from a threat or consequence shows that item with its rating, plus the worst consequence and top event the same way. This box appears in the tree panel in **Edit** and **View**, at the top of **Walk through**, and at the start of the exported decision log. Without a linked bowtie it shows only the item the tree starts from.

![A barrier tree showing what the decision is about](images/dtree-barrier-tree.png)
*The tree panel shows the barrier, its threat or consequence, the worst consequence and the top event, with Open in Bowtie ↗.*

## Go back to the bowtie

Three links take you from a tree to its bowtie item on the Bowtie page:

- **Open in Bowtie ↗** in the tree's bowtie setting box (shown when the item is in the linked bowtie).
- The **↗** beside each linked barrier on an action, in the action's panel.
- **Open in Bowtie** on an action in **View**, which lists the action's barriers as links.

Each opens `index.html#select=` with the item's id or library key. The Bowtie page selects that box and scrolls it into view. If the bowtie open there doesn't have it, the page says "That item is not in the bowtie open here".

## Barrier trees in end-to-end scenarios

In end-to-end mode, the first visit to **2 Decision trees** builds the scenario's trees: the set's own trees (or the starter trees whose threat or consequence is in the bowtie), then a barrier starter tree for each barrier in the bowtie that has one, linked to that barrier. Scenarios started from an end-to-end set get between 1 and 7 barrier trees this way. See [End-to-end scenarios](End-to-end-scenarios).

## Use a barrier tree in a tabletop

In the Tabletop planner's **Scenario** step, a barrier on the threat path left for players to decide offers **+ Decision point**, and in **Decision points** the **About a barrier** field links any decision point to a barrier. When a tree starts from that barrier, it is linked and fills the question and options, and the facilitator guide shows the decision step's criteria, evidence needed and approver. See [Tabletop decision points](Tabletop-decision-points).

## What isn't built yet

- Trees can't yet start from an escalation factor (for the criteria that say when a factor is triggered).
- **File ▸ Draft a tree with AI…** can't start a tree from a barrier, and there is no guided builder for trees.
- Opening **Walk through** straight from the bowtie or the tabletop is on hold.

**Related:** [Decision trees: building a tree](Decision-trees-building-a-tree) · [Starter trees](Starter-trees) · [Concepts and glossary](Concepts-and-glossary) · [Tabletop decision points](Tabletop-decision-points) · [Linking pages by hand](Linking-pages-by-hand)
