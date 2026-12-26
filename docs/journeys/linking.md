# Bowtie and decision tree linking journeys

How the Bowtie and Decision trees pages connect. Two links exist today: a tree **starts from** a bowtie threat or consequence, and a library action **supports** one or more bowtie barriers. Both links are followed from the Bowtie page into Decision trees, and the Bowtie page sees only the trees open on the Decision trees page in the same browser tab. Links use stable keys, so they survive saving and reopening.

L1 to L10 are today's links. L11 to L15 are the barrier-first model decided on Dec 24, 2026 (see the [index](README.md#decision-trees-the-target-model)), where a barrier is the main place a tree starts.

Back to [all journeys](README.md).

## L1 Create a linked tree for a bowtie threat or consequence

**Risk profiler · Partly** · Tests: `dtree_link`

1. On the Bowtie page, select a threat or consequence. The panel's **Decision trees** section lists the trees that start from it.
2. **Open in Decision trees →**.
3. If a starter tree starts from that item, the Decision trees page offers it: **Add the starter tree** (or it starts the file with it when the file is empty).
4. If none does, the page only says to use **+ Tree**. Then: **+ Tree**, link the bowtie (L2) and pick the threat or consequence in the tree panel.

**Result:** a tree that starts from the bowtie item.

**Gap:** with no matching starter tree, the tree is not created or linked for you; the profiler finishes it by hand on the other page. In the target model this is a secondary journey; L11 is the main one.

## L2 Link an existing tree to a bowtie item

**Risk profiler · Works** · Tests: `dtree_link`

1. On the Decision trees page, in **Edit** with nothing selected, the side panel shows **This tree**, **Bowtie link** and **Trees in this file**.
2. Under **Bowtie link**, choose **Use the bowtie open on the Bowtie page** or **Link a bowtie file…**.
3. Under **This tree**, pick the threat (prevention side) or consequence (mitigation side) the tree starts from.

**Result:** the tree is linked by key; the Bowtie page lists it on that item.

## L3 Link from a bowtie built from templates

**Risk profiler · Works** · Tests: `dtree_link`, `dtree_basics`

1. Build the bowtie from a template or the guided builder (B2, B3).
2. Start trees from starter trees (D2).

**Result:** the trees and their actions match the bowtie without linking a file, because starter trees and actions are linked to Bowtie library keys that templates use.

## L4 Link a bowtie built from scratch

**Risk profiler · Works** · Tests: `dtree_link`

1. Build the bowtie by hand (B1), with your own threats, consequences and barriers.
2. On the Decision trees page, link it (L2): its own items become pickable as roots and as barriers for actions (L5).

**Result:** trees linked to items that exist only in your bowtie.

## L5 Link a response action to a barrier

**Risk profiler · Works** · Tests: `dtree_link`

1. On the Decision trees page, select an action step.
2. **+ Link a barrier…** opens a picker: **This threat** (or consequence) shows the barriers on the tree's own row of the linked bowtie, **Linked bowtie** shows all of its barriers, **Library** lists the Bowtie library by category. Search narrows any of them.
3. Remove a link with its ×.

**Result:** the action lists the barriers it supports, in every tree that uses it.

## L6 From a barrier, see and open its response actions

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_link`

1. On the Bowtie page, select a barrier or escalation barrier. The panel's **Response actions (decision trees)** section lists the linked actions and the trees that use them.
2. **Open in Decision trees →** opens that page filtered to those actions, showing a tree that uses them, in View or Edit, whichever the Bowtie page was in.

**Result:** the response actions behind a barrier, one click away.

## L7 From a threat or consequence, see and open its trees

**Risk profiler, Risk stakeholder · Works** · Tests: `dtree_link`

1. On the Bowtie page, select a threat or consequence; the panel lists the trees that start from it.
2. **Open in Decision trees →** opens that tree, or says how many start there so you can pick one.

**Result:** the tree for a bowtie item, one click away.

## L8 Draft a tree with AI for a bowtie item

**Risk profiler · Partly** · Tests: `ai_draft`

1. On the Decision trees page, link the bowtie (L2).
2. **File ▸ Draft a tree with AI…**, pick the bowtie side and the incident type, and describe the situation. The prompt lists the linked bowtie's threats or consequences, and the AI picks the one the tree starts from.
3. Paste the AI's answer back and **Add tree**.

**Result:** a drafted tree already linked to the bowtie item.

**Gap:** this starts on the Decision trees page; the Bowtie page does not offer it from the selected item, and it cannot start from a barrier.

## L9 Keep links working when the bowtie changes

**Risk profiler · Works** · Tests: `dtree_link`, `tabletop_link`

1. Edit the bowtie: rename a threat, change a barrier, save the file.
2. On the Decision trees page, use the bowtie open on the Bowtie page again, or **Link a bowtie file…** with the updated file.

**Result:** links follow stable keys, so renamed items stay linked (older files get their keys restored). A barrier link that is no longer in the linked bowtie shows on its action as not found (or as in the Bowtie library only), and a root that is no longer in the bowtie or the library shows as not linked in the tree panel.

## L10 Go from a tree back to its bowtie item

**Risk profiler, Risk stakeholder · Works** · Tests: `test_barrier_tree_context`

1. On the Decision trees page, with a bowtie linked, use **Open in Bowtie ↗** in the tree panel's bowtie setting, the **↗** beside each linked barrier on an action, or **Open in Bowtie** on an action in View.
2. The Bowtie page opens with that box selected and in view, in View or Edit, whichever the Decision trees page was in. If the item is not in the bowtie open there, the page says so.

**Result:** links work both ways between a tree and its bowtie.

## Barrier-first trees (target model)

| Starts from | What the tree decides | Priority |
|---|---|---|
| Barrier | Whether to use the barrier: the criteria and choices, weighing disruption, effectiveness and consequence severity, with an approver when a person decides | Main |
| Escalation factor | The criteria for when the factor is triggered | Secondary |
| Threat | What makes the threat viable | Secondary |
| Consequence | What makes the consequence fully happen | Secondary |

A barrier's plain success or failure is not a decision tree: it is an outcome at most, and drawing it as a tree adds little; the tabletop's barrier settings cover it. Trees are for actual decision-making processes, mainly human ones, though a decision automated on set criteria also suits a tree. Whether to have the barrier at all is its implementation status.

## L11 Create a tree from a barrier

**Risk profiler · Partly** · Tests: `test_barrier_trees`, `barrier_starters`

1. On the Bowtie page, in Edit, select a barrier whose use involves a decision, made by a person or automated on criteria.
2. Use **+ New decision tree** in the panel's "Decision tree for this barrier" section, or right-click the barrier and choose **New decision tree**. If the barrier already has a tree, that tree opens instead.
3. If the library has a barrier starter tree for that barrier (category **Barrier decisions**), the Decision trees page opens with it, linked to the barrier. Otherwise it opens with a first draft, linked to the barrier (its **Starts from** is set to a barrier): a situation, the decision "Are the criteria for using it met?", the barrier's library action on Yes, and an outcome on each branch. Undo removes it.
4. Build the decision from there.

**Result:** the barrier has its decision tree, and the bowtie shows a tree mark on its box.

**Not yet:** the builder (D3) or AI.

## L12 Create a tree from an escalation factor

**Risk profiler · Target** · Tests: none

**Intended flow:** as L11, starting from an escalation factor, for the criteria that say when the factor is triggered and which escalation barrier to use.

**Result:** the escalation factor has a tree that says when it applies.

## L13 Open a barrier's tree from the bowtie

**Risk profiler, Risk stakeholder · Works** · Tests: `test_barrier_trees`

1. On the Bowtie page, a barrier with a tree shows a small tree mark on its box.
2. Select it, or right-click it, and choose **Open decision tree**. This works in View too, so a stakeholder can open it.

**Result:** from any barrier, the decision process for using it is one click away.

## L14 See a barrier tree in its bowtie context

**Risk profiler, Risk stakeholder · Works** · Tests: `test_barrier_tree_context`

1. On the Decision trees page, with a bowtie linked, the tree panel (in Edit and View) shows the barrier, its threat with likelihood or its consequence with severity, the worst consequence for a prevention-side tree, and the top event.
2. Walk through shows the same at the top, and the exported decision log starts with it.
3. **Open in Bowtie ↗** goes back to the barrier (L10).

**Result:** whoever is making the decision sees what is at stake.

## L15 Use a barrier tree in a tabletop

**Risk profiler · Works** · Tests: `tabletop_barrier_decisions`, `tree_criteria`

1. In the tabletop's **Scenario** step, a barrier on the threat path set to **let players decide** shows whether it has a decision tree and offers **+ Decision point**. In **Decision points**, **About a barrier** does the same for any barrier in the bowtie.
2. The barrier's tree (a tree that starts from it, matched by the barrier's key, or by the barrier itself for one typed into the bowtie) is linked, starting at its first decision, and the question ("Use … now?") and options are filled from it. The decision point shows the barrier's implementation status and how it plays.
3. The facilitator guide names the barrier, with its status and how it plays, the linked decision step's criteria, evidence needed and approver, and the tree excerpt. The participant handout has no decision points. Checks flag a barrier on the threat path, left for players to decide, that has a tree but no decision point about it, and a decision about a barrier that is no longer in the bowtie.

**Result:** the exercise tests the decision process that would really be used.

