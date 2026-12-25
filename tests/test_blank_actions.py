import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import DTREE_URL, CHROME, out, SAMPLE, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# A new action step makes a blank library action ("New action"). Picking another action for the step, deleting the step,
# deleting a decision with blank answers or deleting the tree removes blank actions that nothing else uses; Undo brings
# them back; a blank action another step uses, or one with any detail filled in, stays; the Library action picker hides
# unused blank leftovers saved in older files (but shows the step's own).
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1500, 'height':950}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(500)
        blank = "() => D.actions.filter(a => a.name === 'New action').length"
        b0 = await pg.evaluate(blank)
        # a decision with Yes / No: two blank actions
        r = await pg.evaluate("""() => { const t = tree(); let dec = null; walkNodes(t.node, n => { if (!dec && n.type === 'decision') dec = n; });
            if (!dec) { doAct('add-decision'); walkNodes(t.node, n => { if (!dec && n.type === 'decision') dec = n; }); }
            select(dec.id, true); doAct('add-answer-yn'); return dec.id; }""")
        b1 = await pg.evaluate(blank); print('after Yes / No', b0, '->', b1); assert b1 == b0 + 2
        # pick an existing library action for Yes: its blank action goes
        yes = await pg.evaluate("() => { let y = null; walkNodes(tree().node, n => { if (n.type === 'action' && n.answer === 'Yes' && actionById(n.actionId).name === 'New action') y = n; }); return y.id; }")
        await pg.evaluate(f"() => select('{yes}', true)"); await pg.wait_for_timeout(150)
        other = await pg.evaluate("() => D.actions.find(a => a.name !== 'New action').id")
        await pg.select_option('select[data-pickaction]', other); await pg.wait_for_timeout(150)
        b2 = await pg.evaluate(blank); print('after picking', b2); assert b2 == b0 + 1
        await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(150)
        assert await pg.evaluate(blank) == b0 + 2, 'undo brings it back'
        await pg.keyboard.press('Control+Shift+z'); await pg.wait_for_timeout(150)
        # deleting the No step removes its blank action
        no = await pg.evaluate("() => { let y = null; walkNodes(tree().node, n => { if (n.type === 'action' && n.answer === 'No') y = n; }); return y.id; }")
        await pg.evaluate(f"() => {{ select('{no}', true); doAct('del'); }}"); await pg.wait_for_timeout(150)
        b3 = await pg.evaluate(blank); print('after delete', b3); assert b3 == b0
        # a blank action used by two steps stays when one step moves away; a named one is never removed
        kept = await pg.evaluate("""() => { const t = tree(); let dec = null; walkNodes(t.node, n => { if (!dec && n.type === 'decision') dec = n; });
            select(dec.id, true); doAct('add-answer-yn'); const ys = []; walkNodes(t.node, n => { if (n.type === 'action' && n.answer && actionById(n.actionId) && actionById(n.actionId).name === 'New action') ys.push(n); });
            const [a, c] = ys.slice(-2); c.actionId = a.actionId; const shared = a.actionId;
            select(a.id, true); return shared; }""")
        other2 = await pg.evaluate("() => D.actions.find(a => a.name !== 'New action').id")
        await pg.select_option('select[data-pickaction]', other2); await pg.wait_for_timeout(150)
        still = await pg.evaluate(f"() => !!actionById('{kept}')"); print('shared blank kept', still); assert still
        named = await pg.evaluate("""() => { const a = mkAction('Isolate the head-end'); D.actions.push(a); dropBlankActions([a.id]); return !!actionById(a.id); }""")
        assert named
        # the picker hides an unused blank leftover saved in an older file, but shows the step's own
        await pg.evaluate("() => { D.actions.push(Object.assign(mkAction(), {id:'leftover1'})); persist(); render(); renderPanel(); }"); await pg.wait_for_timeout(150)
        opts = await pg.evaluate("() => [...document.querySelectorAll('select[data-pickaction] option')].map(o => o.value)")
        print('picker has leftover', 'leftover1' in opts); assert 'leftover1' not in opts and kept in opts
        # starter actions: listed after this file's actions; picking one copies it in once, with its ratings, and drops the blank
        await pg.evaluate("() => { const t = tree(); let dec = null; walkNodes(t.node, n => { if (!dec && n.type === 'decision') dec = n; }); select(dec.id, true); doAct('add-answer'); }"); await pg.wait_for_timeout(150)
        grp = await pg.evaluate("() => [...document.querySelectorAll('select[data-pickaction] optgroup')].map(g => [g.label, g.children.length])")
        print('picker groups', grp); assert len(grp) == 2 and grp[0][0].startswith('In this file') and grp[1][0].startswith('Starter actions') and grp[1][1] > 50, grp
        key = await pg.evaluate("() => Object.keys(LIB).find(k => !D.actions.some(a => a.key === k))")
        nb = await pg.evaluate(blank); na = await pg.evaluate("D.actions.length")
        await pg.select_option('select[data-pickaction]', 'lib:' + key); await pg.wait_for_timeout(200)
        got = await pg.evaluate(f"() => {{ const n = findNode(sel).node, a = actionById(n.actionId); return [a.key, a.name === LIB['{key}'][0], a.disruption === LIB['{key}'][3], D.actions.filter(x => x.key === '{key}').length, document.getElementById('toast').textContent]; }}")
        print('picked starter', got); assert got[0] == key and got[1] and got[2] and got[3] == 1 and 'Added' in got[4], got
        assert await pg.evaluate(blank) == nb - 1 and await pg.evaluate("D.actions.length") == na, 'blank swapped for the starter'
        again = await pg.evaluate(f"() => [...document.querySelectorAll('select[data-pickaction] option')].filter(o => o.value === 'lib:{key}').length")
        assert again == 0, 'a starter already in the file is not listed twice'
        bad = await pg.evaluate("() => { const s = document.querySelector('select[data-pickaction]'); const o = document.createElement('option'); o.value = 'lib:__proto__'; s.appendChild(o); s.value = 'lib:__proto__'; const n0 = D.actions.length; s.dispatchEvent(new Event('change', {bubbles:true})); return D.actions.length === n0; }")
        assert bad, 'unknown starter key refused'
        # deleting the tree removes its blank actions
        n_before = await pg.evaluate("D.actions.length")
        await pg.evaluate("() => { const t = tree(); walkNodes(t.node, n => { if (n.type === 'action') n.actionId = ''; }); const a = mkAction(); D.actions.push(a); t.node.children.push(Object.assign(mkNode('action', '', 'then'), {actionId:a.id})); deleteTree(t.id); }")
        await pg.wait_for_timeout(150)
        assert await pg.evaluate("D.actions.length") == n_before, 'tree delete'
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
