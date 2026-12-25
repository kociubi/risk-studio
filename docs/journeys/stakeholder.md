# Risk stakeholder journeys

A risk stakeholder is a business or IT user who views what a risk profiler built, and takes part in tabletop exercises. Most of their journeys are reading journeys on the other pages (B5, B6, B8, B9, D5, D6, D8, D9, D10, T13, T14); the ones here are specific to someone receiving work rather than building it.

Back to [all journeys](README.md).

## S1 Open work a profiler shared

**Risk stakeholder · Partly** · Tests: `blank_and_replace`, `table_view_toggle`, `save_and_autosave`

1. Get the app: download the repository (or use a copy your team hosts) and open `index.html` in Chrome or Edge.
2. Go to the page for the file: Bowtie for a bowtie `.json`, Decision trees for a trees `.json`, Tabletop for a `.tabletop.json`. For a `.scenario.json`, turn on end-to-end and use **Scenario ▾ ▸ Open scenario file…**.
3. **File ▸ Open…** and pick the file.
4. Switch to **View** to read without changing anything.

**Result:** the profiler's document is on screen.

**Gap:** every page opens in **Edit** unless View was chosen on that page before, so a first-time viewer can change the document by accident. The file on disk is safe until they save over it.

**Intended fix (agreed Dec 25):** opening a file switches the page to **View**; the reader switches to Edit when they mean to change it.

## S2 Read the content without the app

**Risk stakeholder · Works** · Tests: `presentation_pdf`, `pptx_export`, `table_excel`, `tabletop_basics`

1. The profiler exports and sends: a bowtie PDF or PowerPoint (B9), Excel registers (B15, D15), or the tabletop package in Word, PowerPoint and Excel (T14).
2. The stakeholder opens them in a PDF reader, PowerPoint, Word or Excel.

**Result:** the stakeholder reads the bowtie, the action library or the exercise package with no Risk Studio at all.

## S3 Take part in a tabletop

**Risk stakeholder · Partly** · Tests: `tabletop_basics`, `tabletop_security`

1. Before the exercise, read the **participant handout** (Word): purpose, objectives, roles, ground rules, agenda and the scenario starter.
2. During the exercise, follow the **briefing deck** (PowerPoint): one slide per inject and decision point, a slide per return-to-operations gate.
3. At the end, join the hot wash slide's discussion.

**Result:** the participant takes part using the exported package. Nothing marked facilitator only reaches them.

**Gap:** there is no participant view inside the app, and nothing records what players decided (see T17).

## S4 Look up what to do in an incident

**Risk stakeholder · Works** · Tests: `dtree_basics`

1. Open the trees file on the Decision trees page and pick the tree for the situation in the toolbar drop-down.
2. In **View**, open **Filter actions** to show, for example, only reversible actions under 1 hour that an incident lead can approve.
3. Switch to **Walk through**, answer each question and mark each action **Done** or **Not possible**, adding a note on who decided and why.
4. **Export log** saves the timestamped decision log as Markdown.

**Result:** the team follows the agreed decision steps and keeps a record for the after-action review.

## S5 Give feedback to the profiler

**Risk stakeholder · Target** · Tests: none

**Today:** there is no comment or review feature. Feedback goes by email or chat, or the stakeholder edits a copy of the file.

**Intended flow:**

1. While reading a bowtie, tree or exercise in View, select an item and add a comment.
2. Save or send the file; the comments travel with it.
3. The profiler sees the comments on the items, answers or resolves them.

**Result:** feedback is tied to the item it is about.
