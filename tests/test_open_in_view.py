import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, out, SAMPLE, NO_FS_API
import asyncio, json, tempfile
from playwright.async_api import async_playwright
# Opening a file opens it in View, so a reader can't change shared work by accident: on all three pages, through the
# file picker's upload fallback; Table stays Table; a scenario file sets every page to View; changes Claude makes in
# the AI edition (openText with no file) stay in Edit.
PAGES = [(APP_URL, 'D', 'bowtie'), (DTREE_URL, 'D', 'trees'), (TABLETOP_URL, 'X', 'tabletop')]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME); tmp = tempfile.mkdtemp()
        for url, var, kind in PAGES:
            ctx = await b.new_context(viewport={'width':1400, 'height':900}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
            pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(url); await pg.wait_for_timeout(500)
            await pg.click('#editSeg button[data-edit="1"]'); await pg.wait_for_timeout(100)
            path = os.path.join(tmp, kind + '.json'); open(path, 'w').write(await pg.evaluate(f"JSON.stringify({var})"))
            await pg.set_input_files('#file', path); await pg.wait_for_timeout(400)
            r = await pg.evaluate("[document.body.classList.contains('view-mode'), document.getElementById('toast').textContent]")
            print(kind, 'opened', r); assert r[0] and 'in View. Choose Edit to change it.' in r[1], r
            # Edit switches back
            await pg.click('#editSeg button[data-edit="1"]'); await pg.wait_for_timeout(100)
            assert not await pg.evaluate("document.body.classList.contains('view-mode')")
            # openText with no file (the AI edition's path) keeps Edit
            ai = await pg.evaluate(f"() => {{ openText(JSON.stringify({var}), 'Claude'); return [document.body.classList.contains('view-mode'), document.getElementById('toast').textContent]; }}")
            print(kind, 'claude change', ai); assert not ai[0] and 'in View' not in ai[1], ai
            if kind != 'tabletop':
                # Table stays Table, read-only
                await pg.click('#modeSeg button[data-mode="table"]'); await pg.wait_for_timeout(150)
                await pg.set_input_files('#file', path); await pg.wait_for_timeout(400)
                t = await pg.evaluate("[mode, editing]"); print(kind, 'table', t); assert t == ['table', False], t
            if kind == 'tabletop': await pg.screenshot(path=out('open_in_view_tabletop.png'))
            print('errors', errs); assert not errs, errs
            await ctx.close()
        # a scenario file opens every page in View, each keeping its area
        ctx = await b.new_context(viewport={'width':1400, 'height':900}); await ctx.add_init_script(SAMPLE); pg = await ctx.new_page()
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        keys = await pg.evaluate("""() => { RS.store.setItem('bowtie-studio.mode', 'edit'); RS.store.setItem('decision-trees.mode', 'table'); RS.store.setItem('tabletop.mode', 'table:edit');
            const msg = RS.importBundle({format:'risk-studio-scenario', name:'Shared', bowtie:D});
            return [msg, RS.store.getItem('bowtie-studio.mode'), RS.store.getItem('decision-trees.mode'), RS.store.getItem('tabletop.mode')]; }""")
        print('scenario file', keys); assert keys == ['', 'view', 'tview', 'table:view'], keys
        bad = await pg.evaluate("() => { RS.store.setItem('bowtie-studio.mode', 'edit'); return [RS.importBundle({format:'risk-studio-scenario'}), RS.store.getItem('bowtie-studio.mode')]; }")
        print('damaged scenario file', bad); assert bad[0] and bad[1] == 'edit', bad
        await b.close()
asyncio.run(main())
