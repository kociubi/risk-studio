import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import DTREE_URL, APP_URL, CHROME, out, SAMPLE
import asyncio
from urllib.parse import quote
from playwright.async_api import async_playwright
# Barrier trees: a decision tree can start from a barrier. Started from the Bowtie page (panel and right-click menu), it opens on
# the Decision trees page with a first draft of the decision; the bowtie then marks the barrier and opens its tree.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1600, 'height':950}); await ctx.add_init_script(SAMPLE); errs = []
        bt = await ctx.new_page(); bt.on('pageerror', lambda e: errs.append('bowtie: ' + str(e)))
        await bt.goto(APP_URL); await bt.wait_for_timeout(500); await bt.evaluate("persist()")
        bar = await bt.evaluate("() => { const r = D.threats[0], x = r.barriers[0]; return {id:x.id, key:x.key, label:x.label}; }")
        await bt.evaluate("() => setMode('edit')"); await bt.evaluate(f"() => __bowtie.select('{bar['id']}')"); await bt.wait_for_timeout(150)
        p1 = await bt.evaluate("() => [[...document.querySelectorAll('#panel h3')].map(h => h.textContent).includes('Decision tree for this barrier'), document.querySelector('#panel a.dtbar') && document.querySelector('#panel a.dtbar').textContent]")
        print('barrier panel, no tree', p1); assert p1 == [True, '+ New decision tree'], p1
        m1 = await bt.evaluate(f"() => bowtieCtx('{bar['id']}').filter(Boolean).map(i => i.label).filter(Boolean)")
        print('menu, no tree', m1); assert 'New decision tree' in m1 and 'Open decision tree' not in m1, m1
        mk0 = await bt.evaluate(f"() => !!document.querySelector('#stage [data-id=\"{bar['id']}\"] .treemark')")
        assert not mk0
        # start the tree from the panel
        await bt.click('#panel a.dtbar'); await bt.wait_for_timeout(800)
        st = await bt.evaluate("""() => { const t = tree(), q = t.node.children[0];
            return {hash:location.hash, mode, start:t.start, side:t.side, rootId:t.rootId, rootKey:t.rootKey, root:t.root, name:t.name, trees:D.trees.length,
              q:q && q.type, answers:q && q.children.map(c => [c.answer, c.type]), act:q && actionById(q.children[0].actionId).links.map(l => l.id),
              linked:!!D.btLink, picker:[...document.querySelectorAll('[data-startpick] option')].filter(o => o.selected).map(o => o.value),
              root_sel:[...document.querySelectorAll('[data-rootpick] option')].filter(o => o.selected).map(o => o.value), toast:document.querySelector('#toast').textContent}; }""")
        print('started', st)
        assert st['hash'] == '' and st['mode'] == 'edit' and st['start'] == 'barrier' and st['side'] == 'prevention', st
        assert st['rootId'] == bar['id'] and st['rootKey'] == bar['key'] and st['root'] == bar['label'] and st['trees'] == 2, st   # the sample tree, then this one
        assert st['q'] == 'decision' and st['answers'] == [['Yes', 'action'], ['No', 'outcome']] and st['act'] == [bar['id']] and st['linked'], st
        assert st['picker'] == ['barrier'] and st['root_sel'][0].startswith('b:') and 'Started a decision tree' in st['toast'], st
        await bt.screenshot(path=out('barrier_tree_started.png'))
        # the same link again opens the tree instead of making a second one
        again = DTREE_URL + '#bnew=1&key=' + bar['key'] + '&id=' + bar['id'] + '&label=' + quote(bar['label']) + '&side=prevention'
        await bt.goto(again); await bt.wait_for_timeout(500)
        n2 = await bt.evaluate("() => [D.trees.length, tree().start, document.querySelector('#toast').textContent]")
        print('started again', n2); assert n2[0] == 2 and n2[1] == 'barrier' and 'Opened the decision tree' in n2[2], n2
        # switching what the tree starts from clears the root; Undo restores it
        await bt.select_option('[data-startpick]', 'threat'); await bt.wait_for_timeout(100)
        sw = await bt.evaluate("() => [tree().start, tree().side, tree().rootKey, tree().rootId]")
        await bt.keyboard.press('Control+z'); await bt.wait_for_timeout(100)
        un = await bt.evaluate("() => [tree().start, tree().rootId]")
        print('switch start', sw, un); assert sw == ['item', 'prevention', '', ''] and un == ['barrier', bar['id']], (sw, un)
        # the barrier's own row comes first in the barrier picker for its actions
        sc = await bt.evaluate("() => { LP.scope = ''; return lpScopes(tree()).map(x => x[1]); }")
        print('picker scopes', sc); assert sc[0] == 'This threat', sc
        # save and reopen keeps the start; a bad value falls back
        rt = await bt.evaluate("() => { const d = JSON.parse(JSON.stringify(D)), i = D.trees.findIndex(t => t.id === D.cur); const n = normalize(d); d.trees[i].start = '<b>'; return [n.trees[i].start, normalize(d).trees[i].start]; }")
        print('round trip', rt); assert rt == ['barrier', 'item'], rt
        # back on the Bowtie page: the barrier is marked, its panel and menu open the tree
        await bt.goto(APP_URL); await bt.wait_for_timeout(600)
        await bt.evaluate("() => setMode('edit')"); await bt.evaluate(f"() => __bowtie.select('{bar['id']}')"); await bt.wait_for_timeout(200)
        p2 = await bt.evaluate(f"""() => [!!document.querySelector('#stage [data-id="{bar['id']}"] .treemark'), document.querySelectorAll('#stage .treemark').length,
            [...document.querySelectorAll('#panel .dtrow b')].map(e => e.textContent), document.querySelector('#panel a.dtbar').textContent,
            bowtieCtx('{bar['id']}').filter(Boolean).map(i => i.label).filter(Boolean).includes('Open decision tree')]""")
        print('bowtie with tree', p2); assert p2[0] and p2[2][0].startswith('Use: ') and p2[3] == 'Open decision tree →' and p2[4], p2
        await bt.screenshot(path=out('barrier_tree_bowtie.png'))
        await bt.evaluate("() => setMode('view')"); await bt.wait_for_timeout(100)
        v = await bt.evaluate(f"() => [bowtieCtx('{bar['id']}').filter(Boolean).map(i => i.label).filter(Boolean), !!document.querySelector('#panel a.dtbar')]")
        print('view mode', v); assert 'Open decision tree' in v[0] and v[1], v
        await bt.click('#panel a.dtbar'); await bt.wait_for_timeout(600)
        op = await bt.evaluate("() => [location.pathname.endsWith('decision-tree.html'), mode, tree().start, tree().rootId]")
        print('open from bowtie', op); assert op[0] and op[1] == 'view' and op[2] == 'barrier' and op[3] == bar['id'], op
        # Undo after starting removes the new tree
        await bt.goto(DTREE_URL); await bt.wait_for_timeout(300)
        b2 = await bt.evaluate("() => { const r = D.btLink.threats[0].barriers[1]; return [r.id, r.key, r.label]; }")
        await bt.goto(DTREE_URL + '#bnew=1&id=' + b2[0] + '&key=' + b2[1] + '&label=' + quote(b2[2]) + '&side=prevention'); await bt.wait_for_timeout(500)
        n3 = await bt.evaluate("() => D.trees.length"); await bt.keyboard.press('Control+z'); await bt.wait_for_timeout(150)
        n4 = await bt.evaluate("() => D.trees.length"); print('undo new tree', n3, n4); assert n3 == 3 and n4 == 2, (n3, n4)
        # hostile text in the link stays text
        await bt.goto(DTREE_URL + '#bnew=1&id=zz9&key=%3Cb%3E&label=' + quote('<img src=x onerror="window.__pw=1">') + '&side=mitigation'); await bt.wait_for_timeout(500)
        hz = await bt.evaluate("() => [tree().root, tree().rootKey, tree().side, window.__pw === 1, !!document.querySelector('#stage img, #panel img')]")
        print('hostile link', hz); assert hz[0].startswith('<img') and hz[1] == '' and hz[2] == 'mitigation' and not hz[3] and not hz[4], hz
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
