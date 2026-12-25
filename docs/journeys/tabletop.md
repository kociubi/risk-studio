# Tabletop journeys

The Tabletop page (`tabletop.html`) plans a tabletop exercise for a cyber incident or a business continuity event from a bowtie and its decision trees. It works in three areas: **Plan** (seven steps listed in the side panel), **Table** (the Master Scenario Events List, MSEL) and **Present** (the exercise package). A risk profiler designs the exercise as a way to test mitigations; risk stakeholders take part (see [stakeholder.md](stakeholder.md)). In end-to-end mode the exercise is built for you from the scenario (see [end-to-end.md](end-to-end.md)).

Back to [all journeys](README.md).

## T1 Plan an exercise from a blank start

**Risk profiler · Works** · Tests: `tabletop_basics`, `blank_and_replace`

1. Start from the blank exercise a new tab opens with, or **File ▸ New blank exercise**.
2. Work through the seven steps in the side panel: **Setup** (T5), **Scenario** (T6), **Timeline** (T7, T9), **Decision points** (T8), **Return to operations** (T10), **Evaluation** (T11) and **Outputs** (T14).
3. Each step gets a tick when it has the minimum it needs (T12).

**Result:** a complete exercise plan, saved as a `.tabletop.json` file (X3).

## T2 Start from a starter exercise

**Risk profiler · Works** · Tests: `tabletop_basics`, `e2e_sets`

1. **File ▸ New from starter exercise…**
2. Pick the MDMS baseline (an attacker takes over the MDMS and sends remote disconnects, first by hand, then in bulk), or a card for one of the 23 end-to-end sets. A set card starts that scenario on the Bowtie page in end-to-end mode (E1).

**Result:** a complete example exercise with its bowtie and trees. Recovery target values are placeholders for your business impact analysis.

## T3 Draft an exercise with AI

**Risk profiler · Works** · Tests: `tabletop_ai`, `ai_edition`

1. Link the bowtie and trees first (T6, T8): the prompt carries the bowtie's threat path and the trees' actions.
2. **File ▸ Draft an exercise with AI…**, describe the exercise, **Create prompt** and **Copy prompt** to your AI.
3. Paste the whole answer back and **Build exercise**.

**Result:** a drafted plan that replaces the current one and keeps the linked bowtie and trees. Undo brings back what you had. In the AI edition, **Ask Claude** does the same.

## T4 Change an exercise with AI

**Risk profiler · Works** · Tests: `tabletop_ai`

1. **File ▸ Draft an exercise with AI…** and tick **Change the exercise open now**.
2. Describe the change, copy the prompt, paste the answer back.

**Result:** the plan changed as asked; Undo brings the old one back.

## T5 Set up objectives, roles and recovery targets

**Risk profiler · Works** · Tests: `tabletop_basics`

1. In **Setup**, write the objectives and tag each with a NIST CSF function.
2. Set scope, roles, ground rules, the agenda and the classification label printed on every output.
3. Set the recovery targets: RTO (time to restore), RPO (data you can afford to lose) and MTD (when the outage itself causes serious harm), as durations such as 30m, 4h or 3d from T+0.

**Result:** the frame the rest of the exercise is measured against.

## T6 Link a bowtie and choose the threat path

**Risk profiler · Works** · Tests: `tabletop_link`, `tabletop_handoff`

1. In **Scenario**, **Use the bowtie open on the Bowtie page** or link a saved bowtie file. A bowtie about a different top event asks first.
2. Tick the threats and consequences to play.
3. Set each barrier on the path to **holds**, **degraded**, **fails** or **let players decide**. A barrier left for players to decide offers **+ Decision point** (L15).
4. Write the narrative and the facilitator-only ground truth.

**Result:** the scenario the exercise plays, copied into the exercise so it prints without the bowtie file.

## T7 Build the timeline from the threat path

**Risk profiler · Works** · Tests: `tabletop_basics`, `tabletop_drawings`

1. In **Scenario**, **Draft injects from the path** writes a first set of injects to reword.
2. In **Timeline**, arrange modules of injects with an exercise time (T+0:20, or D2 T+3:00 for day 2), delivery and player text, expected actions and discussion questions.
3. The drawing shows every item on one clock with a dashed line at each RTO and MTD; **Path view** shows the threat path.

**Result:** a timed sequence of injects.

## T8 Add decision points from trees

**Risk profiler · Works** · Tests: `tabletop_link`, `tabletop_open_tree`, `tabletop_barrier_decisions`

1. In **Decision points**, **Use the trees open in Decision trees** (it asks before swapping in different trees).
2. Give each decision point its tree and starting step, the recovery targets that bear on it (with the time left at that moment) and its options.
3. An option can name the tree action it stands for; it warns when that action's time to implement would pass a target.
4. A decision point can be **about a barrier**; when a tree starts from that barrier, it is linked and fills the question and options (L15).

**Result:** decisions in the exercise that follow the organization's real decision trees.

## T9 Add branches

**Risk profiler · Works** · Tests: `tabletop_basics`

1. In **Timeline**, add a branch track.
2. Make it fork on a decision option, or when a recovery target passes ("if HES is not restored by its MTD, play the escalation track").

**Result:** an exercise that plays differently depending on what players decide or how long recovery takes.

## T10 Plan return to operations

**Risk profiler · Works** · Tests: `tabletop_basics`

1. In **Return to operations**, add stages with steps: owner, prerequisite, how you know it worked, rollback.
2. Add a gate between stages: entry criteria, who approves, what happens if it fails.
3. Build the re-enable ladder: functions switched off during containment come back one rung at a time.

**Result:** a recovery runbook the exercise walks through.

## T11 Set up evaluation

**Risk profiler · Works** · Tests: `tabletop_basics`

1. In **Evaluation**, write what "performed" looks like for each objective and where the evidence comes from.
2. Set timing milestones and when the after-action report and improvement plan are due.

**Result:** criteria the evaluator sheet and after-action report are built from.

## T12 Check the plan is ready

**Risk profiler · Works** · Tests: `tabletop_basics`

1. Look at the step ticks in the side panel.
2. Read **Checks**: each says what to fix; click one to go there.

**Result:** a plan with nothing missing before the outputs go out.

## T13 View and edit the MSEL

**Risk profiler, Risk stakeholder · Works** · Tests: `tabletop_basics`

1. Switch to **Table**: one row per inject, decision point and branch, sorted by module and time.
2. In **Edit**, change times, titles, delivery, player text and expected actions (options, audience and links are edited in Plan).
3. **⤓ Export to Excel**.

**Result:** the MSEL as a table and an `.xlsx` file.

## T14 Preview and export the package

**Risk profiler · Works** · Tests: `tabletop_basics`, `tabletop_security`

1. Switch to **Present** and preview each output.
2. Export: facilitator guide (Word: everything, including ground truth and tree excerpts), participant handout (Word), evaluator sheet and after-action report and improvement plan (Word, HSEEP style), briefing deck (PowerPoint, one slide per inject and decision point) and the MSEL (Excel). **Guide (Word)** and **Deck (PowerPoint)** are also in the toolbar.

**Result:** the exercise package. Facilitator-only text never reaches the handout or deck.

## T15 Jump to the exercise's bowtie or trees

**Risk profiler, Risk stakeholder · Works** · Tests: `tabletop_handoff`, `tabletop_open_tree`

1. **Open in Bowtie** shows the exercise's bowtie on the Bowtie page (it asks before replacing a different bowtie with unsaved changes).
2. **Open tree ↗** on a decision point opens its tree at the starting step; **Open in Decision trees** opens all the exercise's trees (asking before replacing a different trees file with unsaved changes).

**Result:** the source material for any part of the exercise, one click away.

## T16 Re-link an updated bowtie or trees file

**Risk profiler · Works** · Tests: `tabletop_link`, `dtree_delete_and_stale`

1. After the bowtie or trees change, link them again in **Scenario** or **Decision points**.
2. Decision points stay connected through stable keys; a tree that no longer exists shows a warning until another is picked.

**Result:** the exercise kept in step with its sources without rebuilding it.

## T17 Run the exercise live

**Risk profiler, Risk stakeholder · Target** · Tests: none

**Today:** the planner plans the exercise; running it comes later. The facilitator runs it from the exported guide and deck, and the tree page's Walk through (D10) is not connected to the exercise.

**Intended flow:**

1. Start the exercise from **Present** or a new **Run** area.
2. Step through modules and injects on the exercise clock; at each decision point, walk through its tree (or the version embedded in the exercise) and record what players chose, who approved and why.
3. Branches follow the choices and the clock.

**Result:** a record of the exercise as it happened, ready for the after-action report.

## T18 Feed results back

**Risk profiler · Target** · Tests: none

**Today:** the evaluator sheet and after-action report are filled in by hand in Word, and nothing goes back to the bowtie or trees.

**Intended flow:**

1. After the exercise, record ratings per objective (P, PwC, N, N/O) and improvement items.
2. Turn improvement items into bowtie changes (a barrier's status, effectiveness or owner) and tree changes (criteria, approvers).

**Result:** the risk picture improves after each exercise.

## T19 Export a barrier implementation status list

**Risk profiler, Risk stakeholder · Works** · Tests: `barrier_status_export`

1. Link the exercise's bowtie (T6) and, if you like, pick the threat path and how each barrier plays.
2. In **Present**, choose **Barrier status list**: **Preview**, or **Export Word**.
3. The document lists every barrier in the bowtie, by threat and by consequence, escalation barriers included, with its implementation status (implemented, in progress, planned, not implemented, or not set), whether it is on the threat path and, if so, how it plays. A summary counts each status.

**Result:** an informational list the facilitator and players can see before deciding how each barrier plays, separate from the other outputs. It may later become part of the after-action report.
