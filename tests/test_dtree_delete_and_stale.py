import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import NO_FS_API, TABLETOP_URL, APP_URL, DTREE_URL, CHROME, SAMPLE
import asyncio
from playwright.async_api import async_playwright
# 1. End-to-end: a Decision trees tab left open on the old scenario must not write its old trees into the new scenario
#    when a new scenario starts on another tab (the new scenario's trees stay blank).
# 2. Decision trees: a tree can be deleted from the toolbar button and the row's X; Delete all trees leaves one blank tree;
#    the last tree is replaced by a blank one; Undo brings trees back.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1400, 'height':850}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        await pg.click('#bWsMode'); await pg.click('#mFoot [data-wsb="2"]'); await pg.wait_for_timeout(1200)
        old = await ctx.new_page(); await old.goto(DTREE_URL); await old.wait_for_timeout(500)
        assert await old.evaluate("() => D.trees.filter(t => t.start !== 'barrier').length") == 2   # plus barrier starter trees for the bowtie's barriers
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(1200)
        await pg.click('#wsMore'); await pg.wait_for_timeout(200); await pg.click('#wsbar [data-ws="new"]'); await pg.wait_for_timeout(700)
        await pg.click('[data-tpl="__blank"]'); await pg.wait_for_timeout(1200)
        await old.wait_for_timeout(800)
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(500)
        t = await pg.evaluate("() => D.trees.map(t => t.name)"); print('new scenario trees', t); assert t == ['New decision tree'], t
        # 2. deleting trees (standalone page, fresh context)
        ctx2 = await b.new_context(viewport={'width':1400, 'height':850}); await ctx2.add_init_script(SAMPLE); await ctx2.add_init_script(NO_FS_API)
        q = await ctx2.new_page(); q.on('pageerror', lambda e: errs.append(str(e))); await q.goto(DTREE_URL); await q.wait_for_timeout(500)
        n = lambda: q.evaluate("() => D.trees.length")
        await q.click('#bAddTree'); await q.wait_for_timeout(200); assert await n() == 2
        await q.click('#bFile'); await q.click('#bDelTree'); await q.wait_for_timeout(200); assert await n() == 1
        await q.click('#bUndo'); await q.wait_for_timeout(200); assert await n() == 2
        await q.evaluate("() => document.querySelector('[data-deltree]').click()"); await q.wait_for_timeout(200); assert await n() == 1
        await q.click('#bAddTree'); await q.click('#bAddTree'); await q.wait_for_timeout(200); assert await n() == 3
        await q.evaluate("() => document.querySelector('[data-act=\"clear-trees\"]').click()"); await q.wait_for_timeout(200)
        await q.click('#dtGo'); await q.wait_for_timeout(300)
        names = await q.evaluate("() => D.trees.map(t => t.name)"); assert names == ['New decision tree'], names
        await q.click('#bFile'); await q.click('#bDelTree'); await q.wait_for_timeout(200)
        names = await q.evaluate("() => D.trees.map(t => t.name)"); assert names == ['New decision tree'], names  # last tree replaced by a blank one
        assert not errs, errs
        await b.close()
    print('PASS tree delete and stale tab')
asyncio.run(main())
