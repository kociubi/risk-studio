import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, NO_FS_API, default_storage
import asyncio
from playwright.async_api import async_playwright
# Moving between pages must never show (or save into) an empty browser storage.
# Headless Chromium on file:// pages sometimes gives the page it navigates to an empty, separate localStorage, while
# sessionStorage is intact and the real storage is untouched; whatever that page saves is lost, and one reload shows the
# real storage again (see security/SCAN-RESULTS.md, section 9). This test fakes that empty storage once, on the next page
# load, and checks that each page reloads itself and shows the work instead of a blank document. The first page of a
# tab, which can't tell that storage from a new browser, reloads once to check when it finds the storage empty.
FAKE_EMPTY = """
(() => {
  const n = +sessionStorage.getItem('test.fakeEmpty') || 0; if (n < 1) return;   // fake an empty storage on the next n page loads
  sessionStorage.setItem('test.fakeEmpty', String(n - 1));
  const m = new Map([['other.app', '1']]);   // not always empty: an init script, or another app's key, may write first
  const fake = {get length(){ return m.size; }, key:i => [...m.keys()][i] ?? null, getItem:k => m.has(String(k)) ? m.get(String(k)) : null,
    setItem:(k, v) => { m.set(String(k), String(v)); window.__fakeWrites = (window.__fakeWrites || 0) + 1; }, removeItem:k => { m.delete(String(k)); }, clear:() => m.clear()};
  Object.defineProperty(window, 'localStorage', {value:fake, configurable:true});
  window.__fakeEmpty = true;
})();
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(NO_FS_API); await ctx.add_init_script(FAKE_EMPTY)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        await pg.evaluate("() => mutate(() => { D.title = 'Keep me'; })")
        await pg.click('#toolSeg a[href="decision-tree.html"]'); await pg.wait_for_url('**/decision-tree.html*'); await pg.wait_for_timeout(300)
        await pg.evaluate("() => mutate(() => { D.title = 'Keep my trees'; })")
        await pg.click('#toolSeg a[href="tabletop.html"]'); await pg.wait_for_url('**/tabletop.html*'); await pg.wait_for_timeout(300)
        await pg.evaluate("() => mutate(() => { X.title = 'Keep my exercise'; })")
        for url, expr, want in [(APP_URL, 'D.title', 'Keep me'), (DTREE_URL, 'D.title', 'Keep my trees'), (TABLETOP_URL, 'X.title', 'Keep my exercise')]:
            name = url.rsplit('/', 1)[-1]
            await pg.evaluate("sessionStorage.setItem('test.fakeEmpty', '1')")
            await pg.goto(url); await pg.wait_for_timeout(800)
            got = await pg.evaluate("[%s, !!window.__fakeEmpty, localStorage.length]" % expr)
            print(name, 'after an empty-storage load:', got)
            assert got[0] == want, (name, got)
            assert not got[1], (name, 'the page should have reloaded onto the real storage')
        # Storage that stays empty (for example cleared from another tab): the page gives up after 3 reloads and opens as it is.
        await pg.evaluate("sessionStorage.setItem('test.fakeEmpty', '10')")
        await pg.goto(APP_URL); await pg.wait_for_timeout(2500)
        state = await pg.evaluate("[D.title, !!window.__fakeEmpty, sessionStorage.getItem('test.fakeEmpty'), sessionStorage.getItem('riskstudio.lsRetry')]")
        print('stays empty:', state); assert state[1] and state[2] == '6' and state[3] is None, state   # 1 load + 3 reloads, then it stops
        await pg.evaluate("sessionStorage.removeItem('test.fakeEmpty')"); await pg.reload(); await pg.wait_for_timeout(400)
        assert await pg.evaluate("D.title") == 'Keep me', 'the real storage is still there'
        # A fresh tab with nothing saved does not reload at all.
        fresh = await (await b.new_context()).new_page(); navs = []
        fresh.on('framenavigated', lambda f: navs.append(f.url))
        await fresh.goto(APP_URL); await fresh.wait_for_timeout(800)
        assert len(navs) == 1, navs
        # The first page of a tab gets the separate storage: it reloads once to check, so what is done there reaches the
        # real storage and the next page has it (before, the work typed there was lost).
        ctx3 = await b.new_context(viewport={'width':1300, 'height':900}); await ctx3.add_init_script(NO_FS_API)
        await ctx3.add_init_script("try { if (!sessionStorage.getItem('test.started')) { sessionStorage.setItem('test.started', '1'); sessionStorage.setItem('test.fakeEmpty', '1'); } } catch(e) {}")
        await ctx3.add_init_script(FAKE_EMPTY.replace("new Map([['other.app', '1']])", "new Map()"))
        q = await ctx3.new_page(); q.on('pageerror', lambda e: errs.append(str(e)))
        await q.goto(APP_URL); await q.wait_for_timeout(600)
        assert not await q.evaluate("!!window.__fakeEmpty"), 'the first page should have reloaded onto the real storage'
        await q.evaluate("() => mutate(() => { D.title = 'First page work'; })"); await q.wait_for_timeout(200)
        await q.click('#toolSeg a[href="decision-tree.html"]'); await q.wait_for_url('**/decision-tree.html*'); await q.wait_for_timeout(500)
        got = await q.evaluate("(RS.read('bowtie') || {}).title"); print('first page work on the next page:', got); assert got == 'First page work', got
        # A brand-new browser (nothing stored at all): one check reload, then it opens; the next page does not reload.
        default_storage()
        nb = await (await b.new_context()).new_page(); navs2 = []
        nb.on('framenavigated', lambda f: navs2.append(f.url))
        await nb.goto(APP_URL); await nb.wait_for_timeout(800)
        print('brand-new browser loads:', len(navs2)); assert len(navs2) == 2, navs2
        assert await nb.evaluate("[localStorage.getItem('riskstudio.ls'), sessionStorage.getItem('riskstudio.ls'), sessionStorage.getItem('riskstudio.lsProbe')]") == ['1', '1', None]
        await nb.goto(DTREE_URL); await nb.wait_for_timeout(600); assert len(navs2) == 3, navs2
        assert errs == [], errs
        print('navigation storage recovery: ok')
        await b.close()
asyncio.run(main())
