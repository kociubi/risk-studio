Risk Studio can use an AI chat tool to write a first draft of a bowtie, a decision tree or a tabletop exercise. There are two ways: **Draft with AI** in the normal pages, which works by copy and paste with any AI chat you already use, and the **AI edition**, which runs inside Claude and asks Claude directly.

Both are for risk profilers. Whatever the AI writes is a first draft, not an assessment: check every box, rating and reference before you rely on it.

## How Draft with AI works

The normal pages never contact an AI and have no network access. Instead, the page writes a prompt for you, you paste it into the AI chat of your choice (Copilot, ChatGPT, Gemini, Claude or any other), and you paste the AI's answer back. The page then checks the answer exactly as if you had opened a file, and builds from it.

Draft with AI is in the File menu in **Edit** mode on each page:

| Page | Menu item | Button that builds |
|---|---|---|
| Bowtie | **File ▸ Draft with AI…** | **Build diagram** |
| Decision trees | **File ▸ Draft a tree with AI…** | **Add tree** |
| Tabletop | **File ▸ Draft an exercise with AI…** | **Build exercise** |

### Your organization's rules come first

Only paste into an AI tool what your organization allows in that tool. The prompt can include the content of the diagram, tree or exercise you have open (see each page below), and that may name internal systems, teams or weaknesses. The dialog reminds you: "Don't include anything confidential your organization doesn't allow in that AI tool."

## Draft a bowtie

1. In Edit mode, choose **File ▸ Draft with AI…**.
2. Under **1 Describe what you need**, describe the risk in a sentence or two, for example the system, the cause you're worried about and the scale.
3. Set the options:
   - **New diagram** or **Improve the open diagram** (shown when the open diagram has threats or consequences).
   - **Category**: **Any**, or a category such as Cybersecurity or Electric Utility - AMI.
   - **Threats** and **Consequences**: about how many of each to ask for.
4. Click **Create prompt**.
5. Under **2 Copy the prompt into Copilot, ChatGPT, Gemini or Claude**, click **Copy prompt** and paste it into your AI chat.
6. Copy the AI's whole answer. Under **3 Paste the AI's reply**, paste it. Text around the JSON is ignored.
7. Click **Build diagram**.

A message says what was built, for example how many threats, consequences and barriers. **Undo** takes you back to what you had.

- A **new diagram** replaces the bowtie on screen. If the open bowtie has changes not saved to a file, you're asked first: **Cancel**, **Save first** or **Replace**.
- **Improve the open diagram** sends your current diagram (names, short descriptions, barrier types, owners, references, effectiveness, status and escalation factors) along with your request, and asks the AI to keep what's good, fix what's wrong and add what's missing. It keeps your theme and display options, hosting choices and custom applications. The prompt asks the AI to keep the effectiveness and status values you already set, because they are your organization's ratings; check that it did.

The prompt asks for new barriers with effectiveness *unknown*, owners as roles (never people's names), and framework references only where they truly apply. Boxes that come back with little or no description get one written for them, from the built-in library where the name matches it.

## Draft a decision tree

1. On the Decision trees page, in Edit mode, choose **File ▸ Draft a tree with AI…**.
2. Describe the incident in step 1.
3. Pick **Bowtie side** (**Mitigation (consequence)** or **Prevention (threat)**) and **Incident type** (**Cyber** or **Outage or physical**).
4. Click **Create prompt**, then **Copy prompt**, and paste it into your AI chat.
5. Paste the whole answer in step 3 and click **Add tree**.

The new tree is added to the open file as one more tree; your other trees stay. **Undo** removes it.

The prompt lists the threats or consequences of the linked bowtie (or of the Bowtie library when no bowtie is linked) so the AI can name the one the tree starts from, and the list of starter actions so it can reuse them. A reused starter action comes into your library with its standard ratings and barrier links. The AI is asked to order actions from least to most drastic, to put a decision before any drastic step, and to give each decision its criteria, the evidence needed and its approver. See [Decision trees: building a tree](Decision-trees-building-a-tree).

## Draft a tabletop exercise

1. On the Tabletop page, in Edit mode, choose **File ▸ Draft an exercise with AI…**.
2. Describe the exercise in step 1: who takes part, how long, and what happens.
3. To change the exercise you have instead of drafting a new one, tick **Change the exercise open now instead of drafting a new one (sends the current plan in the prompt)**.
4. Click **Create prompt**, then **Copy prompt**, and paste it into your AI chat.
5. Paste the whole answer in step 3 and click **Build exercise**.

The answer replaces the plan, but the linked bowtie and trees stay. **Undo** brings back what you had.

The prompt includes the linked bowtie's threat path with how each barrier plays (holds, degraded, fails or left to players), and the linked decision trees with their actions, so decision points can name a tree and options can name its actions. Link the bowtie and trees first (steps 2 and 4 of the plan) for a better draft. Recovery target values the AI suggests are placeholders; check them against your business impact analysis. See [Tabletop: planning an exercise](Tabletop-planning-an-exercise).

## When the answer won't build

If the answer can't be used, the dialog shows a message starting "Could not build it:" and keeps what you pasted.

- **"there's no JSON object in the reply"**: paste the AI's whole answer, not just part of it.
- **"the reply is not valid JSON"**: the answer was cut short or has extra text inside the JSON. Ask the AI: "Return only the JSON object, nothing else." An answer inside a code block is fine.
- **The reply is the wrong kind**, or **has no threats or consequences** (or no tree, or no modules with injects): ask the AI again with the same prompt.

The page remembers what you typed in step 1 and the options you picked, so you can try again without retyping.

The answer is untrusted text. It goes through the same checks as opening a file: only known values are kept, ids are replaced, and text stays text, so an answer can't run code or reach outside the document.

## The AI edition in Claude

The AI edition is a build of all three pages that runs as a Claude artifact, inside the Claude app or claude.ai. It adds **Ask Claude**, which builds or changes a document directly, with no copying and pasting. The offline pages in the repository stay as they are.

### Ask Claude

1. Open the AI edition in Claude and switch to **Edit**.
2. Click **Ask Claude** (the ✦ button in the toolbar), or choose **File ▸ Ask Claude to build or change…**, the first item in the File menu.
3. Choose what Claude should do:
   - Bowtie: **New bowtie from my description** or **Change or extend this bowtie**
   - Decision trees: **New tree from my description** or **Change or extend the tree shown**
   - Tabletop: **New plan from my description (keeps the linked bowtie and trees)** or **Change the exercise open now**
4. Describe the scenario or the change. The example buttons under the box fill it with a sample request (and pick the matching choice).
5. Click **Build with Claude**. Claude's answer shows while it arrives; **Stop** ends it.

Claude's answer is checked like an opened file, then applied in one step. **Undo** (**Ctrl+Z**) brings back what you had. The **Ask Claude** button appears only when Claude is available for the page; if it isn't, the File menu item says so.

### What is sent to Claude

Nothing is sent until you press **Build with Claude**, and it uses your own Claude account.

- Bowtie: your description and, for a change, the diagram without its descriptions. Your hosting choices, settings and custom applications are kept as they are, not taken from the answer.
- Decision trees: your description, the tree shown (for a change), a short list of your actions and the linked bowtie's labels.
- Tabletop: your description, the linked bowtie's threat path, the linked trees' actions and, for a change, the current plan.

### Differences from the offline pages

- **Open** and **Save** use an upload and a download instead of a linked file, so auto-save to a file is off. Saves and exports ask you to confirm the download.
- PDF printing from Present works only in the installed desktop app. In the Claude desktop app, **File ▸ Install as desktop app…** installs it. PowerPoint, Excel, SVG and PNG exports work everywhere.
- Each page's Help has an extra tab about Ask Claude.

### For maintainers: build and publish

The AI edition is built from the offline pages, so every fix to them reaches it the next time it's built.

1. Run `python ai-edition/build.py`. It writes `dist/index.html`, `dist/decision-tree.html` and `dist/tabletop.html`.
2. Test with `python tests/run_all.py ai_edition` (it uses a fake Claude runtime and builds first).
3. Publish the three files as one artifact, with the same names so the page switch works, declaring the `sample`, `downloads` and `desktop` capabilities.

The build removes the offline pages' Content Security Policy, because the artifact host applies its own. Details are in [ai-edition/README.md](https://github.com/kociubi/risk-studio/blob/main/ai-edition/README.md).

**Related:** [Bowtie: building a diagram](Bowtie-building-a-diagram) · [Decision trees: building a tree](Decision-trees-building-a-tree) · [Tabletop: planning an exercise](Tabletop-planning-an-exercise) · [Security and privacy](Security-and-privacy) · [Files and templates](Files-and-templates)
