import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import NO_FS_API, TABLETOP_URL, APP_URL, CHROME, out, SAMPLE
import asyncio, json, docx
from playwright.async_api import async_playwright
# Barrier status list (Tabletop > Present): every barrier in the exercise's bowtie, escalation barriers included, with its
# implementation status and, for barriers on the threat path, how it plays. Escalation barriers survive a save and reopen.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(accept_downloads=True, viewport={'width':1400, 'height':900}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        bt = await pg.evaluate("""() => { const d = buildFromSpec(TEMPLATES.find(t => t.id === 'ami_mdms_disconnect'));
            const b0 = d.threats[0].barriers[0]; b0.status = 'implemented'; d.threats[0].barriers.slice(1).forEach(x => x.status = 'planned');
            b0.escalations = [{id:'ef1', label:'Admin account <b>shared</b>', desc:'', barriers:[{id:'eb1', label:'Break-glass review', status:'in_progress'}]}];
            d.consequences[0].barriers.forEach(x => x.status = 'not_implemented');
            return d; }""")
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(300)
        n = await pg.evaluate(f"""() => {{ const t = __tabletop, d = {json.dumps(bt)}; t.linkBowtie(d, 'test', true);
            const X = t.X, ref = r => r.key ? 'k:' + r.key : r.id ? 'i:' + r.id : 'l:' + r.label.toLowerCase();
            X.path.threats = [ref(X.bowtie.threats[0])]; X.path.consequences = [];
            X.play[ref(X.bowtie.threats[0].barriers[0])] = 'degraded';
            const all = X.bowtie.threats.concat(X.bowtie.consequences).reduce((s, r) => s + r.barriers.length + r.barriers.reduce((e, b) => e + (b.esc || []).length, 0), 0);
            return [all, X.bowtie.threats[0].barriers[0].esc]; }}""")
        print('barriers in bowtie', n); assert n[1] and n[1][0]['label'] == 'Break-glass review' and n[1][0]['factor'] == 'Admin account <b>shared</b>' and n[1][0]['status'] == 'in_progress', n
        # preview: the tile and the table, text escaped
        await pg.evaluate("__tabletop.setArea('present')"); await pg.wait_for_timeout(150)
        await pg.click('[data-act="out-sel"][data-a="barriers"]'); await pg.wait_for_timeout(150)
        pv = await pg.evaluate("() => [document.querySelectorAll('.docprev table:has(thead) tbody tr').length, document.querySelector('.docprev').textContent, !!document.querySelector('.docprev b b')]")
        print("preview rows", pv[0], n[0], "Degraded" in pv[1]); assert pv[0] == n[0] and 'Barrier implementation status' in pv[1] and 'Yes: Degraded' in pv[1] and not pv[2], pv[0]
        await pg.screenshot(path=out('barrier_status_preview.png'))
        # Word export
        async with pg.expect_download() as d: await pg.click('[data-act="export"][data-a="barriers"]')
        dl = await d.value; path = out('barrier_status.docx'); await dl.save_as(path)
        doc = docx.Document(path); rows = [[c.text for c in r.cells] for t in doc.tables for r in t.rows]
        text = '\n'.join(p.text for p in doc.paragraphs) + '\n' + '\n'.join(' | '.join(r) for r in rows)
        print('file', dl.suggested_filename); assert dl.suggested_filename.endswith('-barrier-status.docx')
        b0 = bt['threats'][0]['barriers'][0]['label']
        assert any(len(r) > 3 and r[1] == b0 and r[2] == 'Implemented' and r[3] == 'Yes: Degraded' for r in rows), rows[:6]
        assert any(len(r) > 3 and r[1].startswith('Break-glass review (escalation barrier for Admin account <b>shared</b>') and r[2] == 'In progress' and r[3] == 'No' for r in rows)
        assert any(len(r) > 3 and r[2] == 'Not implemented' for r in rows) and 'Implemented 1' in text and 'Planned ' in text
        # escalation barriers are kept through a save and reopen (normalize)
        kept = await pg.evaluate("() => { const X2 = __tabletop.normalize(JSON.parse(JSON.stringify(__tabletop.X))); return X2.bowtie.threats[0].barriers[0].esc; }")
        print('after reopen', kept); assert kept == n[1], kept
        # no bowtie: the list says so
        nob = await pg.evaluate("() => { const X = __tabletop.X, s = X.bowtie; X.bowtie = null; const d = __tabletop.DOCS.barriers(); X.bowtie = s; return d.blocks.map(b => b.text || '').join(' '); }")
        print('no bowtie', nob); assert 'No bowtie is linked' in nob, nob
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
