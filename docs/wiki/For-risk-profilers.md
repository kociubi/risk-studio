This page is for the people who build the content: the bowties, the decision trees and the tabletop exercises that test the mitigations. A facilitator usually sits here. It sets out the path from a first bowtie to an exercise package, with links to the pages that cover each step in full.

## Choose how to work

Before you start, decide whether the three pages should follow one scenario or stay separate.

- **End-to-end** (purple mode button): the bowtie, its decision trees and its tabletop exercise belong to one scenario, and every page shows it. The trees and the exercise are built for you the first time you open them. Best when you are working through one risk from analysis to exercise. See [End-to-end scenarios](End-to-end-scenarios).
- **Standalone** (gray, the default): each page keeps its own document, and you link them by hand. Best when you keep a library of bowtie and tree files and combine them in different exercises. See [Linking pages by hand](Linking-pages-by-hand).

Switching modes never deletes anything.

## The path from a risk to an exercise

### 1. Build the bowtie

1. Start from a template (**File ▸ New from template…**, with the **Find a template** box), the guided builder (**File ▸ Guided builder…**, which tailors the bowtie to where your systems are hosted) or a blank bowtie.
2. Name the hazard and top event, and add threats, consequences, barriers and escalation factors with the toolbar, the colored buttons in the panel, the dashed **+** buttons or **Tab**.
3. Use the library suggestions in the panel to add matching threats, barriers and consequences.

Details: [Bowtie: building a diagram](Bowtie-building-a-diagram).

### 2. Rate it

1. Give each threat a likelihood and each consequence a severity.
2. For each barrier, set its effectiveness, type, owner, implementation status and framework reference.
3. Tag boxes with the applications involved and set where each application is hosted.
4. Fill the descriptions (Markdown), using **Fill missing descriptions** to start.

Templates start every barrier at **Unknown** effectiveness, so rate them for your own organization. Details: [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting).

### 3. Check it

Switch to **View** and use **Filter** to look for weak spots: lines with one barrier, weak or unknown barriers, barriers without an owner, controls that aren't implemented. **Table** shows the same bowtie as a register, which is often quicker to review and edit in bulk. See [View, filters and search](Bowtie-view-filters-and-search) and [Table and Excel](Bowtie-table-and-Excel).

### 4. Document the decisions behind the barriers

Many barriers involve a decision to use them: an approval on criteria, or an automated decision on set criteria.

1. Select the barrier and click **+ New decision tree** (or right-click it and pick **New decision tree**).
2. On the Decision trees page, complete the draft: the criteria, the evidence needed, the approver, and the actions and outcomes for each answer.
3. Rate the actions in the shared action library, so every tree that uses an action shows the same ratings.

The tree records the decision to *use* the barrier. Whether you *have* the barrier is its implementation status on the bowtie, not a tree. Details: [Barrier decision trees](Barrier-decision-trees), [Building a tree](Decision-trees-building-a-tree) and [Action library and ratings](Action-library-and-ratings).

### 5. Add incident playbooks where they help

Trees can also start from a threat or a consequence, as a playbook for responding when it happens. Start from one of the 31 incident starter trees, or the 15 barrier decision starter trees, with **File ▸ New from starter tree…**. See [Starter trees](Starter-trees).

### 6. Rehearse the trees

Use **Walk through** to step through a tree as a team would in an incident. It records the answers, the criteria that were met, who approved, and a timestamped decision log you can export. See [View and Walk through](Decision-trees-view-and-walk-through).

### 7. Plan the tabletop exercise

On the Tabletop page, work through the seven steps:

1. **Setup**: objectives, roles, ground rules, agenda and recovery targets (RTO, RPO, MTD).
2. **Scenario**: link the bowtie, pick the threat path and set how each barrier plays (holds, degraded, fails, or let players decide).
3. **Timeline**: modules of timed injects, discussion questions, decision points and branches.
4. **Decision points**: link decision trees, including the tree behind a barrier the players decide on.
5. **Return to operations**: stages, gates with entry criteria and approvers, and a re-enable ladder.
6. **Evaluation**: criteria per objective and timing milestones.
7. **Outputs**: check the plan and pick what to produce.

Details: [Planning an exercise](Tabletop-planning-an-exercise) and [Decision points](Tabletop-decision-points).

### 8. Produce the package

In **Present**, export the facilitator guide, participant handout, evaluator sheet, after-action report and improvement plan, briefing deck, MSEL and barrier status list. Facilitator-only text never goes into the handout or the deck. See [Tabletop outputs](Tabletop-outputs).

### 9. Share the work

- Save each document to a file (disk button or **Ctrl+S**), or a whole scenario with **Scenario ▾ ▸ Save scenario file…**.
- For readers who don't use Risk Studio, export the bowtie to PDF or PowerPoint ([Present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint)) and the registers to Excel.
- A file someone opens opens in View, so they can't change it by accident.

Files hold everything you typed, including owner names, so share them as you would any internal document. See [Security and privacy](Security-and-privacy).

## Save time

- **Your own templates:** **File ▸ Save as template…**, and a connected templates folder your team shares. See [Files and templates](Files-and-templates).
- **Draft with AI:** have any chat AI write a first bowtie, tree or exercise plan from a description, then check it. See [Draft with AI and the AI edition](Draft-with-AI-and-the-AI-edition).
- **Your settings on another computer:** **File ▸ Settings… ▸ Save settings to a file…** carries your display options and the owner, application and hosting lists. See [Settings, storage and your data](Settings-storage-and-your-data).
- **Keyboard:** [Keyboard shortcuts](Keyboard-shortcuts).

**Related:** [Getting started](Getting-started) · [For risk stakeholders](For-risk-stakeholders) · [End-to-end scenarios](End-to-end-scenarios) · [Concepts and glossary](Concepts-and-glossary)
