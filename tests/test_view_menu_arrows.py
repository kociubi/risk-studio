import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
import asyncio
from playwright.async_api import async_playwright
# Bowtie View mode: right-click menu (Show details / Edit) and arrow-key navigation.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME); errs = []
        ctx = await b.new_context(viewport={'width':1400, 'height':900}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        await pg.evaluate("() => { setMode('view'); togglePanel(true); }"); await pg.wait_for_timeout(300)
        bid = await pg.evaluate("() => D.threats[0].barriers[0].id")
        bb = await (await pg.query_selector(f'[data-id="{bid}"]')).bounding_box()
        await pg.mouse.click(bb['x'] + bb['width']/2, bb['y'] + bb['height']/2, button='right'); await pg.wait_for_timeout(150)
        st = await pg.evaluate("() => [...document.querySelectorAll('#ctxmenu button')].map(b => [b.querySelector('.lb').textContent, b.disabled])"); print(st)
        assert st == [['Show details', False], ['Edit', False]]
        await pg.evaluate("() => [...document.querySelectorAll('#ctxmenu button')][0].click()"); await pg.wait_for_timeout(200)
        assert not await pg.evaluate("() => document.body.classList.contains('collapsed')")
        await pg.mouse.click(bb['x'] + bb['width']/2, bb['y'] + bb['height']/2, button='right'); await pg.wait_for_timeout(150)
        assert await pg.evaluate("() => document.querySelector('#ctxmenu button').disabled"), 'greyed when panel open'
        await pg.evaluate("() => [...document.querySelectorAll('#ctxmenu button')][1].click()"); await pg.wait_for_timeout(250)
        assert await pg.evaluate(f"() => [mode, editing, sel === {bid!r}]") == ['edit', True, True]
        # arrows
        await pg.evaluate("() => setMode('view')"); await pg.evaluate("() => select('top')"); await pg.wait_for_timeout(150)
        seq = [('ArrowLeft', 'barrier'), ('ArrowLeft', 'barrier'), ('ArrowRight', 'barrier'), ('ArrowRight', 'top'), ('ArrowRight', 'barrier')]
        for k, kind in seq:
            await pg.keyboard.press(k); await pg.wait_for_timeout(80)
            got = await pg.evaluate("() => sel === 'top' ? 'top' : findNode(sel).kind"); assert got == kind, (k, got, kind)
        await pg.evaluate("() => select(D.threats[0].id)"); await pg.keyboard.press('ArrowDown'); await pg.wait_for_timeout(80)
        assert await pg.evaluate("() => sel === D.threats[1].id"), 'down moves to the next threat'
        await pg.keyboard.press('ArrowUp'); await pg.wait_for_timeout(80); assert await pg.evaluate("() => sel === D.threats[0].id")
        await pg.keyboard.press('ArrowLeft'); assert await pg.evaluate("() => sel === D.threats[0].id"), 'nothing left of a threat'
        # up/down follow the drawn order: barrier, its escalation controls, the factor, then the next row; Up retraces it
        await pg.evaluate("() => select(D.threats[0].barriers[3].id)")
        stack = await pg.evaluate("() => D.threats[0].barriers[3].escalations.flatMap(e => [...e.barriers.map(x => x.id), e.id])")
        assert len(stack) >= 3
        for want in stack:
            await pg.keyboard.press('ArrowDown'); await pg.wait_for_timeout(60); assert await pg.evaluate(f"() => sel === {want!r}"), want
        await pg.keyboard.press('ArrowDown'); await pg.wait_for_timeout(60)
        assert await pg.evaluate("() => navLoc(sel).ri === 1 && navLoc(sel).kind !== 'ef'"), 'then the next row'
        await pg.keyboard.press('ArrowUp'); await pg.wait_for_timeout(60)
        assert await pg.evaluate(f"() => sel === {stack[-1]!r}"), 'Up returns to the bottom of the stack'
        for want in stack[-2::-1] + [await pg.evaluate("() => D.threats[0].barriers[3].id")]:
            await pg.keyboard.press('ArrowUp'); await pg.wait_for_timeout(60); assert await pg.evaluate(f"() => sel === {want!r}"), want
        await pg.keyboard.press('ArrowDown'); await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(60)
        assert await pg.evaluate("() => sel === D.threats[0].barriers[2].id"), 'left from a stack box moves along the row'
        assert not errs, errs; print('OK'); await b.close()
asyncio.run(main())
