The Tabletop page turns your plan into an exercise package: Word documents, a PowerPoint deck and an Excel MSEL, each for a different audience. This page says what each output contains, who it is for, and how to preview and export it. The facilitator (a risk profiler) exports the package; risk stakeholders get the handout and see the deck as participants.

## Preview and export

![Present outputs](images/tabletop-present.png)
*The Present area: each output with Preview and Export buttons, and the preview below.*

1. Click **Present** in the header (or go to the last Plan step, **Outputs**, which shows the same list).
2. Each output has a short description, **Preview** and an export button: **Export Word**, **Export PowerPoint** or **Export Excel**.
3. **Preview** shows the output below the list. The briefing deck previews as a grid of slides, the MSEL as a table, the rest as documents.
4. The export button downloads the file. Its name starts with the exercise title, for example `mdms-compromise-unauthorized-remote-disconnects-facilitator-guide.docx`.

Two shortcuts in the header export directly from any area: **Guide (Word)** for the facilitator guide and **Deck (PowerPoint)** for the briefing deck.

Previews and exports work in **View** as well as **Edit**, so someone who opens a shared `.tabletop.json` file can export the package without changing the plan.

Every output prints the **Classification label** from Setup (for example TLP:AMBER): in the header of each Word page, in the footer of each slide, and in the top row of the Excel sheet. Word files have page numbers in the footer and can be saved as PDF from Word.

## What stays facilitator-only

Some parts of the plan are for the facilitator only and never go into the participant handout or the briefing deck:

- the **Ground truth** (what is really going on)
- each inject's **Expected actions** and **Facilitator note**
- decision point notes, tree excerpts, tree actions and their ratings, and which track each option leads to
- the injects themselves, ahead of time (the handout has none)

The facilitator guide has all of these. The MSEL has injects and expected actions, so treat it as exercise staff material too.

## Facilitator guide (Word)

**For:** the facilitator, and controllers or the simulation cell who deliver injects.

It is the whole exercise in one document:

- title, type, date and location, purpose, objectives with their CSF function, scope, participants and roles, ground rules and agenda
- **Scenario**: the scenario starter players hear, the ground truth (marked facilitator only), the threat path from the bowtie (bowtie, top event, threats and consequences played) and a table of each barrier on the path and how it plays
- the recovery targets
- one section per module: a summary table of its items in time order, then each item in full
  - **injects**: delivery, audience, objectives, what players are told, expected actions and the facilitator note
  - **decision points**: who decides, the barrier it is about (with its implementation status and how it plays), recovery targets with the time left, other factors, the linked decision step's criteria, evidence needed and approver, an options table with each option's tree action and ratings and the track it leads to, the tree excerpt, and the facilitator note
  - **branches**: what the branch forks on, and each track's injects
  - the module's discussion questions
- an appendix with the return-to-operations runbook: stages, steps, gates with tick boxes for their criteria, re-enable ladders, heightened monitoring, customer steps and exit criteria

The criteria, evidence and approver appear when the decision point starts at a decision step that has them (see [Tabletop decision points](Tabletop-decision-points)).

## Participant handout (Word)

**For:** players, before or at the start of the exercise.

It has the purpose, objectives, participants and roles, ground rules, agenda, the scenario starter, and a short "How the exercise works" section (injects come in modules, decisions have no single right answer, evaluators take notes for the after-action report). It has no injects, no decision points and nothing marked facilitator only.

## Briefing deck (PowerPoint)

**For:** showing to the room during the exercise.

A 16:9 deck with editable text, in this order:

- a title slide, then **Objectives**, **Ground rules**, **Agenda** and **Scenario** (the scenario starter)
- for each module, a section slide, then one slide per inject (its title, what players are told, and who it is for) and one per decision point (the question, the options, who decides and the recovery targets with time left), then a **Discussion** slide with the module's questions
- for a branch, one slide for each inject in each track; show the track that is played and skip the others
- one slide per return-to-operations gate with its criteria and "Does every criterion hold? Who approves moving on?"
- a **Hot wash** slide with four closing questions

Each slide's footer has the classification label, the exercise title and the slide number. Nothing marked facilitator only is on a slide.

## Evaluator sheet (Word)

**For:** evaluators, during the exercise.

An HSEEP-style form prefilled from the plan, with blanks and tick boxes to fill in by hand:

- the date, evaluator name, track observed and start and end time
- the rating scale: P (performed), PwC (performed with challenges), N (not performed), N/O (not observed)
- **Objective ratings**: each objective with what "performed" looks like, a box per rating and space for evidence
- **Timing milestones**: each milestone with its target time and space for when it was reached
- **Decision log**: each decision point, plus three blank rows, with who decided, the decision and its basis, and whether it was documented or deferred
- **Return-to-operations gates**: each gate's criteria, whether it held, and notes
- **Strengths, gaps and parking lot**

## After-action report and improvement plan (Word)

**For:** the exercise planner and sponsor, after the exercise.

An HSEEP-style template prefilled from the plan. It says when the report and the improvement plan are due (the days set in Evaluation) and has:

- **Exercise overview**: name, date, type, sponsor, scope, the threat or hazard (the bowtie's top event), threats played, the scenario, participating groups and a point of contact
- **Exercise objectives** with a rating column, then **Analysis of objectives**: for each, rating boxes and space for strengths, areas for improvement and analysis
- **Decision points**, **Return to operations** and **Timing** tables with columns to fill in
- **Improvement plan**: a table of findings, corrective actions, owners, dates and status

Results aren't fed back into the bowtie or trees automatically: you fill in the report in Word and update the bowtie and trees by hand.

## MSEL (Excel)

**For:** the facilitator, controllers and the simulation cell.

The Master Scenario Events List as one sheet named MSEL. The first row has the exercise title and classification label, and the header row is bold, frozen and has filters. Each inject, decision point and branch is a row, sorted by module and time, with: Time, Module, Type, Title or question, Delivery, Audience or authority, Content, Expected actions and Objectives. Injects inside a branch track have their own rows, typed "Inject (track: *name*)". A decision point's Content lists its options.

## Barrier status list (Word)

**For:** the facilitator and risk owners. It is for information and separate from the rest of the package.

It lists every barrier in the linked bowtie, escalation barriers included, with its implementation status:

- a summary: the bowtie, its top event, the number of barriers and a count of each status (Implemented, In progress, Planned, Not implemented, and Not set when some have none)
- a **Prevention side (threats)** table and a **Mitigation side (consequences)** table: the threat or consequence, the barrier, its implementation status, and whether it is on the threat path and, if so, how it plays (for example "Yes: Fails")
- an escalation barrier is named with its escalation factor and the barrier it protects

Implementation status comes from the bowtie. How a barrier plays is set in step 2, Scenario. If no bowtie is linked, the document says so. The list shows how each path barrier plays, so check that's fine before you give it to players.

## The Table area (MSEL view)

![MSEL table](images/tabletop-msel.png)
*The Table area: the MSEL as an editable table.*

**Table** in the header shows the same MSEL on screen: one row per inject, decision point and branch, sorted by module and time, with the columns Time, Module, Type, Title or question, Delivery, Audience or authority, Content and Expected actions (facilitator). A branch row shows what it forks on; injects in a branch track show the track's name under their type.

In **Edit** you can change the time, title or question, delivery, player text and expected actions here. Options, audience and links are edited in the Plan steps. **⤓ Export to Excel** downloads the MSEL file described above. In **View** the table is read-only, which suits a stakeholder reviewing the run of show.

**Related:** [Tabletop planning an exercise](Tabletop-planning-an-exercise) · [Tabletop decision points](Tabletop-decision-points) · [For risk stakeholders](For-risk-stakeholders) · [Bowtie present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint)
