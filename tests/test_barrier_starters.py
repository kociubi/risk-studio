import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, CHROME, out, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# Barrier starter trees (category "Barrier decisions"): each starts from a Bowtie library barrier and reuses starter
# actions; the template list shows them as "Barrier: ..."; starting a tree from a barrier that has one (#bnew=) uses it,
# other barriers still get the first draft; a new end-to-end scenario adds one for each barrier in its bowtie.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1400, 'height':900}); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(600)
        lib = await pg.evaluate("""() => { const X = __dtree, bad = []; const keys = new Set();
          for (const t of X.BARRIER_TEMPLATES) {
            if (t.cat !== 'Barrier decisions' || t.start !== 'barrier' || !(t.rootKey in BT.barriers)) bad.push(['meta', t.id]);
            for (const k of [t.rootKey, ...(t.keys || [])]) { if (keys.has(k)) bad.push(['dup key', k]); keys.add(k); }
            const walk = s => { if (s.type === 'action' && !(s.key in LIB)) bad.push(['action', t.id, s.key]); if (s.type === 'decision' && s.kids.some(k => !k.answer)) bad.push(['answer', t.id]); s.kids.forEach(walk); }; walk(t.spec);
            const d = {title:'x', settings:{}, actions:[], trees:[], cur:''}; const tr = X.addTemplate(d, t);
            if (tr.start !== 'barrier' || tr.rootKey !== t.rootKey || tr.root !== BT.barriers[t.rootKey]) bad.push(['built', t.id]); }
          const alt = X.barrierTemplateFor('u_privacy_response'), d2 = {title:'x', settings:{}, actions:[], trees:[], cur:''};
          const t2 = X.addTemplate(d2, alt, 'u_privacy_response', 'abc123');
          return {n:X.BARRIER_TEMPLATES.length, bad, alt:[alt && alt.id, t2.rootKey, t2.rootId]}; }""")
        print('library', lib); assert lib['n'] >= 12 and not lib['bad'] and lib['alt'] == ['b_breach_notify', 'u_privacy_response', 'abc123'], lib
        # the template list has the category, with what each starts from
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(300)
        cards = await pg.evaluate("""() => { const c = [...document.querySelectorAll('#mBody .cat')].find(x => x.textContent === 'Barrier decisions'); const cards = c ? [...c.nextElementSibling.querySelectorAll('.card')] : []; return [cards.length, cards.length ? cards[0].querySelector('.te').textContent : '']; }""")
        print('cards', cards); assert cards[0] == lib['n'] and cards[1].startswith('Barrier: '), cards
        await pg.evaluate("closeModal()")
        # from the Bowtie page: a barrier with a starter tree, then one without
        await pg.goto(DTREE_URL + '#bnew=1&key=u_billing_hold&id=b1x2y3&label=Billing%20hold&side=mitigation'); await pg.wait_for_timeout(700)
        s1 = await pg.evaluate("() => { const t = D.trees.find(t => t.id === D.cur); return [t.name, t.start, t.rootKey, t.rootId, t.root, D.actions.some(a => a.key === 'bill_hold'), document.getElementById('toast').textContent]; }")
        print('starter', s1); assert s1[:5] == ['Hold affected bills', 'barrier', 'u_billing_hold', 'b1x2y3', 'Billing hold'] and s1[5] and 'starter tree' in s1[6], s1
        await pg.goto(DTREE_URL + '#bnew=1&key=edr&label=EDR&side=prevention'); await pg.wait_for_timeout(700)
        s2 = await pg.evaluate("() => { const t = D.trees.find(t => t.id === D.cur); return [t.name, t.start, t.rootKey, t.node.children[0].label]; }")
        print('draft', s2); assert s2 == ['Use: EDR', 'barrier', 'edr', 'Are the criteria for using it met?'], s2
        # a new end-to-end scenario adds the barrier starter trees its bowtie uses, linked to those barriers
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(200)
        await pg.click('#mBody [data-tpl="ami_data"] [data-e2e]'); await pg.wait_for_timeout(400)
        if await pg.evaluate("!!document.getElementById('wGo')"): await pg.click('#wGo'); await pg.wait_for_timeout(500)
        ids = await pg.evaluate("() => { const ids = {}, bt = RS.read('bowtie'); for (const r of [...bt.threats, ...bt.consequences]) for (const b of r.barriers) if (!(b.key in ids)) ids[b.key] = b.id; return ids; }")
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(900)
        sc = await pg.evaluate("() => D.trees.map(t => [t.start || 'item', t.rootKey, t.rootId || ''])")
        print('scenario', sc)
        bar = [x for x in sc if x[0] == 'barrier']
        assert sc[0][0] == 'item' and len(bar) >= 2 and all(ids.get(k) == i for _, k, i in bar), sc
        await pg.screenshot(path=out('barrier_starters.png'))
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
