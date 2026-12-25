Risk Studio is a set of three browser pages for analysing a risk and planning the response: **bowtie diagrams**, **incident decision trees** and **tabletop exercise planning**. It needs no install, no server and no account, and it never connects to the network: you open `index.html` in Chrome or Edge and start working.

This wiki is the user guide. It covers every page, every menu and every way of working, for the people who build the content and for the people who read it.

![The Bowtie page with a template open](images/bowtie-diagram-edit.png)
*The Bowtie page in Edit, with a barrier selected and its details in the side panel.*

## The three pages

| Page | File | What it is for |
|---|---|---|
| **Bowtie** | `index.html` | Map how a risk event happens, and how it is prevented and mitigated |
| **Decision trees** | `decision-tree.html` | Record the decision to use a barrier, and decide which response measures to take during an incident and in what order |
| **Tabletop** | `tabletop.html` | Plan a tabletop exercise for a cyber incident or a business continuity event, from a bowtie and its decision trees |

The pages share one look, one **File** menu and a switch at the top left (**Bowtie / Decision trees / Tabletop**) that moves between them. They link to each other: decision trees start from a bowtie's barriers, threats and consequences, response actions point back to the bowtie's barriers, and a tabletop exercise is built from a bowtie's threat path and its trees.

## Start here

- **New to Risk Studio?** Read [Getting started](Getting-started): open the app, build a first bowtie from a template, save it and move between the pages, in about ten minutes.
- **Not sure what a word means?** [Concepts and glossary](Concepts-and-glossary) explains hazard, top event, barrier, escalation factor, decision step, inject, MSEL and the rest.

## Find your way by role

Risk Studio has two kinds of user. The split is not strict: a facilitator can sit in either role.

| Role | Who | Start with |
|---|---|---|
| **Risk profiler** | Builds bowties and decision trees, and designs tabletop exercises to test the mitigations. A facilitator usually sits here. | [For risk profilers](For-risk-profilers) |
| **Risk stakeholder** | A business or IT user who views the content, and a tabletop participant | [For risk stakeholders](For-risk-stakeholders) |

## Find your way by page

**Bowtie**
- [Building a diagram](Bowtie-building-a-diagram): blank, templates, the guided builder, adding and editing boxes
- [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting): ratings, status, owners, application tags and hosting
- [View, filters and search](Bowtie-view-filters-and-search): reading a bowtie and finding what matters
- [Table and Excel](Bowtie-table-and-Excel): the bowtie as a register
- [Present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint): pages for meetings, plus SVG and PNG

**Decision trees**
- [Building a tree](Decision-trees-building-a-tree): steps, criteria, evidence and approvers
- [Barrier decision trees](Barrier-decision-trees): the decision to use a barrier, started from the bowtie
- [Action library and ratings](Action-library-and-ratings): one set of ratings for every action
- [Starter trees](Starter-trees): 15 barrier decisions and 31 incident playbooks
- [View and Walk through](Decision-trees-view-and-walk-through): filters, stepping through a tree and the decision log

**Tabletop**
- [Planning an exercise](Tabletop-planning-an-exercise): the seven steps from Setup to Outputs
- [Decision points](Tabletop-decision-points): linking trees, including decisions about a barrier
- [Outputs](Tabletop-outputs): the facilitator guide, handout, deck, MSEL, after-action report and barrier status list

**Across the pages**
- [End-to-end scenarios](End-to-end-scenarios): one scenario across all three pages, and the 23 ready-made sets
- [Linking pages by hand](Linking-pages-by-hand): links in standalone mode
- [Files and templates](Files-and-templates): saving, opening, file types, your own templates
- [Settings, storage and your data](Settings-storage-and-your-data): Settings, Keep work in this tab only, Clear data
- [Draft with AI and the AI edition](Draft-with-AI-and-the-AI-edition)
- [Security and privacy](Security-and-privacy)

**Reference**
- [Keyboard shortcuts](Keyboard-shortcuts)
- [Troubleshooting and FAQ](Troubleshooting-and-FAQ)
- [Version history](Version-history)

## Two things to know before you start

1. **Use Chrome or Edge.** Saving straight back to the file you opened, Save As, auto-save and a connected templates folder need them. Firefox and Safari work, but download a new copy each time you save.
2. **Your work lives in the browser tab until you save it.** By default Risk Studio keeps your work in the tab you are using (**Keep work in this tab only**), so other tabs and pages can't read it. Closing the tab ends it unless you saved a file, and a new tab always opens blank. Save often with the disk button next to **File**, or **Ctrl+S**. More in [Settings, storage and your data](Settings-storage-and-your-data).

The source code, README and change log are in the [risk-studio repository](https://github.com/kociubi/risk-studio).
