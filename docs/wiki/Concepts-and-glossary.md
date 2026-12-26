This page explains the words Risk Studio uses on its three pages: Bowtie, Decision trees and Tabletop. Each term links the idea to the place in the app where you meet it, so you can read a bowtie, a tree or an exercise package without guessing.

Risk profilers build the content; risk stakeholders read it and take part in exercises. Both will find the bowtie terms useful. The decision tree and tabletop terms matter most to profilers and facilitators, but they also appear in the outputs stakeholders receive.

## Bowtie terms

A bowtie tells the story of one risk from cause to effect, and shows what keeps it under control. You read it from left to right.

- **Hazard**: the black and yellow box at the top. Something valuable or necessary that could cause harm if control over it is lost, for example "Remote connect / disconnect capability in meters". It is normal business, not a failure.
- **Top event**: the round knot in the center. The moment control over the hazard is lost. Everything on the left can cause it; everything on the right can follow from it. In reference codes it is **TE**, and the hazard is **H**.
- **Threat**: a blue box on the left. A cause that could lead to the top event, such as a phishing email or a defective firmware rollout.
- **Consequence**: a red box on the right. An outcome if the top event happens, such as customer outages or a regulatory penalty.
- **Barrier**: a white box on a line between a threat or consequence and the top event. A control.
  - A **preventive barrier** sits between a threat and the top event and stops the threat from reaching it.
  - A **mitigating barrier** sits between the top event and a consequence and limits the damage or helps recover from it.
- **Escalation factor**: an amber box hanging under a barrier. A condition that makes that barrier fail, such as a staffing gap, an inspection backlog or an expired contract.
- **Escalation barrier**: a control under an escalation factor that keeps the factor from defeating the barrier. The panel calls it an **Escalation factor barrier**; the table calls it an **Escalation barrier**.

### Ratings on a bowtie

- **Effectiveness** (barriers and escalation barriers): how well the control works. **Effective** (green), **Adequate** (yellow), **Weak** (red) or **Unknown** (gray). The colored strip on the left of each barrier box shows it. New barriers, and every barrier in a template, start as **Unknown** so you can rate them for your own organization.
- **Implementation status** (barriers and escalation barriers): whether the control is in place. **Implemented**, **In progress**, **Planned**, **Not implemented**, or **Not set**. A small round badge on the box shows it, and a dashed outline in the status color marks a barrier that is **Planned** or **Not implemented**, so it is not in place yet. Effectiveness and status are separate: a barrier can be implemented and still weak.
- **Likelihood** (threats): **Rare**, **Unlikely**, **Possible**, **Likely** or **Almost certain**, or **Not set**.
- **Severity** (consequences): **Low**, **Medium**, **High** or **Critical**, or **Not set**.
- **Barrier type**: **Hardware**, **Software / automation**, **Behavioral**, **Procedural**, **Organizational**, **Passive** or **Active**. A mix of types on a line is stronger than relying on one kind.
- **Owner**: the team or role responsible for a barrier, picked from a shared owner list.
- **Threat type** and **Consequence type**: one primary category per threat or consequence, shown as a small icon on the box. Threat types are People, Software, Hardware, Environment, Third party and Process. Consequence types are Financial, Legal / regulatory, Reputational, Operational, Customer, Safety, Privacy / data and Environmental.
- **Framework reference**: a reference to a control framework, such as `CIS 6 · PR.AA` (CIS v8, NIST CSF 2.0, NERC CIP and others).
- **Reference codes**: short labels such as **T1** (first threat), **T1.2** (its second barrier), **T1.2-E1** (that barrier's first escalation factor), **T1.2-E1.1** (the factor's first escalation barrier) and **C3** (third consequence). Turn them on with **Reference codes (T1.2, C3…)** in the panel's **Show** section. They are handy in meetings.

### Application tags and hosting

- **Application tags** are short colored codes on a box, such as **HES**, **MDMS** or **CIS**, that show which systems are involved. You can add your own applications.
- **Hosting** says where an application runs for this bowtie, for example **On-premise (utility data center)**, **Corporate cloud (Azure)**, **Vendor cloud (AWS)** or **Third-party SaaS**. A vendor-operated or third-party-operated application gets a dashed tag; a cloud-hosted one gets a small cloud mark (☁).
- The **guided builder** uses hosting to tailor a new bowtie: it adds threats and consequences that exist because of where systems live, swaps controls for versions that fit the hosting and assigns owners. See [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting).

## Decision tree terms

A decision tree records how a team decides what to do in one situation, and in what order. It pairs with a bowtie.

- **Trigger** (blue): what was observed, the starting point of the tree.
- **Decision** (amber): a question. Each answer leads to its own branch.
- **Action** (white): a measure to take. Its left strip shows how drastic it is, and badges show time to implement, reversibility and who must approve it.
- **Outcome** (green): an end state, or a hand-off to the next phase or another tree.
- **If not possible**: a dashed amber arrow to a fallback. The fallback replaces the step before it, then the tree carries on from that step's next step. Drastic options often sit behind these arrows.
- **Parallel action**: a branch that runs at the same time as the next steps.
- **Criteria**, **Evidence needed** and **Approver**: fields under **Criteria and approval** on a decision step. Criteria are the conditions to check (one per line), evidence needed is what must be shown, and the approver is who signs off, using the same levels as an action's approval. Choose **None (automated on the criteria, or no approval needed)** when no person approves. **Walk through** lets you tick the criteria that are met and records who approved.
- **Action library**: every file of trees shares one library of actions. Each action is rated once, and every tree that uses it shows the same ratings. The **Table** area on the Decision trees page is the library. Built-in **starter actions** come with ratings and links to Bowtie library barriers.
- **Action ratings**: the scales an action is rated on, including **Disruption (how drastic)** from **1 None** to **5 Severe**, **Time to implement** (from **Under 15 min** to **Over 1 day**), **Reversibility**, **Evidence impact**, **Adversary tip-off risk**, **Approval level** (**Responder**, **Incident lead**, **IT or OT manager**, **Executive**, **Executive plus legal or regulator**), **Phase** (Investigate, Notify, Contain, Eradicate, Recover), **Effort**, **Effectiveness** and **Cost**. See [Action library and ratings](Action-library-and-ratings).
- **Starts from**: the setting in the tree panel that says what the tree is about: **A barrier**, **A threat (prevention)** or **A consequence (mitigation)**. Prevention-side trees start from a threat, mitigation-side trees from a consequence.
- **Barrier tree**: a tree that starts from a barrier. It records the decision whether to use that barrier: the situation, the criteria and choices and, when a person decides, who approves. Whether the barrier exists at all is its implementation status, not a tree. On the Bowtie page a barrier with a tree shows a small tree mark. See [Barrier decision trees](Barrier-decision-trees).
- **RTO** and **MTD** on a tree: the recovery time objective and maximum tolerable downtime that the tree's action times can be compared with.

## Tabletop terms

The Tabletop page plans a discussion-based exercise in seven steps: Setup, Scenario, Timeline, Decision points, Return to operations, Evaluation and Outputs.

- **Inject**: a timed message or event given to players, such as an email, a phone call or an alert. It has an exercise time (**T+0:20**, or **D2 T+3:00** for day 2), what players are told or shown, and expected actions that only the facilitator sees.
- **Module**: a group of injects, with discussion questions, that covers one part of the story.
- **Ground truth**: what is really going on, written for the facilitator only. It never goes into player outputs.
- **Barrier play state**: how each barrier on the threat path behaves in the exercise: **Holds**, **Degraded**, **Fails** or **Let players decide**.
- **Decision point**: a question put to players at a moment in the timeline. It can link a decision tree and the step it starts from, list the options, and show the recovery targets that bear on the choice. A decision point can be **About a barrier**, so players decide whether to use it.
- **Branch**: a fork in the timeline. It forks on a decision, or on a recovery target passing (for example "if HES is not restored by its MTD, play the escalation track").
- **MSEL** (Master Scenario Events List): every inject, decision point and branch in time order. It is the Tabletop page's **Table** area and exports to Excel.
- **RTO, RPO and MTD** (recovery targets, set in Setup): **RTO** is the time to restore, **RPO** is the data you can afford to lose, and **MTD** is when the outage itself causes serious harm. Durations are written as 30m, 4h or 3d, measured from the start of the incident (T+0).
- **Return to operations**: restoration in **stages**, each with steps (owner, prerequisite, how you know it worked, rollback). A **gate** between stages has entry criteria, who approves, and what happens if it fails.
- **Re-enable ladder**: functions switched off during containment come back one rung at a time. Each rung says what is allowed, the evidence needed and how long to wait.
- **HSEEP**: the U.S. Homeland Security Exercise and Evaluation Program, the exercise structure the planner follows. Its evaluator ratings are **P** (performed), **PwC** (performed with challenges), **N** (not performed) and **N/O** (not observed).
- **AAR/IP**: the after-action report and improvement plan, a Word template prefilled from the plan.

See [Planning an exercise](Tabletop-planning-an-exercise) and [Tabletop outputs](Tabletop-outputs).

## How the pages work together

- **Standalone** and **end-to-end** are the two modes, shown by the round button next to the page switch. In **Standalone** (gray), each page keeps its own document and links to the others only when you link them by hand. In **End-to-end** (purple), one scenario holds a bowtie, its decision trees and its tabletop exercise, and every page shows that scenario.
- A **scenario** is that set of three documents. A purple bar under the header names it and links **1 Bowtie → 2 Decision trees → 3 Tabletop**. **Scenario ▾ ▸ Save scenario file…** saves all three in one `.scenario.json` file.
- An **end-to-end set** is a template marked **End-to-end set** in the Bowtie template list. It comes with ready-made decision trees and a tabletop exercise. **Start end-to-end →** on its card starts it as a new scenario. See [End-to-end scenarios](End-to-end-scenarios).
- **View** and **Edit**: most areas have a **View** / **Edit** switch. View is read-only and shows details in the side panel, so nothing changes by accident; Edit lets you change things. A file you open opens in View. Moving to another page, with the page switch, the scenario bar or a link, keeps View or Edit; each page keeps its own area (Diagram, Table, Plan or Present).
- **Tab-only storage**: **File ▸ Keep work in this tab only** is on by default. Your documents are kept in this browser tab, where other tabs and pages can't read them, and the three pages share them while you move between them in that tab. When you close the tab, that work is gone unless you saved it to a file. Display settings and the Bowtie page's owners, custom applications and hosting choices stay in the browser. See [Settings, storage and your data](Settings-storage-and-your-data).

**Related:** [Getting started](Getting-started) · [Building a bowtie](Bowtie-building-a-diagram) · [Decision trees: building a tree](Decision-trees-building-a-tree) · [Planning an exercise](Tabletop-planning-an-exercise) · [End-to-end scenarios](End-to-end-scenarios)
