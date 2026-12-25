import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import DTREE_URL, APP_URL, CHROME, out, SAMPLE, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# A tree in its bowtie setting: the Decision trees page shows what the decision is about (the barrier, its threat or
# consequence with likelihood or severity, the worst consequence, the top event), in Edit, View and Walk through and in the
# decision log, and links back to the box on the Bowtie page (#select=), from the tree and from an action's barriers.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1600, 'height':950}, accept_downloads=True); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API); errs = []
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        info = await pg.evaluate("""() => { D.threats[0].likelihood = 'likely'; D.consequences.forEach(c => c.severity = 'medium'); D.consequences[1].severity = 'critical'; persist();
            const x = D.threats[0].barriers[0]; return {id:x.id, label:x.label, threat:D.threats[0].label, worst:D.consequences[1].label, top:D.topEvent.label}; }""")
        await pg.evaluate("() => setMode('edit')"); await pg.evaluate(f"() => __bowtie.select('{info['id']}')"); await pg.wait_for_timeout(150)
        await pg.click('#panel a.dtbar'); await pg.wait_for_timeout(800)
        c1 = await pg.evaluate("() => [[...document.querySelectorAll('#panel .ctxbox > div:not(.actions)')].map(d => [d.querySelector('span').textContent, d.querySelector('b').textContent]), document.querySelector('#panel .ctxbox a') && document.querySelector('#panel .ctxbox a').getAttribute('href')]")
        print('edit context', c1)
        rows = dict(c1[0])
        assert rows['Barrier'] == info['label'] and rows['On the threat'] == info['threat'] + ' · likelihood likely', rows
        assert rows['Worst consequence'] == info['worst'] + ' · severity critical' and rows['Top event'] == info['top'], rows
        assert c1[1] == 'index.html#select=' + info['id'], c1
        await pg.screenshot(path=out('barrier_tree_context_edit.png'))
        # an action's barrier chip links to the bowtie too
        await pg.evaluate("() => { let id = null; walkNodes(tree().node, n => { if (!id && n.type === 'action') id = n.id; }); __dtree.select(id); }"); await pg.wait_for_timeout(150)
        chip = await pg.evaluate("() => [...document.querySelectorAll('#panel a.lkgo')].map(a => a.getAttribute('href'))")
        print('chip links', chip); assert chip == ['index.html#select=' + info['id']], chip
        # View mode shows the same context; the action lists Open in Bowtie
        await pg.evaluate("() => { __dtree.setMode('view'); __dtree.select(null); }"); await pg.wait_for_timeout(150)
        v = await pg.evaluate("() => document.querySelectorAll('#panel .ctxbox > div:not(.actions)').length")
        await pg.evaluate("() => { let id = null; walkNodes(tree().node, n => { if (!id && n.type === 'action') id = n.id; }); __dtree.select(id); }"); await pg.wait_for_timeout(150)
        va = await pg.evaluate("() => [...document.querySelectorAll('#panel .hint a')].map(a => a.getAttribute('href'))")
        print('view', v, va); assert v == 4 and 'index.html#select=' + info['id'] in va, (v, va)
        # Walk through shows it in the header, and the decision log starts with it
        await pg.evaluate("() => __dtree.openWalk()"); await pg.wait_for_timeout(200)
        wh = await pg.evaluate("() => document.querySelector('#walk .wctx').textContent")
        print('walk header', wh); assert 'Barrier: ' + info['label'] in wh and 'Worst consequence: ' in wh, wh
        await pg.click('#walk [data-wgo]'); await pg.wait_for_timeout(150)   # trigger -> the decision
        await pg.click('#walk [data-wchoice="Yes"]'); await pg.wait_for_timeout(150)
        async with pg.expect_download() as dl: await pg.click('#wExport')
        log = open(await (await dl.value).path()).read()
        print('log head', log.splitlines()[:6]); assert '- Barrier: ' + info['label'] in log and '- Top event: ' + info['top'] in log, log[:400]
        await pg.click('#wClose'); await pg.wait_for_timeout(100)
        # back to the Bowtie page with the barrier selected
        await pg.evaluate("() => { __dtree.setMode('edit'); __dtree.select(null); }"); await pg.wait_for_timeout(150)
        await pg.click('#panel .ctxbox a'); await pg.wait_for_timeout(800)
        sl = await pg.evaluate("() => [location.pathname.endsWith('index.html') || location.pathname.endsWith('/'), location.hash, sel]")
        print('back to bowtie', sl); assert sl[1] == '' and sl[2] == info['id'], sl
        # a library key selects the first box with that key; an unknown one says so
        key = await pg.evaluate("() => D.threats[0].barriers[0].key")
        await pg.evaluate("() => __bowtie.select(null)"); await pg.evaluate(f"() => {{ location.hash = 'select={key}'; }}"); await pg.wait_for_timeout(300)
        k2 = await pg.evaluate("() => sel"); print('select by key', k2); assert k2 == info['id'], k2
        await pg.evaluate("() => { location.hash = 'select=nope_zz'; }"); await pg.wait_for_timeout(300)
        t = await pg.evaluate("() => document.querySelector('#toast').textContent"); print('unknown', t); assert 'not in the bowtie' in t, t
        # the snapshot keeps only known ratings
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(300)
        sn = await pg.evaluate("""() => { const s = bowtieSnapshot({topEvent:{label:'T'}, hazard:{label:'H'}, threats:[{label:'a', likelihood:'<b>'}, {label:'b', likelihood:'rare'}], consequences:[{label:'c', severity:'high'}, {label:'d', severity:'x'}]});
            return [s.top, s.hazard, s.threats.map(r => r.rate || ''), s.consequences.map(r => r.rate || '')]; }""")
        print('snapshot', sn); assert sn == ['T', 'H', ['', 'rare'], ['high', '']], sn
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
