**View** and **Walk through** are the reading side of the Decision trees page. View shows a tree read-only, with filters to find the actions that fit the moment. Walk through steps through a tree one question or action at a time and keeps a timestamped decision log. Both are for risk stakeholders (business and IT users, responders) as much as for the risk profilers who build the trees, and Walk through is a natural fit for tabletop facilitators.

## Open a trees file someone shared

1. Open the Decision trees page (`decision-tree.html`) in Chrome or Edge. The **Bowtie / Decision trees / Tabletop** switch at the top left moves between the pages.
2. Click **File ▸ Open…** and pick the trees `.json` file.
3. The page opens the file in **View** and says "Opened … in View. Choose Edit to change it." If you were in **Table**, it stays in Table, read-only.
4. Pick the tree you want in the toolbar drop-down. A file can hold many trees.

Opening a scenario file in end-to-end mode sets every page to View the same way. Nothing changes until you choose **Edit**. See [For risk stakeholders](For-risk-stakeholders).

## Find your way around View

The toolbar has two switches: the area (**Diagram**, **Table** or **Walk through**) and, for Diagram and Table, **View** or **Edit**. In View, editing commands such as **+ Tree**, **↶ Undo** and **File ▸ New from starter tree…** are hidden, so you can click around safely.

- **Zoom and pan**: use **−**, **+** and **Fit** in the toolbar, the mouse wheel to zoom, and drag the background to move around. **F** fits the tree to the screen, and the **+** and **−** keys zoom.
- **Side panel**: **Panel ⟩** or **\\** shows or hides it.
- **Select a box**: click it to read its details in the panel. **Esc** deselects.
- **Export**: **Export SVG** and **Export PNG** save a picture of the tree shown, in View too.

With nothing selected, the panel shows the tree's name, badges for its side (Starts from a barrier, Prevention side or Mitigation side), its incident type and its RTO and MTD, what the decision is about (with a bowtie linked, see below), the description and **How to read the boxes**.

## Read a tree from left to right

1. Start at the blue trigger on the left: what was observed.
2. At each amber question, pick the answer that fits and follow its arrow.
3. Follow the arrows through the white actions to a green outcome.

Prefer the mildest action that works. Drastic options sit behind questions that justify them, or behind dashed amber **if not possible** arrows: a fallback used only when the step before it can't be done, after which the tree carries on from that step's next step.

On each action, the coloured strip on the left shows how drastic it is (green for None through red for Severe), the caption shows its phase, and badges show time to implement, reversibility and who must approve it. Red badges mark irreversible steps and steps that destroy evidence: check who must approve them before you start. A decision shows its approver and how many criteria it has, for example "Approver: Executive" and "3 criteria". The key at the bottom of the tree repeats the colours and arrow types.

## Read a step's details

Click a box. The panel shows:

- **For an action**: its badges (disruption, phase, time, reversibility, approval, and "Destroys volatile evidence" when it does), then a table of category, evidence impact, tip-off risk, effort, effectiveness, cost, owner, reference, bowtie barriers, barrier notes and time box, then its description. With a bowtie linked, **Open in Bowtie** lists the barriers it supports as links to the Bowtie page.
- **For any step**: for a step reached by an answer or a fallback, how you got there (the answer to which question, or "if … is not possible"), and a **Next** list of the steps that follow. Click one to move to it.
- **For a question, trigger or outcome**: its description.

In View the panel shows a decision's description but not its criteria list. To read the criteria, use **Walk through**, which lists them at that step.

## See what the decision is about

With a bowtie linked, the panel shows the tree's bowtie setting: the barrier the tree starts from (or its threat or consequence), the threat's likelihood or the consequence's severity, the worst consequence for a prevention-side tree, and the top event. **Open in Bowtie ↗** opens the Bowtie page with that item selected. More in [Barrier decision trees](Barrier-decision-trees#see-what-the-decision-is-about).

## Filter actions

Filters help you find, for example, the reversible actions that take under an hour, without reading every box.

1. In **Diagram** and **View**, open **Filter actions** at the top of the panel.
2. Click chips to choose what to show. The groups are **Disruption**, **Time to implement**, **Reversibility**, **Approval level**, **Evidence impact**, **Phase** and, when the tree's actions are linked to bowtie barriers, **Bowtie barrier**.
3. Type in **Search actions** to match an action's name, description, owner, reference or barriers.
4. Actions that don't match are dimmed. A line under the filters says how many action steps match, for example "4 of 12 action steps match. Others are dimmed."
5. **Clear filters** shows everything again.

Within one group, a chip adds to the choice: an action matches if it has any of the chosen values. Across groups, an action must match every group you used. Each chip is one exact value, so to show reversible actions under 1 hour:

- Under **Reversibility**, click **Instant (toggle back)** (and **Reversible with effort** if undoing with some effort is acceptable).
- Under **Time to implement**, click **Under 15 min** and **Under 1 h**.
- To also limit who can approve, under **Approval level** click each level that can, for example **Responder** and **Incident lead**.

Only action steps are dimmed. Questions and outcomes stay visible, so you can still follow the paths.

## Open from the Bowtie page

On the Bowtie page, select a barrier and click **Open in Decision trees →** in the **Response actions (decision trees)** section. The Decision trees page opens filtered to the actions linked to that barrier, on a tree that uses them, in View or Edit, whichever the Bowtie page was in. For a threat or consequence, the same button opens the tree that starts from it. For a barrier that has its own tree, **Open decision tree →** opens that tree. The links back to the bowtie (**Open in Bowtie ↗**) work the same way, so reading in View stays in View. See [Barrier decision trees](Barrier-decision-trees).

## Walk through a tree

Use Walk through during a live incident or a tabletop exercise, to follow the agreed steps and keep a record.

![Walk through with the current step and the decision log](images/dtree-walkthrough.png)
*Walk through: the current step on the left, the decision log on the right.*

1. Pick the tree in the toolbar drop-down and click **Walk through**. It works from View or Edit.
2. The bar at the top shows the tree's name and, with a bowtie linked, what the decision is about.
3. The card shows the current step: its kind and phase, its name, its ratings and its guidance. On the trigger, click **Start: next step**.
4. At a question, click the answer that fits. The buttons are the tree's answers.
5. At an action, click **Done: next step** when it is done. When parallel branches follow, there is one **Done:** button per branch. If the action can't be done and the tree has a fallback, click **Not possible: …** to move to it.
6. At an outcome, click **Finish**. The card then reads "End of the tree".

Before each choice, you can type in **Note for the log (optional): who decided, what you saw**. The note goes into the log with that step.

## Tick criteria and record the approver

At a decision step that has criteria, evidence needed or an approver:

1. Tick each criterion that is met, under **Criteria**.
2. Read **Evidence needed**.
3. If the step has an approver, type the name of the person who approved in **Approved by (…)**, where the brackets show the level, for example **Approved by (Incident lead)**.
4. Click the answer.

The log records how many criteria were met and which were not, and who approved at which level ("not recorded" when the name is left empty).

## Go back, restart or leave

- **↶ Back one step** undoes the last choice, including its log entry.
- **Restart** starts again from the trigger with an empty log.
- **← Back to tree** or **Esc** leaves Walk through. The log is not kept when you leave, so export it first.

## Export the decision log

The **Decision log** on the right lists every choice as you make it, with the time (hours and minutes), the step, the choice, the criteria met, the approver and your note.

Click **Export log** to save it as a Markdown file named after the tree, ending in `-log.md`. The file starts with the tree's name and its bowtie setting, then the start time, then one numbered line per step with the full timestamp, the step and the choice, followed by any criteria, approver and note. Open it in any text editor, or paste it into the after-action review.

## For tabletop facilitators

A tabletop decision point can link to a tree and the step it starts from. In the Tabletop planner, **Open tree ↗** on a decision point shows that tree on this page in View, at that step, and **Open in Decision trees** opens all the exercise's trees. If the open trees file already has the tree, it is just shown; otherwise the exercise's trees replace the open file, after asking if it has unsaved changes. During the exercise you can walk through the tree with the players and export the log for the hot wash. See [Tabletop decision points](Tabletop-decision-points).

Opening **Walk through** straight from the bowtie or the tabletop isn't available: open the tree, then click **Walk through**.

**Related:** [For risk stakeholders](For-risk-stakeholders) · [Decision trees: building a tree](Decision-trees-building-a-tree) · [Barrier decision trees](Barrier-decision-trees) · [Tabletop decision points](Tabletop-decision-points) · [Action library and ratings](Action-library-and-ratings)
