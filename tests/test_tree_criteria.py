import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import DTREE_URL, TABLETOP_URL, CHROME, out, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# Criteria and approver on a decision step: the panel edits them, the diagram shows badges, a saved file keeps them (checked
# on open), Walk through lets you tick criteria and records who approved (log and Markdown export), barrier starter trees
# come with them, and the tabletop snapshot keeps them for the facilitator guide.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1400, 'height':900}, accept_downloads=True); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(DTREE_URL + '#bnew=1&key=u_billing_hold&label=Billing%20hold&side=mitigation'); await pg.wait_for_timeout(700)
        st = await pg.evaluate("""() => { const t = D.trees.find(t => t.id === D.cur); let d = null; walkNodes(t.node, n => { if (!d && n.type === 'decision') d = n; }); return [d.id, d.approver, critList(d).length, d.evidenceNeeded]; }""")
        print('starter', st); assert st[1] == 'manager' and st[2] == 3 and st[3], st
        did = st[0]
        # the panel edits them
        await pg.evaluate(f"select('{did}')"); await pg.wait_for_timeout(200)
        await pg.evaluate("() => { const d = document.querySelector('details[data-sec=\"crit\"]'); if (d) d.open = true; }")
        await pg.fill('textarea[data-bind="criteria"]', 'First check\nSecond check'); await pg.select_option('select[data-bind="approver"]', 'exec')
        await pg.fill('textarea[data-bind="evidenceNeeded"]', 'The account list'); await pg.wait_for_timeout(200)
        ed = await pg.evaluate(f"() => {{ const n = findNode('{did}').node; return [n.criteria, n.approver, n.evidenceNeeded]; }}"); print('edited', ed)
        assert ed == ['First check\nSecond check', 'exec', 'The account list'], ed
        badges = await pg.evaluate(f"() => [...document.querySelectorAll('.node[data-id=\"{did}\"] text')].map(t => t.textContent)"); print('badges', badges)
        assert 'Approver: Executive' in badges and '2 criteria' in badges, badges
        # a file keeps them; bad values are dropped on open
        rt = await pg.evaluate(f"""() => {{ const d = JSON.parse(JSON.stringify(D)); const n = (function f(x) {{ if (x.id === '{did}') return x; for (const c of x.children) {{ const r = f(c); if (r) return r; }} }})(d.trees.find(t => t.id === d.cur).node);
          n.approver = 'boss'; n.criteria = 'x'.repeat(3000); const back = normalize(d); const m = (function f(x) {{ if (x.id === '{did}') return x; for (const c of x.children) {{ const r = f(c); if (r) return r; }} }})(back.trees.find(t => t.id === back.cur).node);
          return [m.approver, m.criteria.length, m.evidenceNeeded]; }}""")
        print('normalized', rt); assert rt == ['', 2000, 'The account list'], rt
        # Walk through: tick one criterion, name the approver, choose
        await pg.evaluate("() => { const t = D.trees.find(t => t.id === D.cur); D.cur = t.id; openWalk(); }"); await pg.wait_for_timeout(200)
        while not await pg.evaluate("!!document.querySelector('#walk [data-wcrit]')"):
            await pg.click('#walk .wchoices button.primary'); await pg.wait_for_timeout(150)
        await pg.check('#walk [data-wcrit="0"]'); await pg.fill('#wApprover', 'Pat Lee')
        await pg.click('#walk .wchoices button.primary'); await pg.wait_for_timeout(200)
        log = await pg.evaluate("() => document.querySelector('#walk .wlog').textContent"); print('log', log)
        assert 'Criteria met: 1 of 2 (First check). Not met: Second check' in log and 'Approved by: Pat Lee (Executive)' in log, log
        async with pg.expect_download() as d: await pg.click('#wExport')
        md = open(await (await d.value).path()).read(); assert 'Criteria met: 1 of 2' in md and 'Approved by: Pat Lee (Executive)' in md, md
        await pg.evaluate("closeWalk()")
        # every barrier starter tree has at least one decision with criteria
        miss = await pg.evaluate("() => __dtree.BARRIER_TEMPLATES.filter(t => { let ok = false; const w = s => { if (s.type === 'decision' && s.criteria) ok = true; s.kids.forEach(w); }; w(t.spec); return !ok; }).map(t => t.id)")
        print('starters without criteria', miss); assert not miss, miss
        await pg.screenshot(path=out('tree_criteria.png'))
        # the tabletop keeps them in its tree snapshot and shows them with a decision point linked to that step
        file = await pg.evaluate("() => JSON.parse(JSON.stringify(D))")
        tt = await ctx.new_page(); tt.on('pageerror', lambda e: errs.append(str(e))); await tt.goto(TABLETOP_URL); await tt.wait_for_timeout(600)
        g = await tt.evaluate("""(f) => { const s = normTreesSnap(JSON.parse(JSON.stringify(snapTrees(f, 'x')))); const t = s.list.find(t => t.id === f.cur); const n = t.nodes.find(n => n.type === 'decision' && n.appr);
          const it = {question:'Hold the bills?', at:'', authority:'', barrier:null, factors:[], freeFactors:'', options:[], note:'', tree:{key:t.key, nodeId:n.id}};
          const prev = X.trees; X.trees = s; const b = decisionBlocks(it, true); X.trees = prev; const kv = (b.find(x => x.t === 'kv') || {rows:[]}).rows; return [n.crit, n.need, n.appr, kv]; }""", file)
        print('tabletop', g)
        assert g[0] == ['First check', 'Second check'] and g[1] == 'The account list' and g[2] == 'exec', g
        assert ['Criteria', 'First check\nSecond check'] in g[3] and ['Approver', 'Executive'] in g[3] and ['Evidence needed', 'The account list'] in g[3], g
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
