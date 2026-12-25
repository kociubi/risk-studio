# Standalone bowtie journeys

The Bowtie page (`index.html`) in standalone mode: one bowtie at a time, kept in the browser tab and saved to `.json` files. For the same page in end-to-end mode, see [end-to-end.md](end-to-end.md).

Back to [all journeys](README.md).

## B1 Create a bowtie from scratch

**Risk profiler · Works** · Tests: `blank_and_replace`, `editor_button_rows`, `context_menu`

1. Start from the blank bowtie a new tab opens with, or **File ▸ New blank diagram**.
2. Double-click the hazard and the top event to name them.
3. Add causes and outcomes with **+ Threat** and **+ Consequence** in the toolbar, or the dashed **+** buttons on the canvas.
4. Select a box and use the colored buttons at the top of the panel: a barrier (green), an escalation factor (amber), another threat (blue) or consequence (red). **Tab** adds a child: threat or consequence → barrier → escalation factor → escalation barrier.
5. With a box selected, the panel's library suggests matching threats, barriers and consequences; pick a category or search to narrow it.
6. Fill in each box's details in the side panel (description, likelihood or severity, type, owner, effectiveness, status, applications).

**Result:** a bowtie built by hand, autosaved in the tab until it is saved to a file (X3).

## B2 Create a bowtie from a template

**Risk profiler · Works** · Tests: `template_picker`, `template_descriptions`, `grid_mod_templates`, `data_platform_templates`, `custom_templates`

1. **File ▸ New from template…**
2. Type in **Find a template** to narrow the list (name, top event, hazard, source, category or system, for example *head end*), or browse the categories (Cybersecurity, Electric Utility - AMI, Electric Utility - Grid Modernization, Electric Utility - Other, Enterprise Data Platform, Process safety), and pick a template card. A card with systems to host opens the guided builder (B3) at its top. Your own templates show alongside: **Connect templates folder…** (Chrome and Edge) or **Import template files…** (any browser).
3. The template replaces the open bowtie (X5), and a message says which template started it and that Undo brings the old bowtie back.

**Result:** a complete bowtie with descriptions, owners, application tags and framework references, ready to adjust. A card marked **End-to-end set** also offers **Start end-to-end →** (E1).

## B3 Create a bowtie with the guided builder

**Risk profiler · Works** · Tests: `template_picker`, `builder_hosting_png`, `template_builder_flow`, `scenario_categories`, `grid_mod_builder`

1. **File ▸ Guided builder…**
2. **1 · Scenario:** pick a category and scenario, then set the diagram title, hazard and top event. Picking a scenario fills them; going back to a custom scenario keeps what you typed.
3. **2 · Where are these systems hosted?** Add systems (HES, MDMS, CIS, data platform…), set where each is hosted and whether it matters for availability, security or integrity. These choices are remembered as defaults.
4. **3 · Threats & consequences:** tick which to include.
5. Set **Barriers per line for extra items** and whether to include **Escalation factors**, then **Create bowtie**. A message says what was built and how many systems it was tailored to; Undo brings the old bowtie back.

**Result:** a bowtie tailored to the hosting choices: hosting-driven threats, controls, owners and consequences, with dashed tags for vendor-operated apps and a cloud mark for cloud-hosted ones.

## B4 Create a bowtie with AI

**Risk profiler · Works** · Tests: `ai_draft`, `ai_edition`

1. **File ▸ Draft with AI…** and describe the scenario.
2. Copy the prompt into Copilot, ChatGPT, Gemini, Claude or another chat AI your organization allows.
3. Paste the whole answer back and click **Build diagram**. The answer is checked like an opened file; Undo takes you back.

In the AI edition (a Claude artifact, see X15), **Ask Claude** does the same in one step.

**Result:** a drafted bowtie to review and refine.

## B5 View and navigate a bowtie

**Risk profiler, Risk stakeholder · Works** · Tests: `table_view_toggle`, `zoom_and_desc_toggle`

1. Switch to **View** (read-only).
2. Scroll to zoom, drag to pan, **F** or **Fit** to fit the screen.
3. Click a box, or move from box to box with the arrow keys, to read its details in the side panel. Right-click a box for **Show details** or **Edit**.

**Result:** the bowtie read safely, with nothing changed by accident.

## B6 Filter a bowtie

**Risk profiler, Risk stakeholder · Works** · Tests: `likelihood_and_filters`, `clear_filters`, `filter_panel_state`

1. In **View**, open **Filter** in the side panel.
2. Narrow by likelihood, severity, type, application, hosting, owner, barrier status or effectiveness, or search text. Items that don't match are dimmed.
3. **Clear filters** resets them.

**Result:** only the threats, barriers and consequences that matter for the question at hand stand out.

## B7 Create or edit a bowtie in table view

**Risk profiler · Works** · Tests: `table_mode`, `table_view_toggle`

1. Switch to **Table** and **Edit**.
2. Use the tabs to switch between **Threats & preventive barriers** and **Consequences & mitigating barriers**; hazard and top event are at the top.
3. Each row is one barrier. Type in cells or use the dropdowns; each name cell has buttons to add a barrier or escalation factor, move the row or delete it. **+ Threat** or **+ Consequence** under the table adds a row.
4. Columns follow the panel's **Show** settings.

**Result:** the bowtie entered as a register; the diagram updates live.

## B8 View a bowtie in table view

**Risk profiler, Risk stakeholder · Works** · Tests: `table_view_toggle`

1. Switch to **Table** and **View**.
2. Read the register; click a row to see its full details and formatted description in the side panel.

**Result:** the bowtie read as a register, with nothing editable.

## B9 View and export a presentation

**Risk profiler, Risk stakeholder · Works** · Tests: `presentation_pdf`, `pptx_export`, `page_numbers`

1. Switch to **Present**. The pages are a landscape overview, the hazard and top event, a page per threat and consequence with a zoomed view and barrier details, and a barrier register.
2. **Save as PDF…** and choose Save as PDF as the printer (US Letter), or **Export PowerPoint** for a 16:9 deck with editable text and tables.
3. **← Back to diagram** or **Esc** returns.

**Result:** a numbered PDF or PowerPoint to share or present. Tip: turn on reference codes (T1.2, C3) in **Show** first.

## B10 Open and edit an existing bowtie

**Risk profiler · Works** · Tests: `context_menu`, `owners`, `zoom_and_desc_toggle`

1. **File ▸ Open…** a bowtie `.json` (X4), or keep working on the one in the tab.
2. In **Edit**, select a box and change its details in the side panel: effectiveness, implementation status, barrier type and owner on barriers; likelihood or severity and type on threats and consequences.
3. Right-click a box (or **Shift+F10**) for a quick menu with the same ratings plus add, move, duplicate and delete.
4. Write descriptions in Markdown; the **Edit / Preview** switch shows the formatted text.
5. **Ctrl+Z** undoes any change.

**Result:** an updated bowtie, saved back to the same file with **Ctrl+S** in Chrome and Edge.

## B11 Improve a bowtie with AI

**Risk profiler · Works** · Tests: `ai_draft`

1. **File ▸ Draft with AI…** and tick **Improve the open diagram**.
2. Describe what to change, copy the prompt to your AI, paste the answer back.

**Result:** a revised bowtie that keeps your theme, hosting and existing ratings. Undo brings the old one back.

## B12 Tailor hosting and applications

**Risk profiler · Works** · Tests: `app_tags`, `applications_list`, `app_hosting`, `hosting_options_consistent`, `custom_apps_and_malicious_file`

1. With nothing selected, open **Applications** in the side panel.
2. Set where each application is hosted (utility data center, on-premise OT network, corporate or vendor cloud on Azure, AWS or Google Cloud, SaaS).
3. **+ Add an application** for your own systems; select a box and use **+ apps** to tag it.

**Result:** application tags on every box, with a key, showing which systems are involved and who operates them.

## B13 Manage barrier owners

**Risk profiler · Works** · Tests: `owners`

1. Select a barrier and open its owner field.
2. Pick from the owner list, or **+ New owner** to add one; rename or delete owners in the list.

**Result:** consistent owner names across the bowtie, kept in the browser and in the settings file (X18, X19).

## B14 Search and add from the library

**Risk profiler · Works** · Tests: `global_search`

1. Click **Search**, or press **Ctrl+K** or **/**.
2. Type: results are grouped as In this diagram, Library and Templates, then by type; click a type chip to narrow.
3. Pick a diagram item to select and flash it, a library item to add it to the selected box (or as a new threat or consequence), or a template to open its card. **Highlight in diagram** dims everything that doesn't match.

**Result:** the right item found or added without scrolling the library.

## B15 Export images and a register

**Risk profiler · Works** · Tests: `svg_export_wellformed`, `builder_hosting_png`, `table_excel`

1. In **Diagram**, **Export SVG** (for documents that need to scale) or **Export PNG** (for slides and email).
2. In **Table**, **⤓ Export to Excel**; tick **with long descriptions** to add each item's description.

**Result:** pictures of the diagram and an `.xlsx` workbook with one sheet per side.

## B16 Save a bowtie as a template

**Risk profiler · Works** · Tests: `custom_templates`

1. **File ▸ Save as template…** and name it.
2. To share it, put the template file in a team folder that others connect with **Connect templates folder…**, or send it for **Import template files…**.

**Result:** a reusable template listed next to the built-in ones.

## B17 Fill in descriptions and references

**Risk profiler · Works** · Tests: `template_descriptions`, `stale_descriptions`

1. With nothing selected, use **Fill missing descriptions** in the side panel's **Show** section.
2. Add framework references (CIS v8, NIST CSF 2.0, NERC CIP, NISTIR 7628, IEC 62351, ANSI C12) in each box's details.
3. Turn on reference codes in **Show** for meetings.

**Result:** every box has a description and reference, which the presentation and Excel export carry.

## B18 Review a bowtie for weak spots

**Risk profiler · Partly** · Tests: `likelihood_and_filters`

1. In **View**, read each line from threat to consequence: a line with one barrier, or only red (weak) or gray (unknown) barriers, is a single point of failure.
2. Use **Filter** for weak or unknown effectiveness, barriers not implemented, or missing owners.
3. **Present** shows a count of barriers by implementation status on its first page.

**Result:** a list of weak spots to work on.

**Gap:** no single view gathers single points of failure, weak or unknown barriers, missing owners and, in the target model, barriers that need a decision tree but have none. The profiler checks line by line.
