# Security

Risk Studio is a set of HTML pages that run entirely in your browser. It has no server, no account, no third-party code and no network access: its Content Security Policy blocks every outgoing request. Diagrams are kept in your browser's local storage and in the JSON files you save. Local storage is not encrypted, and in Chrome and Edge every page opened from disk shares it. By default Risk Studio keeps your work in the browser tab instead (**File ▸ Keep work in this tab only**), where other tabs and pages can't read it. Settings stay in the browser's local storage either way: display options, view choices, auto-save, and the Bowtie page's owners, custom applications and hosting choices, so owner names remain there after the tab closes until you use **Clear data from this browser…**.

Each page's Content Security Policy allows only that page's own script, named by its SHA-256 hash, so no injected script or inline event handler can run; `python tools/sync_shared.py` rewrites the hashes after any change to a page's script, and the tests fail when one is out of date. Pages send no referrer. Opened files are size-limited (8 MB for bowtie, trees and scenario files, 20 MB for tabletop files, 1 MB for settings files), and settings files (**File ▸ Settings… ▸ Load settings from a file…**) are checked field by field like any other opened file. A settings file can hold your owner names, custom applications and hosting choices, so share it as you would a diagram file.

- **Latest scan and test results:** [security/SCAN-RESULTS.md](security/SCAN-RESULTS.md)
- **Run the static scan:** `cd security && npm ci && sh run-scan.sh`
- **Run the security tests:** `python tests/run_all.py security_xss security_csp_and_bad_files security_tampered_storage custom_apps_and_malicious_file dtree_security tabletop_security security_hardening settings_file`
- **Dependencies:** [DEPENDENCIES.md](DEPENDENCIES.md)

## Reporting a vulnerability

Please open a [GitHub security advisory](../../security/advisories/new) (preferred) or an issue without exploit details, and we will follow up there.
