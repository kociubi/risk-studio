In end-to-end mode, a bowtie, its decision trees and its tabletop exercise belong to one **scenario**, and all three pages show that scenario. This page explains the two modes, how to start and manage scenarios, and the 23 ready-made end-to-end sets. It is mainly for risk profilers; stakeholders usually just open a scenario file someone shares (see [Save and share a whole scenario](#save-and-share-a-whole-scenario)).

## Standalone or end-to-end

Every page has a round mode button next to the **Bowtie / Decision trees / Tabletop** switch at the top left.

- **Standalone** (gray, the default): each page keeps its own document. Pages link to each other only when you link them by hand (see [Linking pages by hand](Linking-pages-by-hand)).
- **End-to-end** (purple): the three documents belong to one scenario. The decision trees always link the scenario's bowtie, and the tabletop always uses the scenario's bowtie and trees.

Click the mode button to open **End-to-end or standalone?**, then choose **Turn on end-to-end** (or **Switch to standalone**), **Keep standalone** (or **Keep end-to-end**), or **Cancel**.

Switching modes never deletes anything. Standalone documents and scenarios are stored separately, so you can go back and forth.

## What a scenario is

A scenario is one bowtie with its own decision trees and tabletop exercise, kept together in the browser under a name. You can keep up to 30 scenarios side by side and switch between them. Scenarios live in the browser's storage (in this tab only, with **Keep work in this tab only** on), so save a scenario file to keep or share one.

The Bowtie page is the entry point: a scenario starts there, and the other two pages build their documents from its bowtie.

## Turn on end-to-end with work already open

1. With a bowtie open in standalone mode, click the mode button and **Turn on end-to-end**.
2. The first time, the bowtie open on the Bowtie page becomes your first scenario. Its trees and tabletop come with it when they are about the same bowtie. The page reloads and says "End-to-end is on".

If no bowtie is open yet, the Bowtie page opens its templates so you can pick the scenario's bowtie.

## Start a scenario from an end-to-end set

![Template picker](images/bowtie-template-picker.png)
*Templates marked End-to-end set come with decision trees and a tabletop exercise.*

An end-to-end set is a bowtie template with its decision trees and a ready-made tabletop exercise.

1. On the Bowtie page, **File ▸ New from template…**. Set cards are marked **End-to-end set: bowtie, *n* decision trees, tabletop exercise**. The **Find a template** box narrows the list.
2. In standalone mode, click **Start end-to-end →** on the card. (Clicking the card itself loads the bowtie as an ordinary standalone diagram.) In standalone mode, the Tabletop page's **File ▸ New from starter exercise…** lists the same sets, and picking one does the same.
3. If the set has systems to host (18 of the 23 do), the guided builder opens, titled **Guided builder: new scenario**. Its note says that a new scenario starts, how many decision trees come with it, that a starter tree is added for each of its barriers that has one, and, from standalone, that end-to-end mode turns on. Set where each system is hosted and click **Create bowtie and start scenario**. Sets without systems start straight away.
4. The bowtie opens as a new scenario and the purple bar appears.
5. Click **2 Decision trees**: the first time, the set's trees are there, linked to the bowtie, opening on the set's first tree. After them comes a barrier starter tree for each barrier in the bowtie that has one, linked to that barrier.
6. Click **3 Tabletop**: the first time, the set's ready-made exercise is there, fitted to where the bowtie says systems are hosted.

![Guided builder for a new scenario](images/bowtie-guided-builder.png)
*The guided builder, started from a set: set the hosting, then Create bowtie and start scenario.*

## Start a scenario from any bowtie

In end-to-end mode, start a new scenario on the Bowtie page with any of these:

- **Scenario ▾ ▸ New scenario…** opens the templates titled **Start a new end-to-end scenario: pick its bowtie**. Pick a template, **Blank diagram** or **Guided builder →**.
- **File ▸ New blank scenario** starts one with a blank bowtie, empty decision trees and an empty tabletop.
- **File ▸ New from template…**, **File ▸ Guided builder…** or **File ▸ Open…** with a bowtie about a different top event (see below).

Then open the other pages. The first time you open **2 Decision trees**, it adds the starter trees whose root is a threat or consequence in the bowtie, then a barrier starter tree for each barrier that has one (a blank scenario gets one empty tree). The first time you open **3 Tabletop**, it builds a draft exercise: objectives, roles, modules, draft injects along the threat path, decision points from the trees, and return-to-operations gates. Refine the drafts on each page.

## Bring in a bowtie about a different top event

When you open a template or file in end-to-end mode and its top event differs from the scenario's, the page asks **Start a new scenario?**:

- **Start a new scenario** keeps the current scenario as it is; switch back to it from the scenario list.
- **Replace this scenario's bowtie** puts the new bowtie into this scenario. Its trees and tabletop then follow the new bowtie, and Undo brings the old bowtie back.
- **Cancel** changes nothing.

A bowtie with the same top event, or opened over an empty bowtie, goes into the current scenario without asking. So no scenario mixes two unrelated bowties.

## The purple scenario bar

![End-to-end bar](images/e2e-bar.png)
*The scenario bar: the scenario list, the three pages in order, and the Scenario menu.*

In end-to-end mode, a purple bar under the header on every page shows:

- an **End-to-end** tag
- **Scenario** with a list of your scenarios. Pick one to switch; the page reloads on that scenario.
- the three pages in order: **1 Bowtie → 2 Decision trees → 3 Tabletop**. Each shows a short summary, such as "6 threats, 5 consequences", "4 trees" or "18 timeline items". A page not built yet says "builds from the bowtie when you open it". A filled number means that page has content.
- **Scenario ▾**, the scenario menu

Click a page in the bar to go to it.

## The Scenario ▾ menu

- **New scenario…** starts a scenario. From the Decision trees or Tabletop page it takes you to the Bowtie page to pick the bowtie.
- **Rename…** changes the scenario's name.
- **Save scenario file…** saves the whole scenario to one file.
- **Open scenario file…** opens a scenario file as a new scenario.
- **Delete this scenario…** deletes the scenario (its bowtie, trees and exercise) from this browser. Choose **Cancel**, **Save scenario file first** or **Delete**. Files you saved are not touched. Deleting the last scenario turns end-to-end mode off.
- **Switch to standalone mode** goes back to standalone.

## How the pages follow the scenario

- **Decision trees** always link the scenario's bowtie. The **Bowtie link** section says so and offers **Open the Bowtie page** instead of link buttons; change the bowtie there.
- **Tabletop** always uses the scenario's bowtie and trees. Its Scenario and Decision points steps show **Open the Bowtie page** and **Open Decision trees** instead of link buttons. When the bowtie or trees change, the exercise follows: its threat path, barrier play states and decision point links are kept by stable key.
- On the Tabletop page, **File ▸ New from starter exercise…** becomes **Rebuild this scenario's exercise**: **Build from this scenario** or **Blank exercise**. Undo brings back the old one.

Each page's own File menu still saves and opens just that page's document.

## Switch scenarios

Pick a scenario in the bar's **Scenario** list. Every page follows: moving to another page shows the same scenario. With **Keep work in this tab only** turned off (in **File ▸ Settings…**), other open tabs follow too. With it on, each tab has its own scenarios.

## Save and share a whole scenario

1. **Scenario ▾ ▸ Save scenario file…** writes one `.scenario.json` file with the bowtie, the trees and the exercise. In Chrome and Edge you choose where; other browsers download it.
2. To open it on another computer or for a colleague, use **Scenario ▾ ▸ Open scenario file…**, or **File ▸ Open…** on any page (this also works in standalone mode, and turns end-to-end on).

Opening a scenario file adds it as a new scenario, so nothing you have is replaced. It sets every page to **View** (the Table area stays Table), so a reader can't change shared work by accident. Choose **Edit** to change it. Scenario files can be up to 8 MB.

## Go back to standalone

**Scenario ▾ ▸ Switch to standalone mode**, or the mode button. Each page shows its standalone document again, and your scenarios stay in the browser for next time.

## The 23 end-to-end sets

Each set is a bowtie template, its decision trees (plus barrier starter trees) and a ready-made exercise. "Builder" means the set opens the guided builder to set hosting first.

| Area | Bowtie template | Tabletop exercise | Trees | Builder |
|---|---|---|---|---|
| Cybersecurity | Ransomware | Ransomware in corporate IT | 2 | No |
| Cybersecurity | Business email compromise | Business email compromise and payment fraud | 1 | No |
| Cybersecurity | Privileged account takeover | Cloud administrator account takeover | 2 | No |
| Cybersecurity | Supply chain compromise | Compromised software update from a trusted supplier | 1 | No |
| Cybersecurity | OT / ICS historian compromise | Intrusion reaches the operations network | 2 | No |
| AMI | MDMS compromise: bulk remote disconnects | MDMS compromise: unauthorized remote disconnects (the baseline starter) | 3 | Yes |
| AMI | Head-end system outage | Ransomware takes down the AMI head-end | 2 | Yes |
| AMI | Defective firmware rollout | Tampered meter firmware | 2 | Yes |
| AMI | Cellular backhaul unavailable | Regional collector backhaul outage | 1 | Yes |
| AMI | Meter data integrity | Manipulated meter data reaches billing | 1 | Yes |
| AMI 2.0 | Malicious or faulty meter app | Malicious app on smart meters (AMI 2.0) | 1 | Yes |
| AMI 2.0 | Manual meter access & reprogramming | Unauthorized meter changes through the optical port | 1 | Yes |
| Grid modernization | DERMS dispatch & DER control | Unsafe DER dispatch through an aggregator | 1 | Yes |
| Grid modernization | Loss of SCADA communications | Loss of SCADA communications | 2 | Yes |
| Grid modernization | Substation physical intrusion | Physical attack on a substation | 1 | Yes |
| Grid modernization | Demand response event failure | Demand response platform fails before a peak | 1 | Yes |
| Data platform | Bulk data exfiltration from the data platform | Bulk data exfiltration from the enterprise data platform | 2 | Yes |
| Data platform | Misconfigured storage or access exposes lake data | Misconfigured storage exposes data lake contents | 1 | Yes |
| Data platform | Sensitive data held without classification | Sensitive data found in the platform without classification | 1 | Yes |
| Data platform | Insider or compromised account misuses platform access | Insider or compromised account misuses data platform access | 2 | Yes |
| Data platform | Corrupted or poisoned data drives wrong decisions | Corrupted or poisoned data drives wrong decisions | 1 | Yes |
| Data platform | Ransomware or destruction of the data platform | Ransomware or destruction of the enterprise data platform | 2 | Yes |
| Data platform | Privacy or CEII violation from the data platform | Privacy or CEII violation from the data platform | 1 | Yes |

The content is generic, written from public guidance (FEMA HSEEP, CISA Tabletop Exercise Packages, NIST SP 800-61r3, 800-84 and 800-34, NERC GridEx lessons, NERC CIP-008 and EOP-004). Recovery target values are placeholders for your business impact analysis.

## Hosting changes the exercise

Where the guided builder says systems are hosted shapes the exercise built for the scenario. A vendor-hosted or SaaS system adds a vendor manager role, a vendor objective, a vendor assurance stage and, in most exercises, a vendor inject (in some, followed by a decision on cutting the vendor connection). A corporate cloud system adds a cloud administrator role and a cloud tenant inject. On premises adds an inject about shared infrastructure and backups. Details are in [Tabletop planning an exercise](Tabletop-planning-an-exercise#hosting-aware-content).

**Related:** [Linking pages by hand](Linking-pages-by-hand) · [Tabletop planning an exercise](Tabletop-planning-an-exercise) · [Barrier decision trees](Barrier-decision-trees) · [Files and templates](Files-and-templates) · [Settings, storage and your data](Settings-storage-and-your-data)
