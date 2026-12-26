The Tabletop page (`tabletop.html`) helps a facilitator plan a discussion-based tabletop exercise for a cyber incident or a business continuity event, built from a bowtie and its decision trees. This page walks through the whole plan, step by step. It is written for risk profilers who design exercises; participants only need the exported package (see [Tabletop outputs](Tabletop-outputs)).

The planner plans the exercise. Running it live (stepping through injects on a clock and recording what players chose) isn't built yet, so the facilitator runs the session from the exported guide and deck.

## The header

The header runs along the top of the page. From left to right:

| Control | What it does |
|---|---|
| **Bowtie / Decision trees / Tabletop** | Moves between the three pages. On most screens the middle label reads **Trees**. |
| Mode button (round) | **Standalone** (gray) or **End-to-end** (purple). See [End-to-end scenarios](End-to-end-scenarios). |
| **Plan / Table / Present** | The seven planning steps, the MSEL table and the exercise package (see below). |
| **View / Edit** | View is read-only; Edit lets you change things. Moving to another page keeps the one you are using. |
| **File ▾** | **New blank exercise**, **New from starter exercise…**, Open, Save As, **Draft an exercise with AI…**, **Auto-save every 5 minutes**, Settings, **Keep work in this tab only**, Clear data and About. In View, the items that change the exercise are hidden. |
| Disk button | Saves to a file (**Ctrl+S**). An orange dot means unsaved changes. See [Files and templates](Files-and-templates). |
| **↶ Undo** / **↷ Redo** | Step back and forward through changes (Edit only). |
| **Guide (Word)** | Exports the facilitator guide from any area. |
| **Deck (PowerPoint)** | Exports the briefing deck from any area. |
| **? Help** | Help for the area you are in (**?**). |
| **Panel ⟩** | Hides the side panel; it then reads **⟨ Panel**. The `\` key does the same. |

The Tabletop page has no zoom, picture export or search. In end-to-end mode a purple scenario bar appears under the header.

## The three areas: Plan, Table, Present

The switch in the header has three areas:

- **Plan** walks through seven steps, listed in the side panel. This is where you build the exercise.
- **Table** is the Master Scenario Events List (MSEL): every inject, decision point and branch in time order, with **⤓ Export to Excel**.
- **Present** previews and exports the exercise package (Word, PowerPoint and Excel files).

Next to it, **View** is read-only and **Edit** lets you change things. In View, the File menu hides **New blank exercise**, **New from starter exercise…** and **Draft an exercise with AI…**, and the add and remove buttons disappear. You can still preview and export every output in View.

The side panel (toggle it with **Panel ⟩** or the `\` key) shows the exercise title, counts of injects, decision points, branches and return-to-operations stages, the list of **Steps**, and **Checks**. **? Help** (or the `?` key) opens help for the area you are in.

## Start an exercise

A new tab opens with a blank exercise. To start over or start from an example, use the File menu:

- **File ▸ New blank exercise**: seven empty steps with default ground rules and timing milestones, three default modules, and three exercise staff roles (Facilitator, Evaluator, Scribe).
- **File ▸ New from starter exercise…** opens the **Starter exercises** dialog (see below).
- **File ▸ Open…** opens a saved `.tabletop.json` file.

Each of these replaces the exercise open now. If it has changes that aren't saved to a file, you're asked first: **Cancel**, **Save first** or **Replace**. Undo brings back what you had.

### Starter exercises

The **Starter exercises** dialog has two parts:

- **MDMS compromise: bulk remote disconnects** is the baseline example. An attacker takes over the MDMS and sends remote disconnects through the head-end system, first by hand and then scripted in bulk. It's a full-day cyber exercise with three modules, a decision branch and a time branch, four recovery targets and four return-to-operations gates. It comes with linked copies of the bowtie template "MDMS compromise: bulk remote disconnects" and its decision trees. **Blank exercise** is the same as **New blank exercise**.
- **End-to-end sets** lists the 23 sets. Each card names the set's area and how many decision trees come with it. Picking one doesn't load it here: it opens the Bowtie page and starts that scenario in end-to-end mode, so all three pages share it. See [End-to-end scenarios](End-to-end-scenarios).

Recovery target values in every starter are placeholders. Replace them with figures from your business impact analysis.

In end-to-end mode, **File ▸ New from starter exercise…** opens **Rebuild this scenario's exercise** instead. **Build from this scenario** rebuilds the exercise from the scenario's bowtie and trees (the set's ready-made exercise for an end-to-end set, otherwise a draft), and **Blank exercise** gives seven empty steps still linked to the scenario's bowtie and trees.

## Step 1: Setup

![Setup step](images/tabletop-setup.png)
*The Setup step: exercise details, objectives, roles and recovery targets.*

Setup holds what the exercise is for and what it is measured against.

- **Exercise**: **Title**, **Type** (Cybersecurity incident or Business continuity), **Length** (half day, about 4 hours, or full day, about 7 hours), **Date**, **Location**, **Sponsor**, **Classification label (printed on every page)** (for example TLP:AMBER) and **Purpose**.
- **Objectives**: **+ Objective** adds a row. Tag each with its NIST CSF function (Govern, Identify, Protect, Detect, Respond, Recover). Three to ten objectives work best.
- **Scope**: **Systems in play (application tags, comma-separated)**, such as MDMS, HES, CIS, and **Out of scope and notes**.
- **Participants and roles**: **+ Role** adds a row with a **Group**, a **Role** and a **Kind** (Player, Facilitator, Evaluator, Scribe, Observer, or Controller / simulation cell). Use roles, not names, so the plan can be reused.
- **Recovery targets**: **+ Target** adds a process or system with its **App**, **RTO** (time to restore), **RPO** (data you can afford to lose), **MTD** (when the outage itself causes serious harm), **Source** and **Owner**. Write durations as 30m, 4h or 3d, measured from the start of the incident (T+0).
- **Ground rules**: one rule per line. A new exercise starts with five no-fault rules you can edit.
- **Agenda**: **Build from modules** writes an agenda from the modules and the exercise length (welcome, briefing, one slot per module, breaks and a hot wash). **+ Row** adds a row by hand.

## Step 2: Scenario

![Scenario step](images/tabletop-scenario.png)
*The Scenario step: the linked bowtie, the threat path and how each barrier plays.*

The scenario comes from a bowtie.

1. In the **Bowtie** card, choose **Use the bowtie open on the Bowtie page**, or **Link a bowtie file…** to pick a saved bowtie. If the bowtie is about a different top event from the one already linked, the page asks before it replaces it (**Cancel** or **Replace**).
2. Under **Threat path**, tick the **Threats that start it** and the **Consequences it reaches**.
3. Under **Barriers on the path**, set each barrier (grouped as Preventive and Mitigating) to **Holds**, **Degraded**, **Fails** or **Let players decide**. A barrier left for players to decide offers **+ Decision point** (see [Tabletop decision points](Tabletop-decision-points)).
4. **Draft injects from the path** writes a first set of injects into the first two modules: one for each threat, one for each barrier that holds, degrades or fails, the top event, and each consequence. A barrier left for players to decide becomes a discussion question instead. The text of each draft starts with "[Draft]" so you know to reword it.
5. Under **Narrative**, write the **Scenario starter for players** (it goes in the handout and deck) and the **Ground truth**, what is really going on. The ground truth is for the facilitator only and never goes into player outputs.

In end-to-end mode the exercise always uses the scenario's bowtie: the **Bowtie** card shows **Open the Bowtie page** instead of the link buttons, and you change the bowtie there.

**Path view** draws the chosen threats and consequences with their barriers, colored by how each plays.

The bowtie is copied into the exercise, so the exercise still prints when the bowtie file isn't open, and the bowtie file is never changed. **Open in Bowtie** shows the exercise's bowtie on the Bowtie page; **Unlink** removes it. See [Linking pages by hand](Linking-pages-by-hand) for what is copied and how re-linking works.

## Step 3: Timeline

![Timeline step](images/tabletop-timeline.png)
*The Timeline step: modules of timed injects, with recovery targets drawn on the clock.*

The timeline is a set of modules, each a list of timed items.

- **+ Module** adds a module. Each has a name and a start time. **Draft injects from the bowtie path** does the same as in Scenario.
- In a module, **+ Inject**, **+ Decision point** and **+ Branch** add items, and **Sort by time** puts them in order. Times look like T+0:20, or D2 T+3:00 for day 2.
- An inject has **What players are told or shown**, **Expected actions (facilitator only)**, **Delivery** (Verbal, Email, Phone call, Document / report, Video / news, Ticket / alert, Other), a **Facilitator note**, the **Audience** (player and controller roles) and the **Objectives it exercises**. Injects drafted from the bowtie also list their **Bowtie items**.
- **+ Question** adds a discussion question at the end of the module.

The drawing at the top shows every item on one exercise clock, one lane per module: injects as dots, decision points as diamonds and branches as forks. A dashed line marks each recovery target's RTO (amber) and MTD (red). Targets that fall later than the timeline are listed under the drawing.

### Add a branch

A branch forks the timeline into two to four tracks.

1. **+ Branch** in a module.
2. Set **Forks on** to **A decision** (then pick the **Decision point** and describe the **Condition**) or **A recovery target passing** (then pick the **Target** and whether it is the RTO or MTD).
3. Name each track, add its injects with **+ Inject**, and say whether it will **Rejoin the main line** or **End the module**. **+ Track** adds a track.

For a time branch, the page says when the check happens: if the target isn't restored by then, the first track plays, otherwise the second. It warns when the branch's own time isn't the target time. For a decision branch, each decision option can name the track it leads to (in Decision points).

## Step 4: Decision points

Decision points ask players a question at a moment in the timeline, linked to the organization's real decision trees. They have their own page: [Tabletop decision points](Tabletop-decision-points).

## Step 5: Return to operations

This step is a recovery runbook the exercise walks through.

- **+ Stage** adds a stage. Each stage has steps with an **Owner**, **Prerequisite**, **How we know it worked** and **Rollback if it fails** (**+ Step**).
- Each stage ends with a **Gate**: a name, **Entry criteria** (one per line, all must hold before the next stage), **Approved by**, **Serves target** and **If the gate fails**.
- **Re-enable ladder**: **+ Function** names a function that was switched off during containment (for example remote disconnect), and **+ Rung** adds each step back, with the **Evidence needed** and how long to **Wait** before the next.
- **Heightened monitoring** (how long, what is watched, what sends the team back to containment), **Customer and stakeholder steps**, and **Exit criteria (all clear)**, one per line.

## Step 6: Evaluation

- **Objectives and criteria**: for each objective, write what "performed" looks like and pick its **Track** (Both tracks, Technical, Executive). The **Where evidence comes from** column lists the injects and decision points that exercise the objective, or warns when none does.
- **Timing milestones**: a starter list (first anomaly recognized, incident declared, and so on), each with a target time. **+ Milestone** adds one.
- **After-action report**: how many days after the exercise the report and the improvement plan are due (14 and 28 by default).

Evaluators rate each objective P (performed), PwC (performed with challenges), N (not performed) or N/O (not observed).

## Step 7: Outputs

The last step shows the same list of outputs as the **Present** area. See [Tabletop outputs](Tabletop-outputs).

## Check the plan is ready

A step gets a tick in the side panel when it has the minimum it needs:

- **Setup**: a title, at least one objective and at least one Player role.
- **Scenario**: a linked bowtie, at least one threat and one consequence on the path, and a narrative.
- **Timeline**: at least one inject.
- **Decision points**: at least one decision point with options.
- **Return to operations**: at least one stage, and every gate has entry criteria.
- **Evaluation**: every objective has criteria.

**Checks** in the side panel list what to fix, up to 30 at a time. Click one to go to that step (and to the item, when it is about one). The checks cover:

- a target whose RTO is longer than its MTD, or a value that isn't a duration
- an item time that isn't like T+1:20, an inject with no player text, a time branch with no target
- a decision point with no options, one linked to a tree that isn't in the linked trees, or one about a barrier that is no longer in the linked bowtie
- an option whose tree action takes longer than the time left before a target
- an objective no inject or decision point exercises
- a barrier left for players to decide that has a decision tree but no decision point about it
- no bowtie linked, or no threat path picked
- a return-to-operations stage whose gate has no criteria

## Hosting-aware content

Exercises built for you (the end-to-end sets, and the draft for any other bowtie in end-to-end mode) follow where the bowtie says the exercise's main system is hosted, as set in the Bowtie page's guided builder. The scope line says where it is hosted, and:

- **Vendor-hosted or SaaS** adds a vendor manager role, a vendor objective and a **Vendor assurance** stage in return to operations.
- **Corporate cloud** adds a cloud administrator role.

Most of these exercises also have one hosting inject, which depends on where the system runs:

- **Vendor-hosted or SaaS**: the vendor confirms an incident on its side but won't share details yet. In some cyber exercises a decision follows on whether to cut the vendor connection. A business continuity exercise gets an inject where the vendor keeps moving its restoration time instead.
- **Corporate cloud**: unusual role assignments and app registrations in the cloud tenant.
- **On premises**: the system shares infrastructure and backups with other systems, so players check whether backups and the DR site are isolated.
- **OT network in the control center**: operators ask whether to keep using the system or switch to manual operation.

The MDMS baseline starter is a fixed example and doesn't change with hosting.

## Draft an exercise with AI

**File ▸ Draft an exercise with AI…** writes a prompt for any chat AI (Copilot, ChatGPT, Gemini, Claude). Link the bowtie and trees first: the prompt includes the bowtie's threat path and the trees' actions.

1. Describe the exercise and click **Create prompt**.
2. **Copy prompt**, paste it into your AI chat, then paste the AI's whole answer back.
3. Click **Build exercise**. The answer is checked like an opened file and replaces the plan, keeping the linked bowtie and trees. Undo brings back what you had.

Tick **Change the exercise open now instead of drafting a new one** to ask for changes to the current plan. The page never contacts the AI itself, so only paste what your organization allows in that tool. See [Draft with AI and the AI edition](Draft-with-AI-and-the-AI-edition).

## Save and open

Your work autosaves in the browser tab. To keep it, save to a file:

- **Save** (the disk icon next to **File ▾**, or Ctrl+S) writes a `.tabletop.json` file. In Chrome and Edge it saves back to the same file; other browsers download a copy.
- **File ▸ Save As…** (Ctrl+Shift+S) saves a new copy. **Auto-save every 5 minutes** in the File menu works in Chrome and Edge once the exercise is saved to a file.
- **File ▸ Open…** opens a `.tabletop.json` file (up to 20 MB). It opens in **View**, so nothing changes by accident; choose **Edit** to change it. A bowtie or decision trees file is refused here with a note saying which step links it, and a scenario file is opened as a new end-to-end scenario.

Undo (Ctrl+Z) and Redo (Ctrl+Shift+Z) work across the whole plan. For storage and the tab-only setting, see [Settings, storage and your data](Settings-storage-and-your-data).

**Related:** [Tabletop decision points](Tabletop-decision-points) · [Tabletop outputs](Tabletop-outputs) · [End-to-end scenarios](End-to-end-scenarios) · [Linking pages by hand](Linking-pages-by-hand) · [For risk profilers](For-risk-profilers)
