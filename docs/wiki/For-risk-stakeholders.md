This page is for the people who read what a risk profiler built: business and IT users who need to understand a risk, look up what to do in an incident, or take part in a tabletop exercise. You don't need to build anything, and nothing you do here changes the profiler's files unless you choose **Edit** and save.

## Two ways to read the work

You can read a profiler's work in Risk Studio itself, or in the exports they send you.

- **In Risk Studio:** you get the diagram, its details, filters, search and Walk through. You need a copy of the app and the file.
- **Without Risk Studio:** a bowtie as a PDF or PowerPoint deck, registers in Excel, and a tabletop package in Word, PowerPoint and Excel. You only need the usual office apps.

## Get the app

1. Download the repository from [github.com/kociubi/risk-studio](https://github.com/kociubi/risk-studio) (**Code ▸ Download ZIP**), or use a copy your team hosts.
2. Open `index.html` in **Chrome or Edge**. Other browsers can read files fine; the differences only matter when saving.

There is no install, account or network connection.

## Open a file someone shared

1. Go to the page for the file, using the **Bowtie / Decision trees / Tabletop** switch at the top left:
   - a bowtie `.json` on the **Bowtie** page;
   - a decision trees `.json` on the **Decision trees** page;
   - a `.tabletop.json` on the **Tabletop** page.
2. Open **File ▸ Open…** and pick the file.
3. The page switches to **View**, so nothing changes by accident. Table stays Table if you were in it.

For a whole scenario (`.scenario.json`), turn on end-to-end with the round mode button and use **Scenario ▾ ▸ Open scenario file…**. Every page then opens in View. See [End-to-end scenarios](End-to-end-scenarios).

Choose **Edit** only if you mean to change something. If you do, save your own copy with **File ▸ Save As…** so the profiler's file stays as it was.

## Read a bowtie

Read from left to right: threats on the left lead to the top event in the middle, and consequences follow on the right. Barriers sit on the lines between them.

![A bowtie in View with filters](images/bowtie-view-filters.png)
*View mode: click any box to read its details, and use Filter to show only what you care about.*

- Click any box to read its full description and details in the side panel.
- The colored strip on a barrier shows its effectiveness: green effective, yellow adequate, red weak, gray unknown. A dashed outline means the barrier isn't in place yet.
- Look for single points of failure: a threat with only one barrier, or only weak or unknown ones.
- Use **Filter** in the panel to show, for example, only high-likelihood threats, one owner's barriers, or barriers that aren't implemented.
- Press **Ctrl+K** or **/** to search the diagram.
- In View, the arrow keys move from box to box, and right-click offers **Show details**.

The full guide is [Bowtie: view, filters and search](Bowtie-view-filters-and-search). The words are explained in [Concepts and glossary](Concepts-and-glossary).

## Look up what to do in an incident

Decision trees show which response measures to take, in what order, and who approves.

1. Open the trees file on the **Decision trees** page and pick the tree for the situation from the drop-down in the toolbar.
2. In **View**, use the filters to narrow the actions, for example to reversible ones that are quick to put in place.
3. Switch to **Walk through** and answer each question. At a decision with criteria, tick the ones that are met and record who approved. Mark each action **Done** or **Not possible**, with a note on who decided and why.
4. Export the decision log when you are done. It is timestamped, for the after-action review.

![Walk through a decision tree](images/dtree-walkthrough.png)
*Walk through steps through a tree one question at a time and keeps a timestamped log.*

On the Bowtie page, a barrier with a small tree mark has a decision tree behind it. **Open decision tree** in its panel or right-click menu opens it, in View too. See [Decision trees: view and Walk through](Decision-trees-view-and-walk-through) and [Barrier decision trees](Barrier-decision-trees).

## Take part in a tabletop exercise

The facilitator plans the exercise in Risk Studio and sends you the parts meant for players:

- **Before:** the **participant handout** (Word), with the purpose, objectives, roles, ground rules, agenda and the scenario starter.
- **During:** the **briefing deck** (PowerPoint), with one slide per inject.
- **After:** the after-action report and improvement plan, if the facilitator shares it.

Nothing the facilitator marks as facilitator only reaches the handout or the deck. There is no participant view inside the app, and the app doesn't record what players decided; the facilitator does that. See [Tabletop outputs](Tabletop-outputs).

## Read the exports without the app

| You receive | Open it in | Made on |
|---|---|---|
| Bowtie pages (PDF) | Any PDF reader | Bowtie, **Present** |
| Bowtie deck (PowerPoint) | PowerPoint or a compatible app | Bowtie, **Present** |
| Bowtie register (Excel) | Excel | Bowtie, **Table** |
| Action library (Excel) | Excel | Decision trees, **Table** |
| Decision log (Markdown) | Any text editor | Decision trees, **Walk through** |
| Exercise package (Word, PowerPoint, Excel) | Office apps | Tabletop, **Present** |

## Give feedback

Risk Studio has no comment feature yet. Send feedback to the profiler by email or chat, naming the box or step (reference codes such as T1.2 help if the profiler turned them on), or edit your own copy of the file and send it back.

**Related:** [Getting started](Getting-started) · [Bowtie: view, filters and search](Bowtie-view-filters-and-search) · [Decision trees: view and Walk through](Decision-trees-view-and-walk-through) · [Tabletop outputs](Tabletop-outputs) · [Concepts and glossary](Concepts-and-glossary)
