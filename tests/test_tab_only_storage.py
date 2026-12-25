import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, NO_FS_API, default_storage
import asyncio
from playwright.async_api import async_playwright
# Tab-only storage (on by default; File > Keep work in this tab only): documents stay in this tab's sessionStorage, out of
# localStorage (which every page opened from disk can read). A fresh browser starts with it on; a browser that already
# holds work asks once before moving it. The three pages still share the work in the tab, a new tab can't see it,
# closing the tab with work not saved to a file asks first (moving between Risk Studio pages doesn't), and turning it
# off moves the work back.
DOCS = ['bowtie-studio.v1', 'decision-trees.v1', 'tabletop.v1']
STATE = "() => { const o = {local:{}, session:{}}; for (const [n, st] of [['local', localStorage], ['session', sessionStorage]]) for (let i = 0; i < st.length; i++) o[n][st.key(i)] = st.getItem(st.key(i)); return o; }"

async def menu_toggle(pg, confirm=True):
    await pg.click('#bFile'); await pg.click('#fTabOnly'); await pg.wait_for_selector('#mFoot [data-wsb="1"]')
    await pg.click('#mFoot [data-wsb="%d"]' % (1 if confirm else 0)); await pg.wait_for_timeout(200)

async def main():
    default_storage()
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME); errs = []
        # A fresh browser: on by default, and the work never touches localStorage.
        ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        assert await pg.evaluate("RS.tabOnly()") and await pg.evaluate("localStorage.getItem('riskstudio.storage')") == 'tab'
        assert await pg.evaluate("document.getElementById('modal').hidden"), 'nothing to ask in a fresh browser'
        await pg.evaluate("() => mutate(() => { D.title = 'Fresh default'; })")
        st = await pg.evaluate(STATE)
        assert 'Fresh default' in st['session'].get('bowtie-studio.v1', '') and 'bowtie-studio.v1' not in st['local'], st
        await ctx.close()
        # A browser that holds work from before: nothing moves until the person says so, asked once per tab.
        OLD = "try { if (!sessionStorage.getItem('seeded')) { sessionStorage.setItem('seeded', '1'); if (!localStorage.getItem('bowtie-studio.v1')) localStorage.setItem('bowtie-studio.v1', JSON.stringify({title:'Old work', threats:[], consequences:[]})); } } catch (e) {}"
        for choice, want_tab in (('Ask me later', None), ("Keep using the browser's storage", False), ('Move it into this tab', True)):
            ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(NO_FS_API); await ctx.add_init_script(OLD)
            pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(APP_URL); await pg.wait_for_timeout(400)
            assert await pg.text_content('#mTitle') == 'Keep your work in this tab only?', 'asks about the work from before'
            assert not await pg.evaluate("RS.tabOnly()") and await pg.evaluate("localStorage.getItem('riskstudio.storage')") is None
            await pg.click('#mFoot button:has-text("%s")' % choice); await pg.wait_for_timeout(200)
            st = await pg.evaluate(STATE)
            # a new tab opens blank, so the old bowtie waits under riskstudio.last.bowtie for File > Restore last session
            old_in = lambda area: any('Old work' in v for v in st[area].values())
            print(choice, '->', st['local'].get('riskstudio.storage'), 'old work in local', old_in('local'), 'in session', old_in('session'))
            if want_tab is None:
                assert 'riskstudio.storage' not in st['local'] and old_in('local') and not old_in('session')
                await pg.reload(); await pg.wait_for_timeout(300)
                assert await pg.evaluate("document.getElementById('modal').hidden"), 'asked once per tab'
                p2 = await ctx.new_page(); await p2.goto(APP_URL); await p2.wait_for_timeout(300)
                assert await p2.text_content('#mTitle') == 'Keep your work in this tab only?', 'a new tab asks again'
            elif want_tab:
                assert st['local'].get('riskstudio.storage') == 'tab' and old_in('session') and not old_in('local')
                await pg.reload(); await pg.wait_for_timeout(300); await pg.click('#bFile'); await pg.click('#bRestoreLast'); await pg.wait_for_timeout(500)
                assert await pg.evaluate("D.title") == 'Old work', 'Restore last session brings it back in this tab'
            else:
                assert st['local'].get('riskstudio.storage') == 'browser' and old_in('local') and not old_in('session')
            await ctx.close()
        # The rest starts from browser storage chosen in File > Settings, as a person who said Keep would.
        ctx = await b.new_context(viewport={'width':1300, 'height':900}); await ctx.add_init_script(NO_FS_API)
        await ctx.add_init_script("try { if (!localStorage.getItem('riskstudio.storage')) localStorage.setItem('riskstudio.storage', 'browser'); } catch (e) {}")
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        await pg.evaluate("() => mutate(() => { D.title = 'Tab only test'; })")
        st = await pg.evaluate(STATE)
        assert 'Tab only test' in st['local'].get('bowtie-studio.v1', ''), 'browser storage keeps it in localStorage'
        assert not await pg.evaluate("RS.tabOnly()")
        # Cancel leaves everything as it was.
        await menu_toggle(pg, confirm=False)
        assert not await pg.evaluate("RS.tabOnly()") and not await pg.is_checked('#fTabOnly')
        # Turn it on: the work moves into this tab, settings (display options, the owners list) stay.
        await pg.evaluate("() => { localStorage.setItem('bowtie-studio.panel', 'open'); localStorage.setItem('bowtie-studio.owners', JSON.stringify(['Pat'])); }")
        await menu_toggle(pg)
        st = await pg.evaluate(STATE)
        print('on: local keys', sorted(st['local'])); print('on: session keys', sorted(st['session']))
        assert st['local'].get('riskstudio.storage') == 'tab'
        assert not any(k in st['local'] for k in DOCS + ['bowtie-studio.v1.unsaved']), st['local']
        assert 'Tab only test' in st['session'].get('bowtie-studio.v1', '')
        assert 'Pat' in st['local'].get('bowtie-studio.owners', '') and 'bowtie-studio.owners' not in st['session'], 'settings lists stay in localStorage'
        assert st['local'].get('bowtie-studio.panel') == 'open', 'display settings stay in localStorage'
        assert await pg.is_checked('#fTabOnly')
        # Edits now go to this tab only.
        await pg.evaluate("() => mutate(() => { D.title = 'Tab only edit'; })")
        st = await pg.evaluate(STATE)
        assert 'Tab only edit' in st['session']['bowtie-studio.v1'] and 'bowtie-studio.v1' not in st['local']
        # Moving between the pages in this tab keeps the work and asks nothing.
        dialogs = []; pg.on('dialog', lambda d: (dialogs.append(d.type), asyncio.ensure_future(d.dismiss())))
        await pg.click('#toolSeg a[href="decision-tree.html"]'); await pg.wait_for_url('**/decision-tree.html*'); await pg.wait_for_timeout(400)
        assert 'Tab only edit' in (await pg.evaluate("RS.store.getItem('bowtie-studio.v1')") or ''), 'the trees page sees the bowtie in this tab'
        assert await pg.evaluate("RS.tabOnly()")
        await pg.click('#toolSeg a[href="index.html"]'); await pg.wait_for_url('**/index.html*'); await pg.wait_for_timeout(400)
        assert await pg.evaluate("D.title") == 'Tab only edit', 'the bowtie page reopens the tab\'s work'
        assert dialogs == [], dialogs
        # A new tab can't see it: blank pages, nothing in localStorage.
        other = await ctx.new_page(); other.on('pageerror', lambda e: errs.append(str(e)))
        await other.goto(APP_URL); await other.wait_for_timeout(300)
        assert await other.evaluate("D.title") != 'Tab only edit'
        st2 = await other.evaluate(STATE)
        assert not any('Tab only' in v for v in list(st2['local'].values()) + list(st2['session'].values())), st2
        await other.goto(TABLETOP_URL); await other.wait_for_timeout(300)
        assert not await other.evaluate("Object.keys(localStorage).some(k => k === 'tabletop.v1')")
        await other.close()
        # Closing the tab with changes not saved to a file asks first.
        await pg.evaluate("() => mutate(() => { D.title = 'Unsaved in tab'; })")
        assert await pg.evaluate("RS.store.getItem('bowtie-studio.v1.unsaved')") == '1'
        await pg.wait_for_timeout(5200)   # past the window that follows a move between pages
        await pg.close(run_before_unload=True); await asyncio.sleep(0.5)
        print('dialogs on close', dialogs); assert 'beforeunload' in dialogs, dialogs
        # A fresh tab in tab-only mode: turning it off moves the tab's work back to localStorage.
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(300)
        await pg.evaluate("() => mutate(() => { D.title = 'Back to browser'; })")
        assert await pg.is_checked('#fTabOnly') or (await pg.evaluate("RS.tabOnly()"))
        await menu_toggle(pg)
        st = await pg.evaluate(STATE)
        assert st['local'].get('riskstudio.storage') == 'browser' and 'Back to browser' in st['local'].get('bowtie-studio.v1', ''), st['local']
        assert 'bowtie-studio.v1' not in st['session']
        # Clear data keeps the switch as chosen.
        await pg.evaluate("RS.setTabOnly(true)")
        await pg.evaluate("RS.clearData()"); await pg.wait_for_selector('#mFoot [data-wsb]'); await pg.click('#mFoot button.primary'); await pg.wait_for_timeout(600)
        assert await pg.evaluate("localStorage.getItem('riskstudio.storage')") == 'tab'
        await pg.evaluate("RS.setTabOnly(false)")
        # A tampered switch value is just "off".
        await pg.evaluate("localStorage.setItem('riskstudio.storage', '<img src=x onerror=window.__x=1>')"); await pg.reload(); await pg.wait_for_timeout(300)
        assert not await pg.evaluate("RS.tabOnly()") and not await pg.evaluate("!!window.__x")
        # The other pages have the switch too.
        for url in (DTREE_URL, TABLETOP_URL):
            await pg.goto(url); await pg.wait_for_timeout(300); await pg.click('#bFile')
            assert await pg.is_visible('#fTabOnly'), url
            await pg.keyboard.press('Escape')
        assert errs == [], errs
        print('tab-only storage: ok')
        await b.close()
asyncio.run(main())
