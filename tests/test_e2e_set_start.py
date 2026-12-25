import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, CHROME, out, NO_FS_API
import asyncio
from playwright.async_api import async_playwright
# Starting from an end-to-end set (journey E1): when the set's template opens the guided builder, the builder says it starts
# a new scenario (title, note with the set's trees, button "Create bowtie and start scenario"); the plain builder does not;
# the Decision trees page then opens on the set's first tree.
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1400, 'height':900}); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        # the plain builder: no scenario note
        await pg.evaluate("openBuilder()"); await pg.wait_for_timeout(200)
        plain = await pg.evaluate("[mTitle.textContent, !!document.querySelector('#mBody .wsnote'), wGo.textContent]"); print('plain', plain)
        assert plain == ['Guided builder', False, 'Create bowtie'], plain
        await pg.evaluate("closeModal()")
        # a set whose template opens the builder
        sid = await pg.evaluate("() => Object.keys(RS.SETS).find(k => { const t = TEMPLATES.find(t => t.id === k); return t && t.systems && Object.keys(t.systems).length; })")
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(200)
        await pg.click(f'#mBody [data-tpl="{sid}"] [data-e2e]'); await pg.wait_for_timeout(300)
        st = await pg.evaluate("[mTitle.textContent, (document.querySelector('#mBody .wsnote') || {}).textContent || '', wGo.textContent]"); print('set builder', st)
        n = await pg.evaluate(f"RS.SETS['{sid}'].trees.length")
        assert st[0] == 'Guided builder: new scenario' and 'New end-to-end scenario' in st[1] and f'{n} decision tree' in st[1] and 'turns on end-to-end mode' in st[1] and st[2] == 'Create bowtie and start scenario', st
        await pg.screenshot(path=out('e2e_set_builder.png'))
        # closing it forgets the new-scenario intent
        await pg.click('#mClose'); await pg.evaluate("openBuilder()"); await pg.wait_for_timeout(200)
        assert await pg.evaluate("wGo.textContent") == 'Create bowtie'
        await pg.evaluate("closeModal()")
        await pg.evaluate("openTemplates()"); await pg.wait_for_timeout(200)
        await pg.click(f'#mBody [data-tpl="{sid}"] [data-e2e]'); await pg.wait_for_timeout(300)
        await pg.click('#wGo'); await pg.wait_for_timeout(500)
        on = await pg.evaluate("[RS.isOn(), RS.list().length, document.getElementById('toast').textContent]"); print('started', on); assert on[0] and on[1] == 1 and on[2].startswith('New scenario'), on
        # Decision trees opens on the set's first tree
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(800)
        cur = await pg.evaluate(f"() => [D.trees.findIndex(t => t.id === D.cur), D.trees.filter(t => t.start !== 'barrier').length, D.trees[0].name, RS.SETS['{sid}'].trees.length, D.trees[0].start || 'item']"); print('trees', cur)
        assert cur[0] == 0 and cur[1] == cur[3] and cur[4] == 'item', cur   # the set's own trees first; barrier starter trees follow
        print('errors', errs); assert not errs, errs
        await b.close()
asyncio.run(main())
