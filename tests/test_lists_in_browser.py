import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, CHROME, NO_FS_API, default_storage
import asyncio
from playwright.async_api import async_playwright
# With Keep work in this tab only on (the default), the Bowtie page's settings lists (owners, custom applications, hosting
# choices) stay in localStorage like the other settings: a new tab has them, and the work itself still stays in the tab.
# A tab that still holds a list in sessionStorage (from an earlier version) moves it to localStorage once.
async def main():
    default_storage()
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME); errs = []
        ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(400)
        assert await pg.evaluate("RS.tabOnly()")
        await pg.evaluate("() => { RS.store.setItem('bowtie-studio.owners', JSON.stringify(['Storm Desk'])); RS.store.setItem('bowtie-studio.apps', JSON.stringify([{code:'ZZ', name:'Zed app'}])); RS.store.setItem('bowtie-studio.hosting', JSON.stringify({hes:'saas'})); mutate(() => { D.title = 'Tab work'; }); }")
        await pg.wait_for_timeout(300)
        where = await pg.evaluate("() => ['bowtie-studio.owners', 'bowtie-studio.apps', 'bowtie-studio.hosting'].map(k => [localStorage.getItem(k) != null, sessionStorage.getItem(k) != null])")
        print('lists', where); assert where == [[True, False]] * 3, where
        work = await pg.evaluate("() => [localStorage.getItem('bowtie-studio.v1') != null, sessionStorage.getItem('bowtie-studio.v1') != null]")
        print('work', work); assert work == [False, True], work
        # a new tab has the lists, not the work
        pg2 = await ctx.new_page(); pg2.on('pageerror', lambda e: errs.append(str(e))); await pg2.goto(APP_URL); await pg2.wait_for_timeout(400)
        nt = await pg2.evaluate("() => [JSON.parse(RS.store.getItem('bowtie-studio.owners')), D.title]"); print('new tab', nt)
        assert nt[0] == ['Storm Desk'] and nt[1] != 'Tab work', nt
        # a list left in the tab by an earlier version moves to the browser once (the browser's own copy wins)
        await pg2.evaluate("() => { localStorage.removeItem('bowtie-studio.owners'); sessionStorage.setItem('bowtie-studio.owners', JSON.stringify(['Old Tab Owner'])); sessionStorage.setItem('bowtie-studio.apps', JSON.stringify([])); }")
        await pg2.goto(DTREE_URL); await pg2.wait_for_timeout(400)
        mv = await pg2.evaluate("() => [localStorage.getItem('bowtie-studio.owners'), sessionStorage.getItem('bowtie-studio.owners'), localStorage.getItem('bowtie-studio.apps'), sessionStorage.getItem('bowtie-studio.apps')]")
        print('moved', mv); assert mv[0] == '["Old Tab Owner"]' and mv[1] is None and 'ZZ' in mv[2] and mv[3] is None, mv
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
