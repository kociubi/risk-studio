Table mode shows the same bowtie as a register: one row per barrier, grouped under its threat or consequence. Risk profilers can build or edit a whole bowtie here, and stakeholders can read it as a list. **⤓ Export to Excel** turns it into a workbook you can send to anyone.

The table and the diagram are the same document. A change in one shows in the other straight away.

## Open Table mode

Click **Table** in the **Diagram** / **Table** / **Present** switch in the toolbar. The **View** / **Edit** switch works here too, and it stays the same when you move between Diagram and Table:

- **View**: the table is read-only text. Click a row to read its full details and formatted description in the side panel.
- **Edit**: type in cells, use the drop-downs, and add, move or delete rows.

The diagram's zoom buttons, **Fit**, **+ Threat**, **+ Consequence**, **Export SVG** and **Export PNG** are hidden in Table mode. Search (**Ctrl+K**) still works: picking a diagram item jumps to its row.

![Table mode](images/bowtie-table.png)
*Table mode: the hazard and top event at the top, the two side tabs, and one row per barrier.*

## How the table is laid out

- **Hazard** and **Top event** are at the top. In Edit you can type in them.
- Two tabs switch between **Threats & preventive barriers** and **Consequences & mitigating barriers**. Each tab shows how many threats or consequences it has.
- Column groups run left to right: the threat (or consequence), its barrier, and, when shown, the **Escalation factor** and its **Escalation barrier**.
- Each row is one barrier (or one escalation barrier). A threat or consequence cell spans all of its barriers, and an escalation factor spans its escalation barriers.
- A threat or consequence with no barriers shows **No barriers yet**.

Untick **Escalation factors** next to the tabs for a narrower table with only threats, consequences and their barriers. The page remembers your choice.

## Choose the columns

The columns follow the **Show** settings in the side panel (with nothing selected, in Edit) or in **File ▸ Settings…**:

| Column | Shown for | When |
|---|---|---|
| **Ref** | every item | **Reference codes (T1.2, C3…)** is ticked |
| Name | every item | always |
| **Type** | threats and consequences | **Threat & consequence type icons** is ticked |
| **Likelihood** / **Severity** | threats / consequences | always |
| **Barrier type** | barriers and escalation barriers | **Barrier type** is ticked |
| **Owner** | barriers and escalation barriers | **Barrier owner** is ticked |
| **Effectiveness** | barriers and escalation barriers | always |
| **Status** | barriers and escalation barriers | **Implementation status badges** is ticked |
| **Framework ref.** | barriers and escalation barriers | **Framework references (CIS / NIST / NERC)** is ticked |
| **Apps** | every item | **Application tags & key** is ticked |
| **Description** | every item | **Description summaries on boxes** is ticked |

Turn on reference codes, framework references or description summaries to see those columns; turn off barrier type or owner to hide them.

## Read the table in View

In View, values show as plain text with their colors. Click any cell to select that item and read its details in the side panel: badges, framework reference, full formatted description, and its decision tree links. Click the hazard or top event at the top to read those. The table never changes in View.

This is a quick way to check, for example, that every barrier has an owner and a status: scan down the **Owner** and **Status** columns.

## Build or edit the bowtie in the table

Switch to **Edit**. Then:

1. Type directly in a name cell. Press **Enter** to finish a name; **Tab** moves to the next cell.
2. Pick values from the drop-downs: type, likelihood, severity, barrier type, owner, effectiveness and status. Type a framework reference in its cell.
3. Use the buttons in each name cell:
   - **+ Barrier** on a threat or consequence adds a preventive or mitigating barrier;
   - **+ Factor** on a barrier adds an escalation factor (shown while **Escalation factors** is ticked);
   - **+ Barrier** on an escalation factor adds an escalation barrier;
   - **↑** and **↓** move the row up or down;
   - **✕** deletes it, with everything under it.
4. Click **+ Threat** or **+ Consequence** under the table to add a new row on the open tab. The new name cell is ready to type in.

Every change updates the diagram at once and can be undone with **Ctrl+Z** (or **↶ Undo**). The owner drop-down uses the same owner list as the diagram; to add an owner, use **+ New owner** in the side panel (see [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting#assign-a-barrier-owner)).

## Use the side panel from the table

In Edit, clicking a cell opens just what you need in the side panel:

- the **Apps** cell (it reads **+ apps** when empty) opens the application picker, so you can click codes to tag that item, and opens the panel if it was hidden;
- any other cell opens the item's description editor.

Buttons at the top of the panel switch between **Description**, **Applications** and **All fields**. **All fields** shows the same panel as in Diagram Edit, with every field, the library and the decision tree links.

## Export to Excel

**⤓ Export to Excel**, next to the tabs, downloads an `.xlsx` workbook of the whole bowtie, whichever tab is open. It works in View and Edit.

The workbook has:

- two sheets, **Threats & preventive** and **Consequences & mitigating**;
- the diagram title, hazard and top event at the top of each sheet;
- the same columns as the table on screen, with the threat, consequence and escalation factor cells merged across their rows, as on screen;
- header rows that stay in place while you scroll.

Tick **with long descriptions** before you export to add each item's full description as a **Long description** column. That checkbox decides the description column in Excel, whatever **Description summaries on boxes** says. The workbook follows the **Escalation factors** checkbox too, so untick it for a shorter register.

The file is named after the bowtie's title, ending in `-table.xlsx`. Cell text goes in as plain text, never as formulas. Stakeholders can open it in Excel without Risk Studio.

## Tips

- Building in the table is often faster than in the diagram when you start from a list, such as an existing risk register.
- Turn on **Reference codes** before you export, so the register and the diagram use the same codes (T1.2, C3) in a meeting.
- **Fill missing descriptions** (in the panel's **Show** section, with nothing selected, in Edit) gives every row a description before you export with long descriptions.

**Related:** [Building a bowtie](Bowtie-building-a-diagram) · [Barriers, owners, apps and hosting](Bowtie-barriers-owners-apps-and-hosting) · [View, filters and search](Bowtie-view-filters-and-search) · [Present, PDF and PowerPoint](Bowtie-present-PDF-and-PowerPoint)
