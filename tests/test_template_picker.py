import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, CHROME, out, SAMPLE, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# Starting a bowtie from a template or the guided builder (journeys B2, B3): the template list has a find box that filters
# cards by name, top event, hazard, source, category or system and says when nothing matches; a new dialog opens at its top
# (the builder no longer opens scrolled to where the template list was); a confirmation says what was started and that Undo
# brings the old bowtie back, and nothing is said when the question about unsaved changes is cancelled; going back to a
# custom scenario in the builder keeps a title, hazard and top event that were typed.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1400, 'height':900}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(200)
        vis = "() => [...document.querySelectorAll('#mBody .card[data-find]')].filter(c => !c.hidden).map(c => c.dataset.tpl)"
        all_ = await pg.evaluate(vis); n = await pg.evaluate("TEMPLATES.length"); print('cards', len(all_), 'templates', n); assert len(all_) == n
        await pg.fill('#tplFind', 'ransomware'); await pg.wait_for_timeout(100)
        r = await pg.evaluate(vis); hint = await pg.evaluate("document.getElementById('tplNone').textContent"); print('ransomware', r, hint)
        finds = await pg.evaluate("ids => ids.map(id => document.querySelector('[data-tpl=\"' + id + '\"]').dataset.find)", r)
        assert r and all('ransomware' in f for f in finds) and 'match' in hint, finds
        await pg.fill('#tplFind', 'head end system'); await pg.wait_for_timeout(100)
        r2 = await pg.evaluate(vis); print('by system', len(r2)); assert 0 < len(r2) < n
        hid = await pg.evaluate("() => [...document.querySelectorAll('#mBody .cat[data-tcat]')].filter(h => h.hidden).length"); assert hid > 0
        await pg.fill('#tplFind', 'zzz nothing'); await pg.wait_for_timeout(100)
        assert await pg.evaluate(vis) == [] and 'No template matches' in await pg.evaluate("document.getElementById('tplNone').textContent")
        assert await pg.evaluate("!document.querySelector('[data-tpl=\"__builder\"]').hidden")
        await pg.fill('#tplFind', '<img src=x onerror=window.__x=1>'); await pg.wait_for_timeout(100); assert await pg.evaluate("window.__x") is None
        await pg.fill('#tplFind', ''); await pg.wait_for_timeout(100); assert len(await pg.evaluate(vis)) == n
        await pg.screenshot(path=out('template_picker.png'))
        # a template that opens the builder: the builder starts at its top
        await pg.evaluate("() => document.getElementById('mBody').scrollTop = 1500")
        sid = await pg.evaluate("() => TEMPLATES.find(t => t.systems && Object.keys(t.systems).length && t.cat !== 'Cybersecurity').id")
        await pg.click(f'#mBody [data-tpl="{sid}"]'); await pg.wait_for_timeout(300)
        st = await pg.evaluate("[document.getElementById('mTitle').textContent, document.getElementById('mBody').scrollTop]"); print('builder', st); assert st == ['Guided builder', 0], st
        # custom scenario keeps what was typed; picking a scenario fills it again
        await pg.fill('#wTitle', 'My own title'); await pg.fill('#wTop', 'My top event')
        await pg.select_option('#wDom', 'cyber'); await pg.wait_for_timeout(100)
        kept = await pg.evaluate("[wTitle.value, wTop.value, wHazard.value]"); print('kept', kept); assert kept[:2] == ['My own title', 'My top event'], kept
        scen = await pg.evaluate("() => document.querySelector('#wScen option:nth-child(2)').value")
        await pg.select_option('#wScen', scen); await pg.wait_for_timeout(100)
        filled = await pg.evaluate("wTitle.value"); assert filled != 'My own title', filled
        # Create: one confirmation once the bowtie is on screen
        await pg.click('#wGo'); await pg.wait_for_timeout(400)
        t = await pg.evaluate("[document.getElementById('toast').textContent, D.title]"); print('built', t); assert t[0].startswith('Built ' + t[1]) and 'Undo gets the old bowtie back' in t[0], t
        # a plain template: confirmation, Undo restores
        before = await pg.evaluate("D.title")
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(200)
        pid = await pg.evaluate("() => TEMPLATES.filter(t => !(t.systems && Object.keys(t.systems).length) && !t.builtin)[2].id")
        await pg.click(f'#mBody [data-tpl="{pid}"]'); await pg.wait_for_timeout(300)
        t2 = await pg.evaluate("[document.getElementById('toast').textContent, D.title]"); print('template', t2); assert t2[0].startswith('Started from template: ') and t2[1] != before, t2
        await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(200); assert await pg.evaluate("D.title") == before
        # unsaved changes and Cancel: no confirmation, nothing replaced
        await pg.evaluate("() => { FILELINK.changed(); document.getElementById('toast').textContent = ''; }")
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(200)
        await pg.click(f'#mBody [data-tpl="{pid}"]'); await pg.wait_for_timeout(300)
        cancel = await pg.evaluate("() => { const b = [...document.querySelectorAll('#mFoot button, #mBody button')].find(x => /cancel/i.test(x.textContent)); if (b) b.click(); return !!b; }")
        await pg.wait_for_timeout(200)
        t3 = await pg.evaluate("[document.getElementById('toast').textContent, D.title]"); print('cancelled', cancel, t3); assert cancel and 'Started from template' not in t3[0] and t3[1] == before, t3
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
