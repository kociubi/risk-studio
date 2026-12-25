This page is for anyone who reads a bowtie: risk stakeholders who receive one from a profiler, and profilers reviewing their own work. It covers View mode, reading the details of each box, moving around the diagram, filtering and searching.

View is read-only, so you can click anything without changing it by accident. If a word is new to you, see [Concepts and glossary](Concepts-and-glossary).

## Open a bowtie someone shared

1. Open `index.html` from your copy of Risk Studio in Chrome or Edge. This is the Bowtie page.
2. Open **File ▸ Open…** and pick the bowtie `.json` file.
3. The page switches to **View** and a message says the file opened in View. If you were in **Table**, you stay in Table, read-only.

Choose **Edit** only when you want to change something. If you were sent a `.scenario.json` file instead, it holds a bowtie, its decision trees and a tabletop exercise; open it from **Scenario ▾ ▸ Open scenario file…** in end-to-end mode, and every page opens in View. See [For risk stakeholders](For-risk-stakeholders) and [End-to-end scenarios](End-to-end-scenarios).

If you don't have Risk Studio, ask for the PDF, PowerPoint or Excel version instead (see [Present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint) and [Table and Excel](Bowtie-table-and-Excel)).

## Switch to View

Click **View** in the **View** / **Edit** switch in the toolbar. The switch applies to both **Diagram** and **Table**, and it keeps your zoom and position.

In View, the editing tools are hidden: **+ Threat**, **+ Consequence**, **Undo** and **Redo** leave the toolbar, and the File menu keeps only its open, save, settings, storage and About items. Nothing you click changes the bowtie.

## Read a bowtie

Read from left to right. The **hazard** (black and yellow box at the top) is what needs to stay under control. The **top event** (center knot) is the moment control is lost. **Threats** (blue, left) can cause it, and **preventive barriers** stand between them and the top event. **Consequences** (red, right) can follow from it, and **mitigating barriers** limit the damage. **Escalation factors** (amber, under a barrier) are conditions that make that barrier fail, with their own escalation barriers.

With nothing selected, the side panel shows an **Overview**: the title, the hazard and top event with their descriptions, **At a glance** counts (threats, consequences, barriers and the share **Implemented**), and lists of every threat and consequence with its reference code. Click any name in the panel to select that box.

## What to look for

- **Few or weak barriers on a line.** A threat with one barrier, or with only red (weak) or gray (unknown) barriers, is a single point of failure.
- **Barrier color.** The strip on the left of each barrier shows effectiveness: green effective, yellow adequate, red weak, gray unknown.
- **Status badges.** The round badge shows whether a barrier is implemented, in progress, planned or not implemented. A dashed outline means it is not in place yet.
- **Likelihood and severity.** Threats carry a likelihood and consequences a severity, so you can focus on the most likely causes and the worst outcomes.
- **Owners and types.** Every barrier should have an owner. A mix of types (hardware, software, procedural, behavioral) is stronger than relying on one kind.
- **Application tags.** They show which systems are involved. A dashed tag is vendor or third-party operated; a cloud mark (☁) means cloud-hosted.
- **Tree marks.** A small tree mark on a barrier means a decision tree records the decision to use it.

## Read a box's details

Click a box. The panel shows:

- the kind of box and its reference code, and the box it sits on (click that name to go to it);
- its name and badges: effectiveness, status, type and owner on barriers; type and likelihood on threats; type and severity on consequences; and its application tags;
- its framework reference, if it has one;
- its full description, formatted;
- the barriers on a threat or consequence, or the escalation factors on a barrier, each clickable;
- on a barrier, its decision tree (**Open decision tree →**, when it has one) and the response actions linked to it, with **Open in Decision trees →**. See [Barrier decision trees](Barrier-decision-trees).

Double-clicking a box in View only selects it. Press **Esc** or click the empty background to deselect.

## Move from box to box with the arrow keys

In View, the arrow keys move the selection and the panel updates as you go:

- **←** and **→** follow a line from threat to barriers to the top event, and on to the mitigating barriers and the consequence.
- **↑** and **↓** move between rows, picking the nearest box on screen. On a barrier, **↓** steps down through its escalation boxes in the order they are drawn, then on to the next row; **↑** retraces the same steps.
- With nothing selected, any arrow key selects the top event.

The diagram pans to keep the selected box in sight.

## Right-click in View

Right-click a box in View (or press **Shift+F10** for the selected box) for a short menu:

- **Show details** opens the side panel on that box. It is greyed out when the panel is already open.
- **Edit** switches to Edit mode with the box still selected.
- **Open decision tree** appears on a barrier that has a tree, and opens it on the Decision trees page.

## Zoom, pan and fit

- Scroll to zoom in and out around the pointer. Hold **Shift** while scrolling to pan sideways.
- Drag the background to pan.
- **Fit** in the toolbar, or **F**, fits the whole diagram to the screen.
- The **−** and **+** buttons, or the **−** and **+** keys, zoom in steps; the percentage between them shows the zoom.
- **Panel ⟩** (or **\\**) hides or shows the side panel for more room.

Coming back to Diagram from Table fits the diagram to the screen.

## Filter the diagram

Filters help you answer a question, such as "which barriers are weak or not implemented" or "what involves the head end".

1. In **Diagram** and **View**, open **Filter** at the top of the side panel.
2. Click chips to filter. The groups are **Threat type**, **Consequence type**, **Threat likelihood**, **Consequence severity**, **Application**, **Application hosting**, **Barrier owner**, **Barrier status** and **Barrier effectiveness**. Only values used in this bowtie are offered (status and effectiveness always offer all of theirs).
3. Or type in **Search text, owner or reference…** to match names, descriptions, owners and framework references.

How filters combine:

- Chips in the same group are alternatives: **Weak** and **Unknown** together show barriers that are either.
- Different groups must all match.
- Type, likelihood and severity filters hide the threat and consequence lines that don't match.
- The other filters dim the boxes that don't match and hide lines with no match at all, so the matching barriers stand out in their context.
- The hazard and top event always show.

A line under the filters says how many threats and consequences are shown, and **Filter** shows how many filters are on. If nothing matches every filter, the page says so and shows the whole diagram. **Clear filters** (or **Clear** on that line) removes them all.

Filters apply only in Diagram View; switching to Edit or Table shows the whole bowtie again. **Export SVG** and **Export PNG** in View save the filtered diagram as shown.

![View mode with the Filter section open](images/bowtie-view-filters.png)
*View mode with Filter open: non-matching boxes are dimmed and lines with no match are hidden.*

## Search everything

Search looks through the open bowtie, the library and the templates at once. It works in View and Edit, in Diagram and Table.

1. Click **Search** in the toolbar, or press **Ctrl+K** or **/**.
2. Type a few words. Each word must appear in an item's name, description, owner, framework reference or type.
3. Results are grouped under **In this diagram**, **Library** and **Templates**, then by kind. Click a chip such as **Barriers** to see only that kind, and **Show all** under a long group to see the rest.
4. Use **↑** / **↓** and **Enter**, or click a result:
   - **Go to** on a diagram item selects it and flashes it. In Table mode it jumps to its row.
   - **Add** on a library item adds it to the selected box, or as a new threat or consequence. This switches to Edit. A barrier needs a fitting box selected first; the page tells you which.
   - **Show** on a template opens the template list at that card.
5. **Esc** closes the search.

**Highlight N in diagram**, at the bottom of the results, dims everything in the diagram that doesn't match. A bar names the search; click **Clear** on it, or press **Esc**, to undo it.

![Global search results](images/bowtie-search.png)
*Search results grouped by In this diagram, Library and Templates, with type chips at the top.*

## Change what you see without editing

In View you can still change how the bowtie looks. **File ▸ Settings…** has the theme and the **Show** options (barrier type, owner, status badges, hosting, framework references, description summaries, reference codes, application tags, type icons and the legend). These are saved with the bowtie, so mention it if you send the file back. See [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting#choose-what-the-boxes-show).

## Review a bowtie for weak spots

There is no single view that lists every weak spot yet, so a review is done line by line. This is a known gap.

1. In View, read each line from threat to consequence. Look for lines with one barrier, or only weak or unknown barriers.
2. Use **Filter** for **Weak** and **Unknown** effectiveness, or **Not implemented**, **Planned** and **Not set** status.
3. To find barriers with no owner, check the **Owner** column in [Table mode](Bowtie-table-and-Excel).
4. **Present** shows the count of barriers by implementation status on its first page.

**Related:** [For risk stakeholders](For-risk-stakeholders) · [Table and Excel](Bowtie-table-and-Excel) · [Present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint) · [Keyboard shortcuts](Keyboard-shortcuts) · [Concepts and glossary](Concepts-and-glossary)
