# User journeys

How people use Risk Studio, one journey at a time: who does it, where it starts, the steps, what they end up with, and which tests cover it. [USER-JOURNEYS.md](../USER-JOURNEYS.md) has the flow diagrams for opening and replacing documents and for moving between the pages; the files here cover every journey, page by page.

## Who uses Risk Studio

| Role | Who | What they do |
|---|---|---|
| **Risk profiler** | Builds bowties and decision trees, and designs tabletop exercises as a way to test mitigations. A facilitator usually sits here. | Creates, edits, links, saves and exports |
| **Risk stakeholder** | A business or IT user who views the content, and a tabletop participant | Opens, reads, filters, walks through a tree, receives exercise outputs |

The split is not strict: a facilitator can sit in either role.

## Status

Each journey has a status, from reading the code and Help (version 0.10.0). The checking phase confirms each one in the app.

- **Works**: the app supports the whole journey today.
- **Partly**: a path exists, but with a gap that the journey names.
- **Target**: the app does not support it yet. The journey describes the intended flow, so it can be built and tested against.

## The journeys

| File | Area | Journeys | Works | Partly | Target |
|---|---|---|---|---|---|
| [stakeholder.md](stakeholder.md) | Risk stakeholder | S1–S5 | 3 | 1 | 1 |
| [bowtie.md](bowtie.md) | Standalone bowtie | B1–B18 | 17 | 1 | 0 |
| [decision-trees.md](decision-trees.md) | Standalone decision trees | D1–D15 | 12 | 1 | 2 |
| [linking.md](linking.md) | Bowtie and decision tree links, including the barrier-first model | L1–L15 | 10 | 4 | 1 |
| [tabletop.md](tabletop.md) | Tabletop exercise planner | T1–T19 | 17 | 0 | 2 |
| [end-to-end.md](end-to-end.md) | One scenario across the three pages | E1–E11 | 9 | 2 | 0 |
| [cross-cutting.md](cross-cutting.md) | Saving, opening, storage, settings, help, AI edition | X1–X20 | 18 | 1 | 1 |
| | **Total** | **103** | **86** | **10** | **7** |

## Decision trees: the target model

Decided Dec 24, 2026. It shapes the linking journeys and the improvements that follow.

- **One kind of tree.** Its job is to help people understand an actual decision-making process: mainly human decisions, such as an approval based on an analysis of criteria, but also a decision that is automated on set criteria, which lends itself to a tree too.
- **A barrier is the main starting point.** The tree documents the decision to *use* a barrier: its criteria and choices, weighing disruption, effectiveness and consequence severity. A person may make the decision, or it may be automated on those criteria; that only changes whether there is an approver. Whether to *have* the barrier is its implementation status, not a tree. A barrier tree ties back to its threat or consequence through the barrier.
- **Secondary starting points:** an escalation factor (the criteria for when it is triggered), a threat (what makes it viable) and a consequence (what makes it fully happen).
- **A barrier's plain success or failure is not a decision tree.** In the abstract it is an outcome decision point, but drawing it as a tree adds little. The tabletop's barrier settings (holds, degraded, fails, players decide) cover it.
- **Barrier type does not decide whether a tree is needed.** A Software or Hardware barrier can have a decision behind its use, made by a person or automated on criteria; Procedural means procedure only. No separate setting marks who decides.
- **Action ratings are a default, not one to one.** A barrier tree reuses the library action's ratings, but a complex flow can rate its parts differently.
- **Consequence severity matters more than likelihood**, because the tree decides whether to use a barrier.
- **Starter trees stay** as incident playbooks; some of their parts may be reused in barrier-focused templates.
- **On hold:** opening Walk through straight from the bowtie or the tabletop. A tabletop that embeds or recreates the tree in its documentation may cover it.

## Keeping these up to date

When a change adds, removes or changes a journey, update its file and the counts above in the same change. Use the menu and button names exactly as the app shows them, and list the tests that cover the journey.
