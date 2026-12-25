import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import NO_FS_API, TABLETOP_URL, APP_URL, CHROME, out, SAMPLE
import asyncio, json, docx
from playwright.async_api import async_playwright
# Decision points about using a barrier (journey L15): a barrier on the threat path left for players to decide offers
# "+ Decision point", which links the barrier's tree (a tree that starts from it, matched by key), fills the question and
# options from it; the "About a barrier" field does the same in Decision points; the facilitator guide says which barrier,
# with its status and how it plays; checks flag a barrier tree with no decision point and a decision about a missing barrier.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(accept_downloads=True, viewport={'width':1500, 'height':950}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        bt = await pg.evaluate("""() => { const d = buildFromSpec(TEMPLATES.find(t => t.id === 'ami_mdms_disconnect')); d.threats[0].barriers[0].status = 'implemented'; return d; }""")
        b0 = bt['threats'][0]['barriers'][0]; b1 = bt['threats'][0]['barriers'][1]
        trees = {'format':'decision-trees', 'title':'Barrier trees', 'actions':[{'id':'a1', 'key':'act_use', 'name':'Use it: ' + b0['label'], 'time':'lt1h', 'reversible':'yes', 'disruption':'2'}],
            'trees':[{'key':'bt_use', 'name':'Use: ' + b0['label'], 'start':'barrier', 'rootKey':b0['key'], 'root':b0['label'],
                'node':{'id':'n1', 'type':'trigger', 'label':'Situation that may call for it', 'children':[{'id':'n2', 'type':'decision', 'label':'Are the criteria for using it met?', 'via':'then', 'children':[
                    {'id':'n3', 'type':'action', 'actionId':'a1', 'via':'answer', 'answer':'Yes', 'children':[]},
                    {'id':'n4', 'type':'outcome', 'label':'Do not use it now', 'via':'answer', 'answer':'No', 'children':[]}]}]}},
              {'key':'bt_other', 'name':'Threat playbook', 'start':'item', 'rootKey':bt['threats'][0].get('key', ''), 'node':{'id':'m1', 'type':'trigger', 'label':'x', 'children':[]}}]}
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(300)
        r = await pg.evaluate(f"""() => {{ const t = __tabletop, d = {json.dumps(bt)}; t.linkBowtie(d, 'test', true); t.linkTrees({json.dumps(trees)}, 'test', true);
            const X = t.X, ref = r => r.key ? 'k:' + r.key : r.id ? 'i:' + r.id : 'l:' + r.label.toLowerCase();
            X.path.threats = [ref(X.bowtie.threats[0])]; X.path.consequences = [ref(X.bowtie.consequences[0])];
            for (const m of X.modules) m.items = m.items.filter(i => i.kind !== 'decision'); delete X.play[ref(X.bowtie.threats[0].barriers[0])];
            t.setStep('scenario'); return [X.trees.list.map(x => x.start), ref(X.bowtie.threats[0].barriers[0])]; }}""")
        print('trees start', r); assert r[0] == ['barrier', 'item'], r
        ref0 = r[1]
        # the check flags the barrier tree with no decision point
        ck = await pg.evaluate("() => __tabletop.checks().map(c => c.t).filter(t => t.includes('has a decision tree'))")
        print('check', ck); assert len(ck) == 1 and b0['label'] in ck[0], ck
        # Scenario: the barrier offers + Decision point and says it has a tree
        row = await pg.evaluate(f"""() => {{ const s = document.querySelector('select[data-play="{ref0}"]'); const row = s.closest('.brow'); return [row.textContent, !!row.querySelector('[data-act="bar-decision"]')]; }}""")
        print('scenario row', row); assert 'has a decision tree' in row[0] and row[1], row
        await pg.click(f'.brow [data-act="bar-decision"][data-a="{ref0}"]'); await pg.wait_for_timeout(300)
        d = await pg.evaluate("() => { const X = __tabletop.X; for (const m of X.modules) for (const i of m.items) if (i.kind === 'decision') return i; return null; }")
        print('decision', d['question'], d['barrier'], d['tree'], [o['text'] for o in d['options']])
        assert d['barrier'] == ref0 and d['tree']['key'] == 'bt_use' and d['question'] == 'Use ' + b0['label'] + ' now?' and len(d['options']) == 2 and d['options'][1]['text'] == 'No: Do not use it now', d
        assert any(o['nodeId'] == 'n3' for o in d['options']), d['options']
        st = await pg.evaluate("() => [document.body.dataset.step || '', !!document.querySelector('select[data-dbarrier]'), document.querySelector('select[data-dbarrier]').value, document.querySelector('select[data-dbarrier]').parentNode.textContent]")
        print('decision panel', st[1:]); assert st[1] and st[2] == ref0 and 'decision tree: Use: ' in st[3] and 'Implemented' in st[3], st
        await pg.screenshot(path=out('tabletop_barrier_decision.png'))
        ck2 = await pg.evaluate("() => __tabletop.checks().map(c => c.t).filter(t => t.includes('has a decision tree'))")
        assert ck2 == [], ck2
        # Scenario now links to that decision point instead of offering a new one
        await pg.evaluate("__tabletop.setStep('scenario')"); await pg.wait_for_timeout(150)
        row2 = await pg.evaluate(f"""() => {{ const row = document.querySelector('select[data-play="{ref0}"]').closest('.brow'); return [!!row.querySelector('[data-item]'), !!row.querySelector('[data-act="bar-decision"]')]; }}""")
        print('scenario row after', row2); assert row2 == [True, False], row2
        # the About a barrier field: a barrier with no tree fills only the question; switching back keeps the barrier tree
        await pg.evaluate("__tabletop.setStep('decisions')"); await pg.wait_for_timeout(150)
        ref1 = 'k:' + b1['key'] if b1.get('key') else 'i:' + b1['id']
        await pg.select_option('select[data-dbarrier]', ref1); await pg.wait_for_timeout(200)
        d2 = await pg.evaluate("() => { for (const m of __tabletop.X.modules) for (const i of m.items) if (i.kind === 'decision') return i; }")
        print('switched', d2['barrier'], d2['tree']['key']); assert d2['barrier'] == ref1 and d2['tree']['key'] == 'bt_use', d2
        hint = await pg.evaluate("() => document.querySelector('select[data-dbarrier]').parentNode.textContent")
        assert 'no decision tree starts from this barrier yet' in hint, hint
        await pg.select_option('select[data-dbarrier]', ref0); await pg.wait_for_timeout(150)
        # facilitator guide names the barrier
        await pg.evaluate("__tabletop.setArea('present')"); await pg.wait_for_timeout(150)
        async with pg.expect_download() as dl: await pg.click('[data-act="export"][data-a="guide"]')
        path = out('tabletop_barrier_decision_guide.docx'); await (await dl.value).save_as(path)
        doc = docx.Document(path); text = '\n'.join(c.text for t in doc.tables for r in t.rows for c in r.cells)
        assert 'About the barrier' in text and b0['label'] + ' (Implemented; plays: Let players decide)' in text, text[:500]
        # a decision about a barrier that is gone: the check says so; a hostile value is refused
        bad = await pg.evaluate("""() => { const X = __tabletop.X; let d; for (const m of X.modules) for (const i of m.items) if (i.kind === 'decision') d = i;
            const keep = d.barrier; d.barrier = 'k:gone'; const c = __tabletop.checks().some(x => x.t.includes('no longer in the linked bowtie')); d.barrier = keep;
            const n = __tabletop.normalize(JSON.parse(JSON.stringify(X))); let nd; for (const m of n.modules) for (const i of m.items) if (i.kind === 'decision') nd = i;
            const h = JSON.parse(JSON.stringify(X)); for (const m of h.modules) for (const i of m.items) if (i.kind === 'decision') i.barrier = 'javascript:alert(1)';
            const hn = __tabletop.normalize(h); let hd; for (const m of hn.modules) for (const i of m.items) if (i.kind === 'decision') hd = i;
            return [c, nd.barrier === keep, hd.barrier]; }""")
        print('missing / saved / hostile', bad); assert bad == [True, True, ''], bad
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
