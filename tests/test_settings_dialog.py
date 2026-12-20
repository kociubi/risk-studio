import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, NO_FS_API, SAMPLE
import asyncio
from playwright.async_api import async_playwright
# File > Settings… on all three pages: one dialog with the page's display options (the panel's Show section; the
# Tabletop page has none), auto-save, Keep work in this tab only and Clear data. Changes apply at once, can be undone,
# and agree with the panel and the File menu.

async def open_settings(pg):
    await pg.click('#bFile'); await pg.click('#bSettings'); await pg.wait_for_selector('#setDone')
    assert await pg.text_content('#mTitle') == 'Settings'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        # Bowtie: display options, theme, undo, and the panel agrees
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        await open_settings(pg)
        boxes = await pg.evaluate("() => [...document.querySelectorAll('#setShow [data-bind]')].map(e => e.dataset.bind)")
        print('bowtie settings', boxes)
        assert boxes[0] == 'theme' and {'showType', 'showOwner', 'showStatus', 'showRef', 'legend'} <= set(boxes), boxes
        before = await pg.evaluate("D.settings.showOwner !== false")
        await pg.click('#setShow [data-bind="showOwner"]'); await pg.wait_for_timeout(100)
        assert await pg.evaluate("D.settings.showOwner !== false") != before
        themes = await pg.evaluate("() => [...document.querySelectorAll('#setShow select[data-bind=theme] option')].map(o => o.value)")
        await pg.select_option('#setShow select[data-bind=theme]', themes[-1]); await pg.wait_for_timeout(100)
        assert await pg.evaluate("D.settings.theme") == themes[-1]
        assert themes[-1] in await pg.evaluate("RS.store.getItem(RS.key('bowtie'))"), 'saved'
        # auto-save mirrors the File menu (disabled here: the test browser has no file access API)
        assert await pg.is_disabled('#setAuto') == await pg.is_disabled('#fAuto')
        await pg.click('#setDone'); assert await pg.evaluate("document.getElementById('modal').hidden")
        await pg.click('#bUndo'); await pg.wait_for_timeout(100)
        assert await pg.evaluate("D.settings.theme") != themes[-1], 'Undo takes back a settings change'
        panel_owner = await pg.evaluate("() => { const e = document.querySelector('#panel [data-bind=showOwner]'); return e ? e.checked : null; }")
        assert panel_owner == (await pg.evaluate("D.settings.showOwner !== false")), panel_owner
        # Keep work in this tab only: asks, then comes back to Settings with the box ticked
        await open_settings(pg)
        await pg.click('#setTab'); await pg.wait_for_selector('#mFoot [data-wsb="1"]'); await pg.click('#mFoot [data-wsb="1"]')
        await pg.wait_for_selector('#setDone')
        assert await pg.evaluate("RS.tabOnly()") and await pg.is_checked('#setTab') and await pg.evaluate("document.getElementById('fTabOnly').checked")
        await pg.click('#setTab'); await pg.wait_for_selector('#mFoot [data-wsb="1"]'); await pg.click('#mFoot [data-wsb="1"]'); await pg.wait_for_selector('#setDone')
        assert not await pg.evaluate("RS.tabOnly()") and not await pg.is_checked('#setTab')
        # Clear data opens its own question (cancelled here)
        await pg.click('#setClear'); await pg.wait_for_timeout(100)
        assert 'Clear Risk Studio data' in await pg.text_content('#mTitle')
        await pg.click('#mFoot [data-wsb="0"]')
        # Decision trees: its own display options
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(300)
        await open_settings(pg)
        boxes = await pg.evaluate("() => [...document.querySelectorAll('#setShow [data-bind]')].map(e => e.dataset.bind)")
        print('trees settings', boxes); assert boxes == ['theme', 'showBadges', 'showDesc', 'legend'], boxes
        before = await pg.evaluate("D.settings.showBadges !== false")
        await pg.click('#setShow [data-bind="showBadges"]'); await pg.wait_for_timeout(100)
        assert await pg.evaluate("D.settings.showBadges !== false") != before
        await pg.click('#setDone')
        # Tabletop: no display options, the rest is there
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(300)
        await open_settings(pg)
        assert not await pg.query_selector('#setShow') and await pg.query_selector('#setTab') and await pg.query_selector('#setClear') and await pg.query_selector('#setAuto')
        await pg.click('#setDone')
        assert errs == [], errs
        print('settings dialog: ok')
        await b.close()
asyncio.run(main())
