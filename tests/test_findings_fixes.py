import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import NO_FS_API, TABLETOP_URL, APP_URL, DTREE_URL, CHROME, SAMPLE, default_storage
import asyncio, json
from playwright.async_api import async_playwright
# Fixes found while writing the user guide wiki:
# - Decision trees: every starter tree card says what it starts from (no "Consequence: undefined").
# - Tabletop: + Decision point starts at the barrier tree's first decision, so the facilitator guide shows its criteria;
#   a tree for a barrier typed into the bowtie (no library key) is found by the barrier's id; Fill options from the tree
#   adds nothing the second time.
# - Bowtie: File ▸ Open… refuses a decision trees, tabletop, settings or non-bowtie file and keeps the open bowtie;
#   SVG export carries reference codes when they are shown; a hand-added threat gets a type once it has a real name.
# - View mode: + and - zoom on both pages; Ctrl+Y redoes in the Decision trees Table.
# - Template cards say "Saved in this tab" while Keep work in this tab only is on.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1500, 'height':950}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))

        # ---------- Decision trees: starter tree cards ----------
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(400)
        bad = await pg.evaluate("() => TEMPLATES.map(t => [t.id, tplStartText(t)]).filter(([, s]) => /undefined|: $/.test(s))")
        print('starter trees with no start', bad); assert bad == [], bad
        n = await pg.evaluate("() => TEMPLATES.length"); assert n >= 46, n
        await pg.click('#bFile'); await pg.click('#bTemplates'); await pg.wait_for_timeout(300)
        cards = await pg.evaluate("() => [...document.querySelectorAll('#mBody .card[data-tpl] .te')].map(e => e.textContent)")
        print('cards', len(cards), cards[:3]); assert len(cards) >= 46 and not any('undefined' in c for c in cards), cards
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(150)
        # View: + and - zoom
        await pg.click('#editSeg [data-edit="0"]'); await pg.wait_for_timeout(200)
        k0 = await pg.evaluate("() => view.k"); await pg.keyboard.press('+'); await pg.wait_for_timeout(100); k1 = await pg.evaluate("() => view.k")
        await pg.keyboard.press('-'); await pg.keyboard.press('-'); await pg.wait_for_timeout(100); k2 = await pg.evaluate("() => view.k")
        print('trees view zoom', k0, k1, k2); assert k1 > k0 and k2 < k1, (k0, k1, k2)
        # Table, Edit: Ctrl+Z then Ctrl+Y
        await pg.click('#editSeg [data-edit="1"]'); await pg.click('#modeSeg [data-mode="table"]'); await pg.wait_for_timeout(300)
        before = await pg.evaluate("() => D.actions[0].name")
        await pg.evaluate("() => mutate(() => { D.actions[0].name = 'Renamed for redo'; })"); await pg.wait_for_timeout(100)
        await pg.evaluate("() => document.activeElement && document.activeElement.blur()")
        await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(100); u = await pg.evaluate("() => D.actions[0].name")
        await pg.keyboard.press('Control+y'); await pg.wait_for_timeout(100); r = await pg.evaluate("() => D.actions[0].name")
        print('table undo / redo', u == before, r); assert u == before and r == 'Renamed for redo', (before, u, r)

        # ---------- Bowtie ----------
        await pg.goto(APP_URL); await pg.wait_for_timeout(400)
        title = await pg.evaluate("() => D.title")
        for raw, want in [({'format':'decision-trees', 'version':1, 'trees':[], 'actions':[]}, 'decision trees file'),
                          ({'format':'tabletop', 'version':1}, 'tabletop exercise file'),
                          ({'format':'risk-studio-settings', 'version':1}, 'settings file'),
                          ({'hello':'world'}, 'not a Risk Studio bowtie'), ([1, 2], 'not a Risk Studio bowtie')]:
            res = await pg.evaluate("([t]) => { const ok = openText(t, 'x.json', true); return [ok, D.title, document.querySelector('#toast') ? document.querySelector('#toast').textContent : '']; }", [json.dumps(raw)])
            print('open', want, res[0], res[2][:80]); assert res[0] is False and res[1] == title and want in res[2], res
        ok = await pg.evaluate("() => openText(JSON.stringify(Object.assign({format:'bowtie-studio'}, D)), 'same.json', true)")
        assert ok is True, ok
        # SVG export: reference codes only when shown
        svg = await pg.evaluate("() => { D.settings.showCodes = true; const a = exportSVGString(); D.settings.showCodes = false; const c = exportSVGString(); return [a.includes('>T1<') || /T1\\.?1?</.test(a), c.includes('>T1<')]; }")
        print('svg codes on / off', svg); assert svg == [True, False], svg
        # a hand-added threat: untyped while it is "New threat", typed once renamed
        cat = await pg.evaluate("""() => { mutate(() => { D.threats.push(mkThreat()); }); render(); const t = D.threats[D.threats.length - 1]; const c0 = t.cat;
            mutate(() => { t.label = 'Phishing email (malicious link / attachment)'; }); render(); return [c0 === undefined, t.cat]; }""")
        print('new threat type', cat); assert cat[0] is True and cat[1], cat
        kept = await pg.evaluate("""() => { mutate(() => { D.threats.push(mkThreat()); }); render(); const t = D.threats[D.threats.length - 1];
            mutate(() => { t.cat = ''; t.label = 'Phishing email (malicious link / attachment)'; }); render(); return t.cat; }""")
        assert kept == '', kept   # a type chosen as None stays None
        # View: + and - zoom
        await pg.click('#editSeg [data-edit="0"]'); await pg.wait_for_timeout(200)
        k0 = await pg.evaluate("() => view.k"); await pg.keyboard.press('+'); await pg.wait_for_timeout(100); k1 = await pg.evaluate("() => view.k")
        await pg.keyboard.press('-'); await pg.keyboard.press('-'); await pg.wait_for_timeout(100); k2 = await pg.evaluate("() => view.k")
        print('bowtie view zoom', k0, k1, k2); assert k1 > k0 and k2 < k1, (k0, k1, k2)
        await pg.click('#editSeg [data-edit="1"]'); await pg.wait_for_timeout(150)

        # ---------- Tabletop ----------
        bt = await pg.evaluate("""() => { const d = buildFromSpec(TEMPLATES.find(t => t.id === 'ami_mdms_disconnect'));
            d.threats[0].barriers.push({id:'typed_b1', label:'Our own manual check', desc:'', status:'in_progress', escalation:[]}); return d; }""")
        b0 = bt['threats'][0]['barriers'][0]; typed = bt['threats'][0]['barriers'][-1]
        def tree(key, root, start_id):
            return {'key':key, 'name':'Use: ' + root.get('label'), 'start':'barrier', 'rootKey':root.get('key', ''), 'rootId':root.get('id', ''), 'root':root.get('label'),
                'node':{'id':start_id + '1', 'type':'trigger', 'label':'Situation', 'children':[{'id':start_id + '2', 'type':'decision', 'label':'Are the criteria met?', 'via':'then',
                    'criteria':'Two meters confirm it\nThe lead agrees', 'evidenceNeeded':'Command log extract', 'approver':'lead', 'children':[
                    {'id':start_id + '3', 'type':'outcome', 'label':'Use it now', 'via':'answer', 'answer':'Yes', 'children':[]},
                    {'id':start_id + '4', 'type':'outcome', 'label':'Do not use it now', 'via':'answer', 'answer':'No', 'children':[]}]}]}}
        trees = {'format':'decision-trees', 'title':'Barrier trees', 'actions':[], 'trees':[tree('bt_lib', b0, 'a'), tree('bt_typed', typed, 'c')]}
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(300)
        r = await pg.evaluate(f"""() => {{ const t = __tabletop, d = {json.dumps(bt)}; t.linkBowtie(d, 'test', true); t.linkTrees({json.dumps(trees)}, 'test', true);
            const X = t.X, ref = r => r.key ? 'k:' + r.key : r.id ? 'i:' + r.id : 'l:' + r.label.toLowerCase();
            X.path.threats = [ref(X.bowtie.threats[0])]; X.path.consequences = [ref(X.bowtie.consequences[0])];
            for (const m of X.modules) m.items = m.items.filter(i => i.kind !== 'decision');
            for (const b of X.bowtie.threats[0].barriers) delete X.play[ref(b)];
            t.setStep('scenario'); return [ref(X.bowtie.threats[0].barriers[0]), ref(X.bowtie.threats[0].barriers[X.bowtie.threats[0].barriers.length - 1]), X.trees.list.map(x => x.rootId)]; }}""")
        ref0, refT, ids = r; print('refs', ref0, refT, ids); assert refT == 'i:typed_b1' and 'typed_b1' in ids, r
        row = await pg.evaluate(f"""() => document.querySelector('select[data-play="{refT}"]').closest('.brow').textContent""")
        assert 'has a decision tree' in row, row
        for ref, key, first in [(ref0, 'bt_lib', 'a2'), (refT, 'bt_typed', 'c2')]:
            await pg.evaluate("__tabletop.setStep('scenario')"); await pg.wait_for_timeout(150)
            await pg.click(f'.brow [data-act="bar-decision"][data-a="{ref}"]'); await pg.wait_for_timeout(250)
            d = await pg.evaluate(f"""() => {{ for (const m of __tabletop.X.modules) for (const i of m.items) if (i.kind === 'decision' && i.barrier === '{ref}') return i; return null; }}""")
            print('decision', ref, d['tree'], [o['text'] for o in d['options']])
            assert d['tree']['key'] == key and d['tree']['nodeId'] == first and len(d['options']) == 2, d
        # Fill options from the tree a second time adds nothing
        await pg.evaluate("__tabletop.setStep('decisions')"); await pg.wait_for_timeout(200)
        btn = pg.locator('[data-act="opts-from-tree"]').first
        if await btn.count():
            await btn.click(); await pg.wait_for_timeout(200)
        cnt = await pg.evaluate("() => { const c = []; for (const m of __tabletop.X.modules) for (const i of m.items) if (i.kind === 'decision') c.push(i.options.length); return c; }")
        print('options after fill again', cnt); assert all(x == 2 for x in cnt), cnt
        guide = await pg.evaluate("() => JSON.stringify(__tabletop.DOCS.guide())")
        assert 'Two meters confirm it' in guide and 'Command log extract' in guide and 'Our own manual check' in guide, guide[:400]
        print('guide shows criteria for both barrier decisions')

        print('errors', errs); assert not errs, errs
        await b.close()

    # ---------- Template cards in a tab-only browser ----------
    default_storage()
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1500, 'height':950}); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        for url in [APP_URL, DTREE_URL]:
            await pg.goto(url); await pg.wait_for_timeout(400)
            assert await pg.evaluate("() => RS.tabOnly()") is True
            await pg.click('#bFile'); await pg.click('#bSaveTpl'); await pg.wait_for_timeout(250)
            hint = await pg.evaluate("() => document.querySelector('#mBody').textContent")
            print('save template hint', url.rsplit('/', 1)[-1], 'tab' in hint); assert 'tab' in hint and 'goes when the tab closes' in hint, hint[:300]
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(150)
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
