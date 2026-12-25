Starter trees are ready-made decision trees you can open, use as they are or adapt. The page comes with 46: 15 barrier decision trees and 31 incident playbooks that start from a threat or consequence, for cybersecurity, electric utility operations and an enterprise data platform. Each one names the guidance it was built from. This page lists them all and explains how to open one.

![The Starter trees dialog showing the Barrier decisions category](images/dtree-starter-trees.png)
*File ▸ New from starter tree… lists the starter trees by category.*

## Open a starter tree

This is for risk profilers, in **Edit** (the command is hidden in **View**).

1. Click **File ▸ New from starter tree…**. The **Starter trees** dialog opens.
2. Decide where the tree goes:
   - Leave **Add the tree to the open file instead of starting a new file** unticked to start a new file with just that tree. It replaces the open file. If that file has changes that are not saved to a file, you are asked first (**Cancel**, **Save first** or **Replace**), and Undo brings the old file back.
   - Tick it to add the tree to the open file as one more tree. Its actions join the file's library, reusing actions the file already has.
3. Click a tree's card. Each card shows the tree's name, what it starts from (for example "Barrier: Crisis communications plan" or "Consequence: Customers disconnected without cause"), a short description and its sources.

A file with nothing in it yet (no actions and only a bare trigger) is always replaced, so you aren't left with an empty blank tree beside the starter.

You can also find starter trees with search (**Ctrl+K** or **/**): results in the **Starter trees** group open the dialog at that tree's card.

## What you get

A starter tree arrives complete: its trigger, questions, answers, rated actions, fallbacks and outcomes. It is already linked to the Bowtie library item it starts from, so it matches any bowtie built from the Bowtie templates without linking a file. Some also set the tree's RTO and MTD, for example **AMI head-end system outage** (RTO 8 hours, MTD 3 days, the billing window).

Every barrier starter tree's first decision comes with its criteria, the evidence needed and an approver, ready for **Walk through** and the tabletop.

Once added, the tree is yours: edit, rename or delete it like any other tree. Its key stays the starter tree's id, which is how the Tabletop planner recognises it.

## What reusing starter actions means

Starter trees don't carry their own copies of their actions. They use the page's 130 built-in starter actions, matched by a stable key. When you add a starter tree, each action it uses is copied into your file's library once. If your file already has that action (from another starter tree, or picked from the **Library action** list), the new tree uses the one you already have, with your ratings.

So an action such as "Brief leadership and open an incident bridge" is rated once and shows the same ratings in every tree that uses it. If you change its rating, every tree in the file follows. This also means barrier trees and incident playbooks share their actions: the **Restore from backups** barrier tree uses the same "Restore data from offline backups in priority order" action as the **Ransomware reaches the AMI back office** playbook, and "Work out notification duties with legal counsel" appears in 13 starter trees. Starter actions also bring their links to Bowtie library barriers. See [Action library and ratings](Action-library-and-ratings).

## Barrier decisions

Each of these 15 trees is the decision to use one barrier. They are listed under **Barrier decisions**, and **+ New decision tree** on the Bowtie page uses them when the barrier matches (see [Barrier decision trees](Barrier-decision-trees)).

| Starter tree | Barrier it starts from | Side | Sources |
|---|---|---|---|
| Activate crisis communications | Crisis communications plan | Mitigation | NIST SP 800-61 Rev. 3 |
| Engage legal counsel and regulator liaison | Legal counsel & regulator liaison | Mitigation | NIST SP 800-61 Rev. 3 |
| Regulatory reporting decision | Regulatory reporting & exemption filings | Mitigation | NERC EOP-004-4, DOE OE-417 |
| Customer communications | Customer communications & bill-explanation scripts | Mitigation | Utility customer communications practice |
| Hold affected bills | Billing exception hold & review | Mitigation | Utility billing practice |
| Coordinate with the grid control room | Coordination with grid control room | Mitigation | Utility operations practice |
| Breach notification decision | Breach notification procedure | Mitigation | NIST SP 800-61 Rev. 3, state breach laws |
| Emergency change approval | Change management & approval | Prevention | NIST SP 800-53 CM-3 |
| Approve a bulk meter command | Two-person approval for bulk commands | Prevention | Utility AMI operations practice |
| Notify the cyber insurer | Cyber insurance | Mitigation | Cyber insurance practice |
| Call in the IR retainer | IR retainer / external forensics | Mitigation | NIST SP 800-61 Rev. 3 |
| Restore from backups | Immutable, offline backups | Mitigation | CISA #StopRansomware |
| Revoke credentials and freeze access | Rapid credential revoke, key rotation and access freeze playbook | Mitigation | NIST SP 800-61 Rev. 3 |
| Start a bulk reconnect | Rapid bulk reconnect procedure | Mitigation | Utility AMI operations practice |
| Back-bill after under-billing | Back-billing & revenue recovery process | Mitigation | Utility billing practice |

**Breach notification decision** also fits two other Bowtie library barriers: "Breach / privacy notification playbook (customers, regulators, E-ISAC)" and "Privacy incident response & regulator notification". When you start a tree from either of them on the Bowtie page, this starter tree is used.

## Cybersecurity

Nine incident playbooks.

| Starter tree | Starts from | Sources |
|---|---|---|
| Ransomware: encryption in progress | Consequence: Operations disrupted by ransomware encryption | CISA #StopRansomware, CISA federal playbooks |
| Business email compromise or account takeover | Threat: Compromised credentials in use | CISA federal playbooks |
| Customer data breach | Consequence: Sensitive data exfiltrated or disclosed | FTC Data Breach Response guide |
| Privileged or cloud admin account takeover | Consequence: Attacker persistence & further compromise | CISA federal playbooks |
| DDoS on online services | Consequence: Customer-facing service unavailable | CISA, FBI and MS-ISAC DDoS guide |
| Compromised software update (supply chain) | Consequence: Attacker persistence & further compromise | CISA and NIST, Defending Against Software Supply Chain Attacks |
| Insider data theft | Consequence: Loss of intellectual property | CISA Insider Threat Mitigation Guide |
| Cloud storage exposed to the public | Consequence: Sensitive data exfiltrated or disclosed | AWS GuardDuty guidance, FTC Data Breach Response guide |
| OT or control system compromise | Consequence: Pivot into OT / safety or production impact | CISA, FBI, EPA and DOE OT mitigations, NERC CIP-008-7 |

## Electric Utility

Fifteen playbooks for AMI, metering, SCADA and grid operations.

| Starter tree | Starts from | Sources |
|---|---|---|
| AMI head-end system outage | Consequence: Loss of meter reads and remote operations | NIST SP 800-34 contingency planning |
| Loss of SCADA communications | Consequence: Loss of visibility and control of field devices | NIST SP 800-34, NERC CIP-008-7, EOP-008 |
| Unauthorized remote disconnects | Consequence: Customers disconnected without cause | Common utility practice |
| Contain a compromised MDMS | Consequence: Customers disconnected without cause | Tabletop baseline case; common utility practice |
| Reconnect wrongly disconnected customers | Consequence: Customers disconnected without cause | Tabletop baseline case; common utility practice |
| Defective firmware rollout | Consequence: Meters bricked / non-communicating at scale | Common utility practice |
| Substation physical intrusion | Consequence: Damage to substation equipment | NERC EOP-004-4 |
| Ransomware reaches the AMI back office | Threat: Ransomware in the AMI back office | CISA #StopRansomware; common utility practice |
| Tampered meter firmware image | Threat: Malicious or tampered firmware image | CISA and NIST software supply chain guidance; common utility practice |
| Collector backhaul outage | Consequence: Missed interval reads & data gaps | Common utility practice |
| Suspect meter data reaches billing | Consequence: Inaccurate billing determinants | Common utility practice (VEE) |
| Malicious or faulty meter app | Consequence: Malicious code spreads across the meter fleet | Common practice for distributed intelligence platforms; NIST SP 800-61r3 |
| Unauthorized local meter change | Consequence: Unauthorized meter configuration change | Common utility practice |
| Unsafe DER dispatch | Consequence: Mass DER trip or uncontrolled export | IEEE 1547-2018 autonomous settings; common utility practice |
| Demand response platform fails before a peak | Consequence: Peak not reduced when needed (capacity shortfall) | Common utility practice |

Trees marked "common utility practice" rest on ordinary operating practice because no published playbook was found. Review them with your own operations staff before relying on them.

## Enterprise Data Platform

Seven playbooks for a data lake, lakehouse or warehouse.

| Starter tree | Starts from | Sources |
|---|---|---|
| Data exfiltration from the data platform | Consequence: Customer or usage data breach (PII, interval data) | CISA federal playbooks; FTC data breach guide |
| Exposed or misconfigured data lake storage | Consequence: Customer or usage data breach (PII, interval data) | AWS GuardDuty S3 guidance; FTC data breach guide |
| Sensitive data found unclassified in the platform | Consequence: Privacy regulator fines and state AG actions | NIST SP 800-61r3; CIS Control 3 |
| Insider misuse or compromised analyst account | Consequence: Customer or usage data breach (PII, interval data) | CISA Insider Threat Mitigation Guide |
| Corrupted or poisoned data in the platform | Consequence: Wrong operational or financial decisions from bad data | Common data engineering practice; NIST SP 800-61r3 |
| Ransomware or destruction of the data platform | Consequence: Analytics, reporting and data feeds unavailable | CISA #StopRansomware; NIST SP 800-34 |
| Privacy or CEII violation found in the data platform | Consequence: Privacy regulator fines and state AG actions | FTC data breach guide; NERC CIP-011 |

Where a tree or action rests on published guidance, its description links to the source.

## Other ways starter trees arrive

You don't always have to open the dialog:

- **From a threat or consequence on the Bowtie page.** **Open in Decision trees →** opens the tree that starts from it. When the open file has none but a starter tree does, the page offers it: **Add the starter tree** or **Not now**. A file with nothing in it yet starts with that tree.
- **From a barrier on the Bowtie page.** **+ New decision tree** uses the barrier's starter tree when there is one.
- **In an end-to-end scenario.** The first visit to **2 Decision trees** adds the scenario's starter trees and a barrier starter tree for each matching barrier. See [End-to-end scenarios](End-to-end-scenarios).
- **From the Tabletop planner.** **Open tree ↗** and **Open in Decision trees** can bring an exercise's starter trees onto this page.

## Make your own starter trees

The dialog's **Custom starter trees** section, at the top, lists your own:

1. Build or adapt a tree, then use **File ▸ Save tree as template…**. Give it a **Template name**, a **Category** and an optional description, and click **Save template**. The template keeps the tree shown and the library actions it uses.
2. In Chrome and Edge, **Connect templates folder…** lists every tree template in a folder you choose, such as the repository's `custom-templates` folder or a shared team folder. Saving can write straight into that folder.
3. In any browser, **Import template files…** adds template files, kept in this browser.

A custom starter tree is used like a built-in one. Its actions merge into the file's library by key, so shared starter actions are reused. More in [Files and templates](Files-and-templates).

**Related:** [Barrier decision trees](Barrier-decision-trees) · [Action library and ratings](Action-library-and-ratings) · [Decision trees: building a tree](Decision-trees-building-a-tree) · [Files and templates](Files-and-templates)
