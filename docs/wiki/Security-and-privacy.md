Risk Studio is built to keep risk information on your own computer. This page explains what it does and doesn't protect, what to be careful with when you share files, and how to report a security problem. The last section is for maintainers who change the code.

## What Risk Studio does with your data

- **No server, no account, no network.** The three pages are HTML files that run entirely in your browser. Nothing you type is uploaded anywhere.
- **No third-party code.** The pages load no libraries, frameworks, web fonts, images from elsewhere, trackers or analytics. Everything is written for this project. See [DEPENDENCIES.md](https://github.com/kociubi/risk-studio/blob/main/DEPENDENCIES.md).
- **Your work lives in two places:** your browser's storage while you work, and the files you save. Exports (PDF, PowerPoint, Word, Excel, SVG, PNG) are made in the page and saved or downloaded by your browser.
- **Links in descriptions** to NIST, CIS, NERC and other sources are citations. Nothing is fetched from them; they open only when you click.

The [AI edition](Draft-with-AI-and-the-AI-edition) is the one exception: it runs inside Claude, and **Ask Claude** sends your request to Claude on your own account when you press **Build with Claude**. The offline pages' **Draft with AI** never contacts an AI; you copy and paste yourself.

## How the pages protect themselves

These protections are built in. You don't need to turn anything on.

- **Content Security Policy.** Each page tells the browser it may make no network requests at all, and may run only its own script, named by its SHA-256 hash. A script or inline event handler that somehow got into the page (for example through a crafted file) is refused by the browser.
- **No referrer.** When you click a link in a description, the page doesn't tell the other site where you came from, and the link opens without access to Risk Studio's page.
- **Every file is checked.** Opened files, templates, settings files, scenario files, hand-overs between pages and AI answers all go through the same checks: fields are type-checked, lengths are capped, only known values are kept, and text is always shown as text. A file can't run code.
- **Size limits.** A file is refused before it's read if it's too large: 8 MB for bowtie, decision trees and scenario files, 20 MB for tabletop files, 1 MB for settings files. Templates in a folder or imported are skipped over 5 MB. This stops a huge file from freezing the tab.
- **Exports keep text as text.** Excel cells are written as plain text, never formulas, and Word, PowerPoint and SVG exports escape what you wrote.

## Browser storage is not encrypted

While you work, Risk Studio keeps your documents in the browser's storage. That storage is not encrypted.

- Anyone who uses your computer while the tab is open can see your work.
- It doesn't protect against malware on your computer.
- Don't put passwords, keys or other secrets in a diagram, tree or exercise.

In Chrome and Edge, every HTML page you open from your disk shares one storage area, so another HTML file you open could read what's there. That's why **Keep work in this tab only** is on by default: your documents, scenarios, templates saved in the browser and AI draft notes are kept in the browser tab you're using, where other tabs and pages can't read them, and they're gone when the tab closes. Settings stay in the browser's storage either way, including the Bowtie page's owners, custom applications and hosting choices, so **owner names remain in the browser after the tab closes** until you use **File ▸ Clear data from this browser…**. Details are in [Settings, storage and your data](Settings-storage-and-your-data).

## Share files carefully

A Risk Studio file is a plain JSON file anyone can open in a text editor. Treat it like any other document that describes your risks and weaknesses.

- **Bowtie files** name your systems, owners, hosting and the barriers that are weak or not in place.
- **Decision tree files** describe how you would respond to an incident, who approves what, and the bowtie they're linked to.
- **Tabletop files** include the facilitator-only **ground truth**, expected actions and notes, plus copies of the linked bowtie and trees. Send players the participant handout or the briefing deck instead; those leave out everything marked facilitator only. See [Tabletop outputs](Tabletop-outputs).
- **Scenario files** hold a whole bowtie, its trees and its exercise.
- **Settings files** (`risk-studio.settings.json`) hold none of your documents, but they can hold your owner names, custom applications and hosting choices. Share them as you would a diagram file.
- **AI tools:** only paste into an AI chat what your organization allows in that tool.

## Report a vulnerability

If you find a security problem in Risk Studio, report it privately through a GitHub security advisory on the repository (the preferred way), or open an issue without exploit details, and the maintainer will follow up there. See [SECURITY.md](https://github.com/kociubi/risk-studio/blob/main/SECURITY.md).

## For maintainers

This section is for people who change the code in the repository.

### Keep the shared code and script hashes in step

The three pages are single, self-contained files. Code shared by all three lives in `shared/workspace.js` and `shared/workspace.css`, and a tool copies it into each page. Because each page's Content Security Policy names its script by hash, any change to a page's script changes the hash.

After you edit a page's `<script>` or anything in `shared/`, run:

```bash
python tools/sync_shared.py
```

It copies the shared code into the pages and rewrites each page's script hash. `python tools/sync_shared.py --check` only reports, and the tests fail when a hash is out of date.

**A page whose hash is stale doesn't run at all**: the browser refuses its script, so the page shows its header but nothing works. If that happens after an edit, run the tool.

### Run the security tests

The tests drive the pages in headless Chromium with Playwright for Python (see [tests/README.md](https://github.com/kociubi/risk-studio/blob/main/tests/README.md) for setup). The security tests are:

```bash
python tests/run_all.py security_xss security_csp_and_bad_files security_tampered_storage custom_apps_and_malicious_file dtree_security tabletop_security security_hardening settings_file
```

They open files with hundreds of hostile strings in every field and check that no script runs, that the policy blocks network requests and injected scripts, that tampered storage and bad files are cleaned or refused, and that over-limit files are refused. `python tests/run_all.py` runs everything.

### Run the static scan

The static scan runs ESLint with security rules (eslint-plugin-no-unsanitized and eslint-plugin-security) over each page's script. It needs Node.js 18 or later.

```bash
cd security && npm ci && sh run-scan.sh
```

It writes `security/eslint-report.json` and prints a count of findings per rule for each page. The latest results and how each finding was triaged are in [security/SCAN-RESULTS.md](https://github.com/kociubi/risk-studio/blob/main/security/SCAN-RESULTS.md).

**Related:** [Settings, storage and your data](Settings-storage-and-your-data) · [Files and templates](Files-and-templates) · [Draft with AI and the AI edition](Draft-with-AI-and-the-AI-edition) · [Troubleshooting and FAQ](Troubleshooting-and-FAQ)
