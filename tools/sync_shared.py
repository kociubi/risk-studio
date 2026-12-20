"""Copy the shared scenario workspace code into the three pages, and keep each page's script hash current.

The pages stay single, self-contained files, so shared code is copied in rather than loaded.
Source: shared/workspace.js and shared/workspace.css. Each page holds a copy between markers:
  /*RS-CSS-BEGIN*/ ... /*RS-CSS-END*/        at the end of the page's <style>
  /*RS-SHARED-BEGIN*/ ... /*RS-SHARED-END*/  at the start of the page's main <script>

Each page's Content-Security-Policy allows only that page's own script, by its SHA-256 hash
(script-src 'sha256-...'), not any inline script. Any change to a page's <script>, by hand or by this
tool, changes the hash, so this tool rewrites the hash in the page's CSP meta tag as its last step.

Run after editing a page's script or the shared source:  python tools/sync_shared.py
Check only (used by tests):    python tools/sync_shared.py --check
"""
import base64, hashlib, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ['index.html', 'decision-tree.html', 'tabletop.html']
JS = (ROOT / 'shared' / 'workspace.js').read_text(encoding='utf-8').strip()
CSS = (ROOT / 'shared' / 'workspace.css').read_text(encoding='utf-8').strip()
BLOCKS = [('/*RS-CSS-BEGIN*/', '/*RS-CSS-END*/', CSS, '</style>'), ('/*RS-SHARED-BEGIN*/', '/*RS-SHARED-END*/', JS, '<script>\n')]

def apply(html):
    for begin, end, body, anchor in BLOCKS:
        block = begin + '\n' + body + '\n' + end
        if begin in html:
            html = re.sub(re.escape(begin) + r'.*?' + re.escape(end), lambda m: block, html, count=1, flags=re.S)
        elif anchor == '</style>':
            html = html.replace('</style>', block + '\n</style>', 1)
        else:
            i = html.index('<script>\n') + len('<script>\n')
            html = html[:i] + block + '\n' + html[i:]
    return html

CSP_RE = re.compile(r'(<meta http-equiv="Content-Security-Policy" content="[^"]*?script-src )[^;"]*')

def script_body(html):
    """The text of the page's one inline <script>, as the browser hashes it."""
    if html.count('<script>') != 1 or html.count('</script>') != 1 or re.search(r'<script\s[^>]*>', html):
        raise SystemExit('sync_shared: expected exactly one plain <script> element per page')
    i = html.index('<script>') + len('<script>')
    body = html[i:html.index('</script>', i)]
    return body.replace('\r\n', '\n').replace('\r', '\n')   # the HTML parser turns CRLF and CR into LF before hashing

def script_hash(html):
    return "'sha256-" + base64.b64encode(hashlib.sha256(script_body(html).encode('utf-8')).digest()).decode() + "'"

def set_hash(html):
    if len(CSP_RE.findall(html)) != 1:
        raise SystemExit('sync_shared: expected one CSP meta tag with a script-src')
    return CSP_RE.sub(lambda m: m.group(1) + script_hash(html), html, count=1)

def main():
    check = '--check' in sys.argv
    stale = []
    for p in PAGES:
        f = ROOT / p
        old = f.read_text(encoding='utf-8')
        new = set_hash(apply(old))
        if new != old:
            stale.append(p)
            if not check:
                f.write_text(new, encoding='utf-8')
    if check:
        print('stale (run python tools/sync_shared.py): ' + ', '.join(stale) if stale else 'all pages up to date')
        sys.exit(1 if stale else 0)
    print('updated: ' + ', '.join(stale) if stale else 'nothing to update')

if __name__ == '__main__':
    main()
