This page is for risk profilers. It explains every field you set on a bowtie's boxes: barrier ratings and owners, threat likelihood, consequence severity, types, escalation factors, application tags and hosting. It also covers the decision tree links on a barrier and the **Show** options that decide what the boxes display.

All of this is done in **Diagram** with **Edit** on. Select a box and its fields appear in the side panel; press **\\** or click **Panel ⟩** if the panel is hidden. The panel's title names the kind of box (for example **Preventive barrier**), and a line under it says which box it sits on. Most rating fields are also in the right-click menu (see [Building a bowtie](Bowtie-building-a-diagram#use-the-right-click-menu)).

![A barrier selected in Edit with its panel](images/bowtie-diagram-edit.png)
*A barrier selected in Edit: effectiveness, implementation status, type, owner and framework reference in the panel.*

## Rate a barrier's effectiveness

Under **Effectiveness**, click one of the chips:

- **Effective** (green)
- **Adequate** (yellow)
- **Weak** (red)
- **Unknown** (gray), the starting value for new barriers and for every barrier in a template

The colored strip on the left of the barrier box shows the rating, so weak and unknown barriers stand out on the diagram. Tick **Effectiveness legend** in **Show** to print a key on the diagram.

## Set implementation status

Under **Implementation status**, pick **Not set**, **Implemented**, **In progress**, **Planned** or **Not implemented**.

- A round badge at the top right of the box shows the status: a tick for implemented, a half circle for in progress, three dots for planned and a cross for not implemented.
- A barrier that is **Planned** or **Not implemented** gets a dashed outline in the status color, because it is not in place yet.
- The badges and dashed outlines show only while **Implementation status badges** is ticked in **Show**.

With nothing selected, the panel's **Implementation status** bar and the line under it show the share implemented and how many barriers have each status. The **Present** cover page shows the same counts.

## Set the barrier type

Pick a **Type**: **Hardware**, **Software / automation**, **Behavioral**, **Procedural**, **Organizational**, **Passive** or **Active**, or leave it empty (**—**). The type shows on the box while **Barrier type** is ticked in **Show**. A line that relies on one kind of barrier is weaker than one with a mix.

## Assign a barrier owner

Every barrier should have an owner.

1. Select the barrier and open the **Owner** list.
2. Pick an owner, or choose **—** for none.
3. To add one that isn't in the list, open **+ New owner**, type the name and click **Add & assign**.

The owner list starts with common utility roles (for example **AMI operations**, **Security operations (SOC)**, **Vendor**). Owners used in a bowtie you open are added to the list automatically.

To manage the list, select nothing and open the **Owners** section in the panel:

- Edit a name in place to rename it. Every barrier in this bowtie with the old name gets the new one.
- Click **×** to remove an owner from the list and clear it from the barriers in this bowtie.
- Type a name in **New owner** and click **Add**.

The owner list is a setting, so it stays in this browser even with **Keep work in this tab only** on, until you use **File ▸ Clear data from this browser…**. You can share it with colleagues through **File ▸ Settings…** (save settings to a file); see [Settings, storage and your data](Settings-storage-and-your-data).

## Add a framework reference

Type the control reference in **Framework reference (e.g. CIS 6 · PR.AA)**. Library barriers come with one (CIS v8, NIST CSF 2.0, NERC CIP, NISTIR 7628, IEC 62351, ANSI C12). It shows on the box while **Framework references (CIS / NIST / NERC)** is ticked in **Show**, in the **Framework ref.** column in Table mode, and in the Present barrier register.

## Use reference codes

Tick **Reference codes (T1.2, C3…)** in **Show** to put short codes on every box: **H** for the hazard, **TE** for the top event, **T1** and **C1** for threats and consequences, **T1.2** for the second barrier on T1, and **T1.2-E1** and **T1.2-E1.1** for escalation factors and their barriers. Codes follow the order of the boxes, so they change when you move or delete boxes. They also add a **Ref** column in Table mode and the Excel export. The Present pages always show them.

## Set a threat's likelihood and type

Select a threat:

- **Likelihood**: **Not set**, **Rare**, **Unlikely**, **Possible**, **Likely** or **Almost certain**. It shows as a colored pill on the box.
- **Threat type (one primary)**: **People**, **Software**, **Hardware**, **Environment**, **Third party** or **Process**, or **None**. Hover a chip to see what it covers. The type shows as a small icon at the top right of the box.

Defaults: threats from a template, the guided builder or the library come with a typical likelihood for that threat (**Possible** where there is no better guess), and with a type. A threat you add by hand starts with likelihood **Not set** and no type. Once you give it a real name, Risk Studio picks a type from the name (you can change it, and a type you set to **None** stays None). Set the likelihood yourself.

## Set a consequence's severity and type

Select a consequence:

- **Severity**: **Not set**, **Low**, **Medium**, **High** or **Critical**. It shows as a colored pill on the box.
- **Consequence type (one primary)**: **Financial**, **Legal / regulatory**, **Reputational**, **Operational**, **Customer**, **Safety**, **Privacy / data** or **Environmental**, or **None**.

Library and template consequences come with a severity and type; a consequence you add by hand starts with severity **Not set**, and gets a type from its name once you rename it.

The icons for both kinds of type show while **Threat & consequence type icons** is ticked in **Show**, and a key appears under the diagram.

## Add escalation factors and escalation barriers

An escalation factor is a condition that makes a barrier fail; an escalation barrier keeps that from happening.

1. Select a barrier and click **+ Escalation factor** (or press **Tab**). The factor hangs under the barrier with a dashed amber arrow.
2. With the factor selected, click **+ Escalation barrier** (or press **Tab**).
3. Rate the escalation barrier like any barrier: effectiveness, implementation status, type, owner and framework reference.

The library suggests factors that fit the selected barrier, and barriers that fit the selected factor. Escalation barriers count in the panel's summary and in the barrier register.

## Tag boxes with applications

Application tags show which systems a box involves.

1. Select a box (any kind, including the hazard and top event).
2. Under **Applications involved**, click a code to tag the box; click it again to remove it. Codes are grouped as **Electric utility**, **Enterprise IT & security** and **Your applications**.

The hint under the codes names what is tagged. Tags show on the boxes while **Application tags & key** is ticked in **Show**, and a key under the diagram lists every application used. In Table mode, click the apps cell to tag from the panel.

## Set where applications are hosted

With nothing selected, open the **Applications** section of the panel. Each application has its own row with a count of how many boxes use it in this bowtie.

1. Use the drop-down on the application's row to set where it is hosted for this bowtie, or **Hosting not set**.
2. The choices depend on the application. Servers and platforms offer **On-premise (utility data center)**, **On-premise OT network (control center)**, **Corporate cloud** (Azure, AWS or Google Cloud), **Vendor data center**, **Vendor cloud** (Azure, AWS or Google Cloud) and **Third-party SaaS**. Networks and field tools have their own options, such as **Public cellular carrier** or **Contractor-owned devices**. Meters and grid field devices have none.

What hosting changes on the diagram:

- A vendor-operated or third-party-operated application gets a dashed tag.
- A cloud-hosted application gets a small cloud mark (☁).
- The key under the diagram reads **Applications involved & where they are hosted** and names each one's hosting.
- In View, the **Filter** section offers **Application hosting**.

Turn off **Hosting on application tags** in **Show** to hide all of this. Setting hosting here changes the tags and key only; it doesn't add or change threats and barriers. To tailor the content to hosting, use the guided builder.

## Add your own applications

1. Open **+ Add an application** (in the **Applications** section, or under a box's **Applications involved**).
2. Enter a short **Code** (up to 8 characters, for example GIS), a **Name** and a **Color**.
3. Click **Add**, or **Add and tag this box** when a box is selected.

Your applications are kept in this browser and written into each bowtie file that uses them, so the file opens correctly elsewhere. They can also travel in a settings file. The **×** on a custom application's row removes it from the list and from every box in this bowtie. Built-in applications can't be removed.

## How the guided builder tailors to hosting

When you set hosting in **File ▸ Guided builder…** (see [Building a bowtie](Bowtie-building-a-diagram#use-the-guided-builder)), the new bowtie is tailored to it:

- **Controls fit the hosting.** Generic controls are swapped for versions that suit where the system runs. For example, a high-availability head end becomes "Vendor-provided high availability with uptime SLA" when the head end is vendor-hosted, or "Zone-redundant deployment (availability zones)" in your own cloud. The type and framework reference change with it, and the description says how it was tailored.
- **Owners fit the hosting.** Barriers for a vendor-hosted system are owned by that vendor (or the carrier or contractor), corporate cloud by the utility cloud team, the OT network by the utility OT team, and the rest by the utility.
- **Hosting adds threats.** Depending on what each system **Matters for**, the builder adds threats that exist because of where it lives, such as a cloud region outage, a vendor administrator misusing access or a vendor changing the system without utility testing. Each has its own barriers and says why it was added. Connected systems hosted in different places also add an integration failure threat.
- **Hosting adds recovery and consequences.** When a system matters for availability, the first consequence can get a recovery barrier that matches its hosting. Vendor-hosted systems that matter for security add "Breach at a hosting vendor exposes utility data"; cloud-hosted data systems can add "Customer data processed outside approved jurisdiction".
- **Template threats that depend on hosting** (marked **Only if** in the builder) are included only when your hosting fits.

The hosting choices are saved in the bowtie, so its tags show dashed and cloud marks straight away.

## See and open a barrier's decision tree

A barrier tree records the decision whether to use a barrier: the criteria, the choices and, when a person decides, who approves. The panel of a barrier or escalation barrier has a **Decision tree for this barrier** section:

- If no tree starts from the barrier yet, it says so. In Edit, **+ New decision tree** opens the Decision trees page with a first draft of the decision, or with the barrier's starter tree when the library has one. You can also right-click the barrier and pick **New decision tree**.
- If a tree starts from the barrier, it is named there, and **Open decision tree →** opens it. A small tree mark appears at the bottom right of the barrier's box. This works in View too.

Under it, **Response actions (decision trees)** lists the library actions linked to this barrier and the trees that use them. **Open in Decision trees →** opens the Decision trees page filtered to those actions. A threat or consequence shows a **Decision trees** section instead, listing trees that start from it.

These sections read the decision trees kept in this browser tab, so they reflect the trees open on the Decision trees page. See [Barrier decision trees](Barrier-decision-trees) and [Linking pages by hand](Linking-pages-by-hand).

## Choose what the boxes show

With nothing selected in Edit, the panel shows the bowtie's **Title**, its **Theme** (**Light**, **Dark**, **Ocean** or **Print (mono)**) and the **Show** section. The same options are in **File ▸ Settings…**, which also works in View.

- **Barrier type**
- **Barrier owner**
- **Implementation status badges**
- **Hosting on application tags**
- **Framework references (CIS / NIST / NERC)**
- **Description summaries on boxes**
- **Reference codes (T1.2, C3…)**
- **Application tags & key**
- **Threat & consequence type icons**
- **Effectiveness legend**

Show settings are saved with the bowtie. They also decide the columns in Table mode and the Excel export, and the diagram pictures on the Present pages.

![The Settings dialog](images/settings-dialog.png)
*File ▸ Settings… holds the theme and Show options together with saving and storage settings.*

Further down the panel, **Summary** counts threats, consequences, barriers, escalation factors and **Barriers rated weak**.

**Related:** [Building a bowtie](Bowtie-building-a-diagram) · [View, filters and search](Bowtie-view-filters-and-search) · [Barrier decision trees](Barrier-decision-trees) · [Settings, storage and your data](Settings-storage-and-your-data) · [Concepts and glossary](Concepts-and-glossary)
