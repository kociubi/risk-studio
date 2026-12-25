Present mode lays the bowtie out as numbered pages that you can save as a PDF or export as a PowerPoint deck. It is how a risk profiler shares a bowtie with people who don't use Risk Studio, and how a stakeholder walks through one in a meeting. This page also covers the SVG and PNG picture exports in Diagram.

Present works in View and in Edit. It never changes the bowtie.

## Open Present mode

1. Click **Present** in the **Diagram** / **Table** / **Present** switch.
2. The pages appear one under the other. The bar at the top shows how many pages there are and that they are US Letter, with the cover in landscape and the detail pages in portrait.
3. Click **← Back to diagram**, or press **Esc**, to return to where you were.

The bar also has **? Help**, **Export PowerPoint** and **Save as PDF…**.

![Present mode pages](images/bowtie-present.png)
*Present mode: a landscape overview page, then a page for each threat and consequence.*

## What the pages contain

1. **Cover** (landscape): the bowtie's title and today's date, the whole diagram, and counts of threats, consequences and barriers, with how many barriers are implemented, in progress, planned, not implemented and not set.
2. **Hazard & top event**: a close-up of the center of the diagram with a card for each.
3. **One page per threat, then one per consequence**: a close-up of that line with the rest of the diagram dimmed, and a card for the threat or consequence, each of its barriers, and each escalation factor and escalation barrier under them.
4. **Barrier register**: a table of every barrier and escalation barrier with **Code**, **Barrier**, **Side** (Preventive, Mitigating or Escalation), **For** (the threat, consequence or factor it sits on), **Type**, **Owner**, **Effectiveness**, **Status** and **Framework**.

Each card shows the item's reference code and kind, its name, its badges (effectiveness, status, type and owner on barriers; type and likelihood or severity on threats and consequences; application tags), its framework reference and its full description.

When a page's cards or register rows don't fit on one sheet, the rest move to extra pages marked **(continued)**. Every page ends with the bowtie's title and its number, for example "Page 3 of 12".

## Get the pages ready

The pages are built from the bowtie as it is, so a few minutes of preparation pays off:

- **Fill in descriptions.** The cards print each item's full description. With nothing selected in Edit, **Fill missing descriptions** in the panel's **Show** section writes one for every box that has none.
- **Check the Show settings and theme.** The diagram pictures on the pages use the same **Show** options and theme as the diagram (for example owners, status badges, application tags). The cards always list the ratings and descriptions. The **Print (mono)** theme suits a black and white printer.
- **Reference codes** (T1.2, C3) always appear on the Present pages and in the deck, so people can point to a box in a meeting. Turn on **Reference codes (T1.2, C3…)** in **Show** as well if you want the same codes on the diagram and in the table.
- **Rate and assign first.** The cover's status counts and the register show gaps clearly, such as barriers with no owner or no status.

Filters from View don't apply here: Present always shows the whole bowtie.

## Save as PDF

1. In Present, click **Save as PDF…**. The browser's print dialog opens.
2. Choose **Save as PDF** as the printer (in Chrome and Edge, under **Destination**).
3. Turn off headers and footers in the print dialog for a cleaner PDF. The pages already carry their own numbers.
4. Save. The suggested file name comes from the bowtie's title.

The pages are US Letter: the cover prints in landscape, the rest in portrait.

## Export PowerPoint

Click **Export PowerPoint**. The button reads **Exporting…** while it works, then a `.pptx` file named after the bowtie downloads and a message says how many slides it has.

The deck has 16:9 landscape slides with the same content as the pages:

- a cover slide with the whole diagram and the status counts;
- a **Hazard & top event** slide;
- one slide per threat and per consequence. A tall line sits on the left with its cards on the right; a wide, short line goes across the top with its cards in three columns below;
- the **Barrier register** as a table, about 17 rows per slide, continued on more slides as needed.

Diagrams are pictures; titles, cards and the register are editable text and tables, so you can adjust wording in PowerPoint. Cards that don't fit continue on extra slides marked **(continued)**. A single card too long for any slide is shortened, with a note that the full text is in the diagram file. Every slide shows its number, for example "3 / 12".

The deck's register has the same columns as the PDF's except **Framework**.

## Export SVG or PNG from Diagram

For a picture of the bowtie in a report, slide or email, use the export buttons in the toolbar. They show only in **Diagram**, not in Table or Present.

- **Export SVG** saves a scalable vector image. Use it in documents that need to scale or print large.
- **Export PNG** saves a picture at twice the diagram's normal size, so it stays sharp. Use it for slides and email.

Both are named after the bowtie's title and use the current theme and **Show** options. They leave out the editing aids (the dashed **+** buttons and the selection), and they include reference codes when **Reference codes (T1.2, C3…)** is on in **Show**. In View with filters on, they save the filtered diagram as shown.

## Tips

- Send stakeholders the PDF for reading and the PowerPoint deck for a meeting. For a register they can sort and filter, add the Excel export from [Table mode](Bowtie-table-and-Excel#export-to-excel).
- Long descriptions make long pages. If a page runs to several continued pages, shorten the description or split the item.
- In a meeting, use the reference codes on the slides to discuss one barrier at a time, then open the bowtie in View to show its details (see [View, filters and search](Bowtie-view-filters-and-search)).

**Related:** [Table and Excel](Bowtie-table-and-Excel) · [View, filters and search](Bowtie-view-filters-and-search) · [Building a bowtie](Bowtie-building-a-diagram) · [For risk stakeholders](For-risk-stakeholders)
