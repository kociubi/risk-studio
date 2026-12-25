import os, sys, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, NO_FS_API, SAMPLE
import asyncio
from playwright.async_api import async_playwright
# File > About Risk Studio… on all three pages: version and release date (semantic, one source, match the top CHANGELOG.md entry),
# copyright, saved files carry appVersion, links to the user guide (wiki), the repository and the LICENSE file. No license name is hard-coded in the dialog.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

async def main():
    log = open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read()
    m = re.search(r'^## (\d+\.\d+\.\d+) - (\d{4})-(\d\d)-(\d\d)$', log, re.M); top = m.group(1)
    MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December']
    released = f'{MONTHS[int(m.group(3)) - 1]} {int(m.group(4))}, {m.group(2)}'   # the top CHANGELOG entry's date
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        versions = set()
        for url in (APP_URL, DTREE_URL, TABLETOP_URL):
            pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(url); await pg.wait_for_timeout(300)
            await pg.click('#bFile'); await pg.click('#bAbout'); await pg.wait_for_selector('#aboutDone')
            assert await pg.text_content('#mTitle') == 'About Risk Studio'
            v = await pg.text_content('#aboutVer'); versions.add(v)
            assert re.fullmatch(r'\d+\.\d+\.\d+', v), v
            assert await pg.text_content('#aboutDate') == released, (await pg.text_content('#aboutDate'), released)
            assert await pg.text_content('#aboutCopy') == 'Copyright 2026 Ben Kociubinski'
            hrefs = await pg.evaluate("() => [...document.querySelectorAll('#mBody a')].map(a => [a.href, a.rel])")
            assert [h for h, _ in hrefs] == ['https://github.com/kociubi/risk-studio/wiki', 'https://github.com/kociubi/risk-studio', 'https://github.com/kociubi/risk-studio/blob/main/LICENSE'], hrefs
            assert all('noopener' in r for _, r in hrefs)
            body = await pg.text_content('#mBody'); assert 'MIT' not in body and 'Apache' not in body
            await pg.click('#aboutDone'); assert await pg.evaluate("document.getElementById('modal').hidden")
            # saved files record the app version next to their own format version
            async with pg.expect_download() as dl: await pg.click('#bFile'); await pg.click('#bSaveAs')
            d = await dl.value; import json; j = json.load(open(await d.path(), encoding='utf-8'))
            assert j['appVersion'] == top and j['version'] == 1, (j.get('appVersion'), j.get('version'))
            assert not errs, errs; await pg.close()
        assert versions == {top}, (versions, top)
        print('about ok', versions)
        await b.close()
asyncio.run(main())

# LICENSE names the same copyright holder as the About dialog
assert 'Copyright (c) 2026 Ben Kociubinski' in open(os.path.join(ROOT, 'LICENSE'), encoding='utf-8').read()
