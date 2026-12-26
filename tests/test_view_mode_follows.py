import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, out, SAMPLE, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# View or Edit follows you between the pages: a link from one page to another (a panel link, the page switch, the
# scenario bar, Open in Bowtie or Decision trees, the tabletop's Open tree) opens the next page in the View or Edit you
# were in, and each page keeps its own area (Diagram, Table, Plan). A page opened any other way keeps its own last choice.
# Ben's case: in an end-to-end scenario, Decision trees switched to View, then the panel link to the bowtie opened it in Edit.
async def go(pg, sel, page):
    await pg.click(sel); await pg.wait_for_url('**/' + page + '*'); await pg.wait_for_load_state('load'); await pg.wait_for_timeout(400)
ME = "() => [location.pathname.split('/').pop(), mode, editing, document.body.classList.contains('view-mode')]"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME); errs = []
        ctx = await b.new_context(viewport={'width':1600, 'height':950}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        # 1. Ben's case, in an end-to-end scenario: the MDMS set's bowtie and trees, the Bowtie page last left in Edit
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        await pg.evaluate("() => { localStorage.setItem('bowtie-studio.v1', JSON.stringify(buildFromSpec(TEMPLATES.find(t => t.id === 'ami_mdms_disconnect')))); }"); await pg.wait_for_timeout(250)
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(300)
        await pg.evaluate("""() => { const d = {title:'MDMS trees', settings:defaultSettings(), actions:[], trees:[], cur:''}; __dtree.addTemplate(d, __dtree.TEMPLATES.find(t => t.id === 'mdms_contain'));
            d.btLink = bowtieSnapshot(JSON.parse(localStorage.getItem('bowtie-studio.v1'))); localStorage.setItem('decision-trees.v1', JSON.stringify(d)); }"""); await pg.wait_for_timeout(250)
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        await pg.evaluate("() => { setMode('edit'); RS.turnOn(); }"); await pg.wait_for_timeout(400); await pg.wait_for_load_state('load'); await pg.wait_for_timeout(500)
        on = await pg.evaluate("() => [RS.isOn(), (RS.active() || {}).name, mode]"); print('end-to-end on', on); assert on[0] and on[2] == 'edit', on
        await go(pg, '#wsbar .wsstep[href="decision-tree.html"]', 'decision-tree.html')
        t = await pg.evaluate(ME); print('trees from the scenario bar', t); assert t == ['decision-tree.html', 'edit', True, False], t
        await pg.click('#editSeg button[data-edit="0"]'); await pg.wait_for_timeout(150)
        await pg.evaluate("() => __dtree.select(null)"); await pg.wait_for_timeout(150)
        links = await pg.evaluate("() => [...document.querySelectorAll('#panel a[href^=\"index.html\"]')].map(a => a.getAttribute('href'))")
        print('panel links to the bowtie', links); assert links, links
        await go(pg, '#panel a[href^="index.html"]', 'index.html')
        bt = await pg.evaluate(ME); print('bowtie from the trees panel, in View', bt); assert bt == ['index.html', 'view', False, True], bt
        await pg.screenshot(path=out('view_mode_follows_bowtie.png'))
        # and the bowtie remembers View for the next time it opens on its own
        assert await pg.evaluate("RS.store.getItem('bowtie-studio.mode')") == 'view'
        # back to the trees from the bar: still View; Edit there, then the bar back to the bowtie: Edit
        await go(pg, '#wsbar .wsstep[href="decision-tree.html"]', 'decision-tree.html')
        t = await pg.evaluate(ME); print('trees from the bar, in View', t); assert t[1:] == ['view', False, True], t
        await pg.click('#editSeg button[data-edit="1"]'); await pg.wait_for_timeout(150)
        await go(pg, '#wsbar .wsstep[href="index.html"]', 'index.html')
        bt = await pg.evaluate(ME); print('bowtie from the bar, in Edit', bt); assert bt[1:] == ['edit', True, False], bt
        # the tabletop: View carries over, its own area (Table) stays
        await pg.evaluate("() => { RS.store.setItem('tabletop.mode', 'table:edit'); setMode('view'); }"); await pg.wait_for_timeout(150)
        await go(pg, '#toolSeg a[href="tabletop.html"]', 'tabletop.html')
        tt = await pg.evaluate(ME); print('tabletop from the page switch, in View', tt); assert tt == ['tabletop.html', 'table', False, True], tt
        await pg.click('#editSeg button[data-edit="1"]'); await pg.wait_for_timeout(150)
        await go(pg, '#toolSeg a[href="decision-tree.html"]', 'decision-tree.html')
        t = await pg.evaluate(ME); print('trees from the tabletop, in Edit', t); assert t[1:] == ['edit', True, False], t
        # 2. standalone: links from the bowtie into a tree use the bowtie's View or Edit (they used to always open in View)
        await pg.evaluate("() => RS.turnOff()"); await pg.wait_for_timeout(400); await pg.wait_for_load_state('load'); await pg.wait_for_timeout(400)
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        assert not await pg.evaluate("RS.isOn()")
        bid = await pg.evaluate("() => { RS.store.setItem('decision-trees.mode', 'view'); setMode('edit'); for (const r of D.threats) for (const x of r.barriers) if (x.key) return x.id; }")
        await pg.evaluate(f"() => __bowtie.select('{bid}')"); await pg.wait_for_timeout(150)
        await go(pg, 'a.dtopen', 'decision-tree.html')
        t = await pg.evaluate("() => [location.hash, mode, editing]"); print('Open in Decision trees from Edit', t); assert t[1:] == ['edit', True], t
        await go(pg, '#toolSeg a[href="index.html"]', 'index.html')
        await pg.evaluate(f"() => {{ setMode('view'); __bowtie.select('{bid}'); }}"); await pg.wait_for_timeout(150)
        await go(pg, 'a.dtopen', 'decision-tree.html')
        t = await pg.evaluate("() => [mode, editing]"); print('Open in Decision trees from View', t); assert t == ['view', False], t
        # the trees' Table stays Table: View there is the read-only table
        await pg.evaluate("() => setMode('table')"); await pg.wait_for_timeout(100)
        await go(pg, '#toolSeg a[href="index.html"]', 'index.html')
        bt = await pg.evaluate(ME); print('bowtie from the trees Table (Edit)', bt); assert bt[1:] == ['edit', True, False], bt
        await pg.evaluate("() => setMode('view')"); await pg.wait_for_timeout(100)
        await go(pg, '#toolSeg a[href="decision-tree.html"]', 'decision-tree.html')
        t = await pg.evaluate("() => [mode, editing, RS.store.getItem('decision-trees.mode')]"); print('trees Table from the bowtie in View', t); assert t == ['table', False, 'tview'], t
        # 3. a page opened any other way keeps its own last choice
        await pg.evaluate("() => RS.store.setItem('bowtie-studio.mode', 'edit')")
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        bt = await pg.evaluate("() => [mode, editing]"); print('bowtie opened directly', bt); assert bt == ['edit', True], bt
        # a reload keeps the page's own choice (the carry only counts from another page)
        await pg.evaluate("() => { setMode('view'); RS.markInternal(); }"); await pg.reload(); await pg.wait_for_timeout(500)
        assert await pg.evaluate("[mode, editing]") == ['view', False]
        # old, tampered or foreign carries are ignored and removed
        for bad in ["{from:'trees', edit:false, at:Date.now() - 60000}", "{from:'trees', edit:'no', at:Date.now()}", "{from:'evil', edit:false, at:Date.now()}",
                    "{from:'trees', edit:false, at:Date.now() + 60000}", "'not json'", "[1,2]", "{from:'__proto__', edit:false, at:Date.now()}"]:
            await pg.evaluate("() => { setMode('edit'); }")
            v = bad if bad.startswith("'") else 'JSON.stringify(' + bad + ')'
            await pg.evaluate(f"() => sessionStorage.setItem('riskstudio.carryEdit', {v})")
            await pg.goto(APP_URL); await pg.wait_for_timeout(400)
            r = await pg.evaluate("() => [mode, editing, sessionStorage.getItem('riskstudio.carryEdit')]"); print('ignored carry', bad, r); assert r == ['edit', True, None], (bad, r)
        # a fresh carry from another page is taken once
        await pg.evaluate("() => sessionStorage.setItem('riskstudio.carryEdit', JSON.stringify({from:'trees', edit:false, at:Date.now()}))")
        await pg.goto(APP_URL); await pg.wait_for_timeout(400)
        r = await pg.evaluate("() => [mode, editing, sessionStorage.getItem('riskstudio.carryEdit')]"); print('fresh carry', r); assert r == ['view', False, None], r
        # the carry is a per-tab flag: it never moves to localStorage with tab-only storage
        assert await pg.evaluate("localStorage.getItem('riskstudio.carryEdit')") is None
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
