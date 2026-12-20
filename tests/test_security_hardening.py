"""Security hardening on all three pages:
script policy  each page's CSP allows only that page's own script, by its SHA-256 hash (no 'unsafe-inline'); the hash
               matches the script, tools/sync_shared.py --check passes, the app runs with no CSP report, an injected
               <script> element and an inline event handler do not run, and a copy of a page whose script changed
               without a new hash does not run at all (what the check guards against)
file size      Open (file picker and the Save/Open dialogs) refuses bowtie and tree files over 8 MB and tabletop files
               over 20 MB with a message that gives both sizes, leaves the open document as it was, and still opens a
               file just under the limit; the scenario file Open and the tabletop's links to a bowtie or trees file
               use the same limits
links          links in descriptions carry rel="noopener noreferrer" and every page sets <meta name="referrer"
               content="no-referrer">
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import ROOT, APP_URL, DTREE_URL, TABLETOP_URL, CHROME, NO_FS_API
import asyncio, base64, hashlib, json, pathlib, re, subprocess, tempfile
from playwright.async_api import async_playwright

PAGES = {'index.html': APP_URL, 'decision-tree.html': DTREE_URL, 'tabletop.html': TABLETOP_URL}
TMP = pathlib.Path(tempfile.mkdtemp(prefix='rs-hardening-'))


def script_hash(html):
    """Independent of tools/sync_shared.py: the one <script>'s text, CRLF as LF, SHA-256, base64."""
    body = re.search(r'<script>(.*?)</script>', html, re.S).group(1).replace('\r\n', '\n').replace('\r', '\n')
    return "'sha256-" + base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode() + "'"


def csp(html):
    return re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]*)"', html).group(1)


def check_static():
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'sync_shared.py'), '--check'], capture_output=True, text=True)
    print('sync_shared --check:', r.stdout.strip()); assert r.returncode == 0, r.stdout + r.stderr
    for p in PAGES:
        html = (ROOT / p).read_text(encoding='utf-8')
        pol = dict(d.strip().split(' ', 1) for d in csp(html).split(';') if d.strip())
        assert 'unsafe' not in pol['script-src'], (p, pol['script-src'])
        assert pol['script-src'] == script_hash(html), (p, pol['script-src'], script_hash(html))
        assert len(re.findall(r'<script\b', html)) == 1, p
        assert '<meta name="referrer" content="no-referrer">' in html, p
        print(p, 'script-src is the hash of its one script, no unsafe-inline, referrer meta present')
    # the tool fixes a drifted hash: change the script, recompute, and the policy follows
    sys.path.insert(0, str(ROOT / 'tools')); import sync_shared
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    changed = html.replace('</script>', '// changed\n</script>', 1)
    fixed = sync_shared.set_hash(changed)
    assert csp(fixed) != csp(html) and script_hash(fixed) in csp(fixed), 'set_hash did not follow the change'
    crlf = sync_shared.set_hash(html.replace('\n', '\r\n'))
    assert csp(crlf) == csp(html), 'a CRLF checkout must keep the same hash'
    print('set_hash follows a changed script; a CRLF copy keeps the same hash')
    # a stale copy: script changed, hash not updated (written next to nothing else, opened from disk)
    stale = TMP / 'stale.html'; stale.write_text(changed, encoding='utf-8')
    return stale.as_uri()


async def toast(pg):
    return await pg.evaluate("() => document.querySelector('#toast').textContent")


def junk(name, size):
    f = TMP / name; f.write_bytes(b' ' * size); return str(f)


async def main():
    stale_url = check_static()
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(accept_downloads=True, viewport={'width': 1400, 'height': 900}); await ctx.add_init_script(NO_FS_API)
        errs = []

        # ---------- script policy ----------
        for page, url in PAGES.items():
            pg = await ctx.new_page(); msgs = []
            pg.on('console', lambda m: msgs.append(m.text)); pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(url); await pg.wait_for_timeout(600)
            ran = await pg.evaluate("() => typeof RS === 'object' && typeof FILELINK === 'object'")
            res = await pg.evaluate("""async () => {
                window.__pwn = 0;
                const s = document.createElement('script'); s.textContent = 'window.__pwn = 1'; document.body.appendChild(s);
                const d = document.createElement('div'); d.setAttribute('onclick', 'window.__pwn = 2'); document.body.appendChild(d); d.click();
                await new Promise(r => setTimeout(r, 200));
                return window.__pwn; }""")
            blocked = [m for m in msgs if 'Content Security Policy' in m and 'script' in m.lower()]
            print(page, 'app script ran', ran, '| injected script and inline handler ran', res, '| CSP reports', len(blocked))
            assert ran and res == 0, (page, ran, res)
            assert len(blocked) == 2, blocked   # exactly the two injected attempts were refused, nothing of the app
            await pg.close()
        pg = await ctx.new_page(); msgs = []; pg.on('console', lambda m: msgs.append(m.text))
        await pg.goto(stale_url); await pg.wait_for_timeout(500)
        ran = await pg.evaluate("() => typeof RS")
        print('stale copy (script changed, hash not): app script ran', ran != 'undefined', '| refused', any('Content Security Policy' in m for m in msgs))
        assert ran == 'undefined' and any('Content Security Policy' in m for m in msgs)
        await pg.close()

        # ---------- file size ----------
        big8, big20 = junk('big.json', 8_400_000), junk('huge.json', 20_500_000)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        before = await pg.evaluate("() => JSON.stringify(D)")
        await pg.set_input_files('#file', big8); await pg.wait_for_timeout(300)
        t = await toast(pg); same = await pg.evaluate("() => JSON.stringify(D)") == before
        print('bowtie Open 8.4 MB:', t, '| document unchanged', same)
        assert '8.4 MB' in t and '8 MB' in t and same
        # just under the limit: a real bowtie file padded with spaces opens
        doc = await pg.evaluate("() => { const d = JSON.parse(JSON.stringify(D)); d.title = 'Padded under limit'; return JSON.stringify(d); }")
        ok = TMP / 'ok.bowtie.json'; ok.write_text(doc + ' ' * (7_900_000 - len(doc)), encoding='utf-8')
        await pg.set_input_files('#file', str(ok)); await pg.wait_for_timeout(800)
        title = await pg.evaluate("() => D.title"); print('bowtie Open 7.9 MB:', title); assert title == 'Padded under limit'
        # the Open dialog path (File System Access API), faked
        async def fsa_open(pg, size):
            return await pg.evaluate("""async (size) => {
                window.showSaveFilePicker = async () => { throw new Error('x'); };
                window.showOpenFilePicker = async () => [{name:'big.json', getFile: async () => new File([new Uint8Array(size)], 'big.json')}];
                await FILELINK.open(); return document.querySelector('#toast').textContent; }""", size)
        t = await fsa_open(pg, 8_400_000); print('bowtie Open dialog 8.4 MB:', t); assert '8.4 MB' in t and await pg.evaluate("() => D.title") == 'Padded under limit'
        # scenario file Open (RS.openFile) uses the same 8 MB limit
        async with pg.expect_file_chooser() as fc: await pg.evaluate("() => RS.openFile()")
        await (await fc.value).set_files(big8); await pg.wait_for_timeout(300)
        t = await toast(pg); print('scenario Open 8.4 MB:', t); assert '8.4 MB' in t
        await pg.close()

        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(500)
        before = await pg.evaluate("() => JSON.stringify(D)")
        await pg.set_input_files('#file', big8); await pg.wait_for_timeout(300); t = await toast(pg)
        print('trees Open 8.4 MB:', t); assert '8.4 MB' in t and await pg.evaluate("() => JSON.stringify(D)") == before
        await pg.set_input_files('#btFile', big8); await pg.wait_for_timeout(300); t = await toast(pg)
        print('trees link bowtie 8.4 MB:', t); assert '8.4 MB' in t
        t = await fsa_open(pg, 8_400_000); print('trees Open dialog 8.4 MB:', t); assert '8.4 MB' in t
        await pg.close()

        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(500)
        before = await pg.evaluate("() => JSON.stringify(X)")
        await pg.set_input_files('#file', big20); await pg.wait_for_timeout(300); t = await toast(pg)
        print('tabletop Open 20.5 MB:', t); assert '20.5 MB' in t and 'the 20 MB' in t and await pg.evaluate("() => JSON.stringify(X)") == before
        await pg.set_input_files('#file', big8); await pg.wait_for_timeout(300); t = await toast(pg)
        print('tabletop Open 8.4 MB (under its 20 MB limit, so it is read):', t); assert 'MB' not in t
        for sel in ['#btFile', '#dtFile']:
            await pg.set_input_files(sel, big8); await pg.wait_for_timeout(300); t = await toast(pg)
            print('tabletop', sel, '8.4 MB:', t); assert '8.4 MB' in t
        t = await fsa_open(pg, 20_500_000); print('tabletop Open dialog 20.5 MB:', t); assert '20.5 MB' in t
        await pg.close()

        # ---------- links ----------
        for url in (APP_URL, DTREE_URL):
            pg = await ctx.new_page(); await pg.goto(url); await pg.wait_for_timeout(300)
            rel = await pg.evaluate("""() => { const d = document.createElement('div'); d.innerHTML = md('See [the guide](https://example.com/guide)');
                const a = d.querySelector('a'); return [a.target, a.rel]; }""")
            print(url.rsplit('/', 1)[-1], 'description link', rel); assert rel == ['_blank', 'noopener noreferrer']
            await pg.close()
        await b.close()
    print('errors', errs)

asyncio.run(main())
