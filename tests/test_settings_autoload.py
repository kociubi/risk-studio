import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, CHROME, NO_FS_API, ROOT
import asyncio
from playwright.async_api import async_playwright
# settings.json next to the app (journey X20): served from a web server, the first page in a tab reads ./settings.json and
# uses it for what this browser has not set: it reloads once, says so, and the Bowtie page picks up the lists. A setting the
# browser already has wins. A file that isn't a settings file is not used and the page says why. No file: nothing happens.
SETTINGS = ROOT / 'settings.json'
GOOD = {'format':'risk-studio-settings', 'version':1, 'general':{'keepInTab':False, 'descriptionTab':'preview'},
        'bowtie':{'owners':['Storm Desk', 'Billing Team']}, 'trees':{'panel':'collapsed', 'display':{'legend':False}}}
async def main():
    if os.environ.get('FILE_URLS'): print('skipped: needs the pages served over http'); return
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(**CHROME); errs = []
            # 1. no file: nothing happens
            ctx0 = await b.new_context(); await ctx0.add_init_script(NO_FS_API); pg0 = await ctx0.new_page(); pg0.on('pageerror', lambda e: errs.append(str(e)))
            await pg0.goto(DTREE_URL); await pg0.wait_for_timeout(800)
            none = await pg0.evaluate("[localStorage.getItem('decision-trees.panel'), sessionStorage.getItem('riskstudio.autoSettings'), RS.tabOnly()]"); print('no file', none)
            assert none[:2] == [None, 'done'], none
            default_tab = none[2]
            # 2. a fresh browser: applied once, with a message; the privacy switch is left alone
            GOOD['general']['keepInTab'] = not default_tab   # the file asks for the other choice; it is not applied
            SETTINGS.write_text(json.dumps(GOOD))
            ctx = await b.new_context(); await ctx.add_init_script(NO_FS_API); pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            msgs = []; pg.on('console', lambda m: msgs.append(m.text))
            await pg.goto(DTREE_URL); await pg.wait_for_timeout(1500)
            st = await pg.evaluate("[localStorage.getItem('decision-trees.panel'), D.settings.legend, document.getElementById('toast').textContent, sessionStorage.getItem('riskstudio.autoSettings'), RS.tabOnly()]")
            print('applied', st)
            assert st[0] == 'collapsed' and st[1] is False and "settings.json" in st[2] and st[3] == 'done' and st[4] == default_tab, st
            await pg.goto(APP_URL); await pg.wait_for_timeout(900)
            owners = await pg.evaluate("() => { try { return JSON.parse(RS.store.getItem('bowtie-studio.owners')); } catch(e) { return null; } }"); print('owners', owners)
            assert owners and 'Storm Desk' in owners and 'Billing Team' in owners, owners
            assert not [m for m in msgs if 'Content Security' in m or 'Refused' in m], msgs
            # 3. what the browser already set wins (a new tab in a browser that set the panel itself)
            await pg.evaluate("localStorage.setItem('decision-trees.panel', 'open')")
            pg2 = await ctx.new_page(); await pg2.goto(DTREE_URL); await pg2.wait_for_timeout(1200)
            kept = await pg2.evaluate("localStorage.getItem('decision-trees.panel')"); print('kept', kept); assert kept == 'open', kept
            # 4. a file that isn't a settings file is not used, and the page says why
            SETTINGS.write_text(json.dumps({'format':'something-else'}))
            ctx3 = await b.new_context(); await ctx3.add_init_script(NO_FS_API); pg3 = await ctx3.new_page()
            await pg3.goto(DTREE_URL); await pg3.wait_for_timeout(1000)
            bad = await pg3.evaluate("[document.getElementById('toast').textContent, localStorage.getItem('decision-trees.panel')]"); print('bad', bad)
            assert 'was not used: it is not a Risk Studio settings file' in bad[0] and bad[1] is None, bad
            print('errors', errs); assert not errs, errs
            await b.close()
    finally:
        if SETTINGS.exists(): SETTINGS.unlink()
asyncio.run(main())
