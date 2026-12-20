# Security

Risk Studio is a set of HTML pages that run entirely in your browser. It has no server, no account, no third-party code and no network access: its Content Security Policy blocks every outgoing request. Diagrams are kept in your browser's local storage and in the JSON files you save. Local storage is not encrypted, and in Chrome and Edge every page opened from disk shares it. By default Risk Studio keeps your work in the browser tab instead (**File ▸ Keep work in this tab only**), where other tabs and pages can't read it.

- **Latest scan and test results:** [security/SCAN-RESULTS.md](security/SCAN-RESULTS.md)
- **Run the static scan:** `cd security && npm ci && sh run-scan.sh`
- **Run the security tests:** `python tests/run_all.py security_xss security_csp_and_bad_files security_tampered_storage custom_apps_and_malicious_file dtree_security tabletop_security`
- **Dependencies:** [DEPENDENCIES.md](DEPENDENCIES.md)

## Reporting a vulnerability

Please open a [GitHub security advisory](../../security/advisories/new) (preferred) or an issue without exploit details, and we will follow up there.
