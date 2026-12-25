# End-to-end journeys

In end-to-end mode (the purple mode button), a bowtie, its decision trees and its tabletop exercise belong to one **scenario**, and every page shows that scenario. The Bowtie page is the entry point. A purple bar under the header names the scenario and links the pages in order: **1 Bowtie → 2 Decision trees → 3 Tabletop**. Flow diagrams for these journeys are in [USER-JOURNEYS.md](../USER-JOURNEYS.md) sections 5 and 6.

E9 covers chaining the pages by hand in standalone mode, and E10 and E11 cover the wider risk lifecycle.

Back to [all journeys](README.md).

## E1 Start from an end-to-end set

**Risk profiler · Works** · Tests: `e2e_set_start`, `e2e_sets`, `e2e_mode`

1. On the Bowtie page, **File ▸ New from template…** and pick a card marked **End-to-end set**, then **Start end-to-end →**. (A set card on the Tabletop page's starter exercises does the same.)
   A set whose template has systems to host opens the guided builder titled **Guided builder: new scenario**, which says a new scenario starts (and, from standalone, that end-to-end mode turns on); **Create bowtie and start scenario** starts it.
2. **1 Bowtie:** the set's bowtie.
3. **2 Decision trees:** on first visit, the set's trees, linked to the bowtie, opening on the first one.
4. **3 Tabletop:** on first visit, the set's ready-made exercise, tailored to where the bowtie says systems are hosted.

**Result:** a complete scenario across the three pages in a few clicks.

Each set also gets a barrier starter tree for each barrier in its bowtie that has one (1 to 7 per set), linked to that barrier, after the set's own trees.

## E2 Start a new scenario from any bowtie

**Risk profiler · Works** · Tests: `e2e_mode`, `e2e_new_blank`

1. On the Bowtie page in end-to-end mode, **Scenario ▾ ▸ New scenario…**, **File ▸ New blank scenario**, a template, the guided builder, or open a bowtie file.
2. Go to **2 Decision trees**: on first visit, the starter trees whose root is a threat or consequence in the bowtie are added, then a barrier starter tree for each barrier in it that has one (or one empty tree for a blank scenario).
3. Go to **3 Tabletop**: on first visit, a draft exercise is built with objectives, roles, modules, draft injects along the threat path, decision points from the trees and return-to-operations gates.

**Result:** a scenario built from your own bowtie, with drafts to refine on each page.

## E3 Turn end-to-end on with work already open

**Risk profiler · Works** · Tests: `e2e_mode`, `e2e_fresh_start`

1. With a standalone bowtie open, click the mode button and **Turn on end-to-end**.
2. The bowtie becomes the first scenario, with its trees and exercise when they are about the same bowtie. The page reloads and the purple bar shows the scenario.

**Result:** existing standalone work brought into one scenario. In a fresh browser, the blank bowtie on screen becomes the first scenario.

## E4 Switch, rename and delete scenarios

**Risk profiler · Works** · Tests: `e2e_mode`, `e2e_menus_clickable`

1. Switch scenarios with the list in the purple bar; every page follows, including other open tabs.
2. **Scenario ▾ ▸ Rename…** or **Delete this scenario…**.

**Result:** several scenarios kept side by side in the browser.

## E5 Save and reopen a whole scenario

**Risk profiler, Risk stakeholder · Works** · Tests: `e2e_mode`, `e2e_security`

1. **Scenario ▾ ▸ Save scenario file…** writes one `.scenario.json` with all three documents.
2. On another computer or for a colleague, **Scenario ▾ ▸ Open scenario file…**.

**Result:** the whole scenario kept or shared as one file. Each page's own File menu still saves just that page's document.

## E6 Bring in a bowtie about a different top event

**Risk profiler · Works** · Tests: `e2e_mode`

1. In end-to-end mode, open a template or file whose top event differs from the scenario's.
2. Choose **Start a new scenario** (the old one is kept) or **Replace this scenario's bowtie** (its trees and tabletop follow the new bowtie).

**Result:** no scenario mixes two unrelated bowties.

## E7 Change the bowtie and see what follows

**Risk profiler · Works** · Tests: `e2e_mode`

1. Edit the scenario's bowtie: add a threat, change a barrier, rename a consequence.
2. Open **2 Decision trees**: the trees always link the scenario's bowtie.
3. Open **3 Tabletop**: the exercise follows the bowtie and trees; the threat path, barrier play states and decision point links are kept by key.

**Result:** the three documents stay in step. Exactly what the exercise picks up from each kind of change is to be confirmed in the checking phase.

## E8 Go back to standalone

**Risk profiler · Works** · Tests: `e2e_mode`

1. **Scenario ▾ ▸ Switch to standalone mode**.
2. Each page shows its standalone document, where you left it. Scenarios stay in the browser for next time.

**Result:** switching modes never deletes anything.

## E9 Chain the pages by hand in standalone

**Risk profiler · Works** · Tests: `dtree_link`, `tabletop_link`, `tabletop_handoff`

1. Build the bowtie (B1 to B4).
2. On Decision trees, link it (L2) and add trees (D1, D2), linking actions to barriers (L5).
3. On Tabletop, **Use the bowtie open on the Bowtie page** (T6) and **Use the trees open in Decision trees** (T8).
4. Save each document to its own file.

**Result:** the same chain as end-to-end mode, kept as three separate files. See [USER-JOURNEYS.md](../USER-JOURNEYS.md) section 3.

## E10 Assess, plan, exercise, improve

**Risk profiler · Partly** · Tests: covered in parts by the journeys above

1. Assess the risk in a bowtie.
2. Plan the decisions in trees, starting from barriers in the target model (L11).
3. Test them in a tabletop exercise (T1 to T14).
4. Rate the exercise and write the improvement plan.
5. Update the bowtie and trees from what the exercise showed.

**Result:** a loop that improves the risk picture after each exercise.

**Gap:** the loop stops at step 4; nothing carries results back (T18).

## E11 Respond to a real incident

**Risk profiler, Risk stakeholder · Partly** · Tests: `dtree_basics`

1. Open the scenario (or the trees file) and go to **2 Decision trees**.
2. Pick the tree that fits and **Walk through** it, recording choices, notes and who decided.
3. **Export log** and review it against the bowtie afterwards.

**Result:** the incident handled with the agreed decision steps, and a log for the review.

**Gap:** the log is a separate Markdown file; it is not kept with the scenario or tied to the bowtie's barriers.
