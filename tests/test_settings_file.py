"""File ▸ Settings… ▸ Save settings to a file / Load settings from a file.
Saving writes one JSON file for all three pages: display options of the open bowtie and trees, auto-save, the view choices
each page remembers, the description tab and Keep work in this tab only, and nothing of the work itself (no documents,
owners, custom apps or hosting). Loading it in a fresh browser, from any page, asks first (Cancel changes nothing), then
applies every setting and reloads; a change to Keep work in this tab only goes through its own question. A hostile or
malformed file is untrusted input: unknown fields, wrong types, prototype keys and markup are ignored, nothing outside the
listed storage keys is written, no script runs, and wrong files (not settings, another version, nothing usable, over 1 MB)
are refused with a message.
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, TABLETOP_URL, CHROME, NO_FS_API, SAMPLE
import asyncio, json, pathlib, tempfile
from playwright.async_api import async_playwright

TMP = pathlib.Path(tempfile.mkdtemp(prefix='rs-settings-'))
PWN = "window.__pwn = n => { (window.__hits = window.__hits || []).push(n); };"


async def open_settings(pg):
    await pg.click('#bFile'); await pg.click('#bSettings'); await pg.wait_for_selector('#setLoadFile')


async def load(pg, path, confirm=True):
    """Settings ▸ Load settings from a file…; returns the question's text, or the toast when there is no question."""
    await open_settings(pg)
    async with pg.expect_file_chooser() as fc: await pg.click('#setLoadFile')
    await (await fc.value).set_files(str(path)); await pg.wait_for_timeout(400)
    title = await pg.evaluate("() => { const m = document.querySelector('#mTitle'); return m && m.offsetParent ? m.textContent : ''; }")
    if title != 'Load these settings?':
        return 'toast: ' + await pg.evaluate("() => document.querySelector('#toast').textContent")
    body = await pg.text_content('#mBody')
    await pg.click('#mFoot button:has-text("Load settings")' if confirm else '#mFoot button:has-text("Cancel")')
    return body


def write(name, obj):
    f = TMP / name; f.write_text(obj if isinstance(obj, str) else json.dumps(obj), encoding='utf-8'); return f


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        errs = []

        # ---------- save ----------
        ctx = await b.new_context(accept_downloads=True, viewport={'width': 1300, 'height': 900})
        await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(400)
        await pg.evaluate("() => mutate(() => { D.settings.showDesc = true; D.settings.legend = false; })")
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(400)
        await pg.goto(APP_URL); await pg.wait_for_timeout(400)
        themes = await pg.evaluate("() => Object.keys(THEMES)"); theme = themes[-1]
        await pg.evaluate("""() => { localStorage.setItem('bowtie-studio.mode', 'tview'); localStorage.setItem('bowtie-studio.panel', 'collapsed');
            localStorage.setItem('bowtie-studio.autosave', '1'); localStorage.setItem('bowtie-studio.sections', JSON.stringify({owners:false, lib:true}));
            localStorage.setItem('bowtie-studio.table', JSON.stringify({side:'R', esc:false, xlDesc:true}));
            localStorage.setItem('decision-trees.tableScope', 'all'); localStorage.setItem('decision-trees.xlDesc', '1');
            localStorage.setItem('tabletop.mode', 'table:view'); localStorage.setItem('risk-studio.mdTab', 'preview'); }""")
        await pg.reload(); await pg.wait_for_timeout(500)   # the page reads its view choices when it opens
        await pg.evaluate("(theme) => mutate(() => { D.settings.theme = theme; D.settings.showCodes = true; D.settings.showOwner = false; })", theme)
        await open_settings(pg)
        hint = await pg.text_content('#mBody .setfilehint'); print('hint:', hint)
        async with pg.expect_download() as d: await pg.click('#setSaveFile')
        dl = await d.value; saved = TMP / dl.suggested_filename; await dl.save_as(saved)
        data = json.loads(saved.read_text(encoding='utf-8'))
        print('saved', dl.suggested_filename, json.dumps(data, sort_keys=True)[:400])
        assert dl.suggested_filename == 'risk-studio.settings.json'
        assert data['format'] == 'risk-studio-settings' and data['version'] == 1
        assert set(data) <= {'format', 'version', 'saved', 'general', 'bowtie', 'trees', 'tabletop'}, set(data)
        bt, tr, tt = data['bowtie'], data['trees'], data['tabletop']
        assert bt['display']['theme'] == theme and bt['display']['showCodes'] is True and bt['display']['showOwner'] is False
        assert bt['area'] == 'tview' and bt['panel'] == 'collapsed' and bt['autoSave'] is True
        assert bt['sections'] == {'owners': False, 'lib': True} and bt['table'] == {'side': 'R', 'esc': False, 'xlDesc': True}
        assert tr['display']['showDesc'] is True and tr['display']['legend'] is False and tr['tableScope'] == 'all' and tr['excelDescriptions'] is True
        assert tt['area'] == 'table:view' and 'display' not in tt
        assert data['general'] == {'keepInTab': False, 'descriptionTab': 'preview'}
        text = saved.read_text(encoding='utf-8')
        for word in ('threats', 'barriers', 'customApps', 'hosting', 'Ransomware', 'actions', 'trees":['):
            assert word not in text, word
        for g in ('bowtie', 'trees', 'tabletop', 'general'):
            assert not {'owners', 'customApps', 'hosting', 'apps'} & set(data[g]), data[g]
        print('saved file holds settings only, no documents, owners, custom apps or hosting')
        await ctx.close()

        # ---------- load in a fresh browser, from the Decision trees page ----------
        ctx = await b.new_context(accept_downloads=True, viewport={'width': 1300, 'height': 900})
        await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(400)
        await pg.goto(DTREE_URL); await pg.wait_for_timeout(400)
        before = await pg.evaluate("() => JSON.stringify([D.settings, localStorage.getItem('decision-trees.tableScope')])")
        q = await load(pg, saved, confirm=False); print('question:', ' '.join(q.split())[:300])
        assert 'Display options for the bowtie and decision trees' in q and 'Bowtie, Decision trees, Tabletop pages' in q and 'reloads' in q
        assert await pg.evaluate("() => JSON.stringify([D.settings, localStorage.getItem('decision-trees.tableScope')])") == before, 'Cancel changed something'
        await load(pg, saved); await pg.wait_for_timeout(1200)
        got = await pg.evaluate("""() => ({desc:D.settings.showDesc, legend:D.settings.legend, scope:localStorage.getItem('decision-trees.tableScope'),
            xl:localStorage.getItem('decision-trees.xlDesc'), bmode:localStorage.getItem('bowtie-studio.mode'), bpanel:localStorage.getItem('bowtie-studio.panel'),
            bauto:localStorage.getItem('bowtie-studio.autosave'), btable:localStorage.getItem('bowtie-studio.table'), tmode:localStorage.getItem('tabletop.mode'),
            md:localStorage.getItem('risk-studio.mdTab'), pending:JSON.parse(localStorage.getItem('riskstudio.display.bowtie')), storage:localStorage.getItem('riskstudio.storage')})""")
        print('after load on trees page', got)
        assert got['desc'] is True and got['legend'] is False and got['scope'] == 'all' and got['xl'] == '1'
        assert got['bmode'] == 'tview' and got['bpanel'] == 'collapsed' and got['bauto'] == '1' and json.loads(got['btable'])['side'] == 'R'
        assert got['tmode'] == 'table:view' and got['md'] == 'preview' and got['storage'] == 'browser'
        assert got['pending']['theme'] == theme and got['pending']['showCodes'] is True and got['pending']['showOwner'] is False
        await pg.goto(APP_URL); await pg.wait_for_timeout(500)
        assert await pg.evaluate("() => localStorage.getItem('riskstudio.display.bowtie')") is None, 'the Bowtie page took its display options'
        assert theme in await pg.evaluate("() => localStorage.getItem('bowtie-studio.v1')"), 'and stored them with the bowtie'
        bt = await pg.evaluate("() => [D.settings.theme, D.settings.showOwner, mode, editing, document.body.classList.contains('panel-collapsed') || !!document.querySelector('.panel-collapsed, body.collapsed')]")
        print('bowtie page after load: theme, showOwner, mode, editing, panel collapsed', bt)
        assert bt[0] == theme and bt[1] is False and bt[2] == 'table' and bt[3] is False
        # Keep work in this tab only: the file turns it on, so its own question comes; Cancel keeps it off
        on = write('tab.json', {'format': 'risk-studio-settings', 'version': 1, 'general': {'keepInTab': True}})
        q = await load(pg, on); assert 'Keep work in this tab only: on' in ' '.join(q.split()), q
        await pg.wait_for_selector('#mFoot button:has-text("Keep in this tab only")')
        await pg.click('#mFoot button:has-text("Cancel")'); await pg.wait_for_timeout(1000)
        assert await pg.evaluate("() => localStorage.getItem('riskstudio.storage')") == 'browser'
        q = await load(pg, on); await pg.wait_for_selector('#mFoot button:has-text("Keep in this tab only")')
        await pg.click('#mFoot button:has-text("Keep in this tab only")'); await pg.wait_for_timeout(1200)
        st = await pg.evaluate("() => [localStorage.getItem('riskstudio.storage'), !!sessionStorage.getItem('bowtie-studio.v1'), !!localStorage.getItem('bowtie-studio.v1')]")
        print('keepInTab true, confirmed: storage, in tab, in browser', st); assert st == ['tab', True, False]
        await ctx.close()

        # ---------- hostile and wrong files ----------
        ctx = await b.new_context(viewport={'width': 1300, 'height': 900})
        await ctx.add_init_script(SAMPLE); await ctx.add_init_script(NO_FS_API); await ctx.add_init_script(PWN)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(APP_URL); await pg.wait_for_timeout(400)
        keys0 = set(await pg.evaluate("() => Object.keys(localStorage)"))
        settings0 = await pg.evaluate("() => JSON.stringify(D.settings)")
        x = '"><img src=x onerror=__pwn(1)>'
        hostile = ('{"format":"risk-studio-settings","version":1,"__proto__":{"polluted":1},"constructor":{"prototype":{"polluted":2}},'
                   '"general":{"keepInTab":"yes","descriptionTab":"' + x.replace('"', '\\"') + '","__proto__":{"polluted":3}},'
                   '"bowtie":{"display":{"theme":"' + x.replace('"', '\\"') + '","showOwner":"false","showCodes":1,"onload":true,"__proto__":{"polluted":4}},'
                   '"area":"present","panel":"closed","autoSave":"1","sections":{"a b":true},"table":{"side":"R","esc":false,"xlDesc":true,"extra":1},'
                   '"evil.key":"x","riskstudio.storage":"browser"},'
                   '"trees":{"display":{"legend":false,"theme":"dark"},"tableScope":"everything","sections":' + json.dumps({('s%d' % i): True for i in range(150)}) + '},'
                   '"tabletop":{"area":"plan:edit\\u003cscript>","step":"' + 'a' * 80 + '","panel":"open"},'
                   '"owners":["Mallory"],"customApps":[{"id":"x","name":"' + x.replace('"', '\\"') + '"}],"localStorage":{"bowtie-studio.v1":"{}"}}')
        q = await load(pg, write('hostile.json', hostile)); print('hostile question:', ' '.join(q.split())[:260])
        assert '<img' not in await pg.evaluate("() => document.querySelector('#mBody') ? document.querySelector('#mBody').innerHTML : ''")
        await pg.wait_for_timeout(1200)
        keys1 = set(await pg.evaluate("() => Object.keys(localStorage)")); new = keys1 - keys0
        vals = await pg.evaluate("() => ({panel:localStorage.getItem('tabletop.panel'), legend:JSON.parse(localStorage.getItem('decision-trees.v1') || 'null'), tscope:localStorage.getItem('decision-trees.tableScope'), polluted:({}).polluted, bmode:localStorage.getItem('bowtie-studio.mode'), storage:localStorage.getItem('riskstudio.storage'), owners:localStorage.getItem('bowtie-studio.owners')})")
        print('new storage keys', sorted(new), '| values', {k: v for k, v in vals.items() if k != 'legend'})
        assert new <= {'tabletop.panel', 'riskstudio.display.trees'}, new   # the trees' valid display options wait for that page
        pend = await pg.evaluate("() => JSON.parse(localStorage.getItem('riskstudio.display.trees'))"); print('trees display waiting', pend)
        assert pend == {'legend': False, 'theme': 'dark'}
        assert 'Auto-save and the view choices remembered on the Tabletop page' in ' '.join(q.split())
        assert vals['panel'] == 'open' and vals['tscope'] is None and vals['polluted'] is None and vals['bmode'] is None and vals['storage'] == 'browser'
        assert 'Mallory' not in (vals['owners'] or '')
        assert await pg.evaluate("() => JSON.stringify(D.settings)") == settings0, 'hostile display options changed the bowtie'
        hits = await pg.evaluate("() => window.__hits || []"); print('HITS', hits, len(hits)); assert not hits
        for name, body, want in [
            ('not-settings.json', {'format': 'bowtie-studio', 'threats': []}, 'not a Risk Studio settings file'),
            ('junk.json', 'not json at all', 'not a Risk Studio settings file'),
            ('array.json', [1, 2], 'not a Risk Studio settings file'),
            ('v2.json', {'format': 'risk-studio-settings', 'version': 2, 'general': {'keepInTab': True}}, 'another version'),
            ('empty.json', {'format': 'risk-studio-settings', 'version': 1, 'bowtie': {'area': 'nope'}}, 'no settings Risk Studio can use'),
            ('big.json', '{"format":"risk-studio-settings","version":1}' + ' ' * 1_100_000, 'larger than the 1 MB')]:
            t = await load(pg, write(name, body if isinstance(body, str) else json.dumps(body)))
            print(name, '->', t); assert t.startswith('toast: ') and want in t, (name, t)
        await ctx.close()

        # ---------- the Tabletop page has the buttons too ----------
        ctx = await b.new_context(accept_downloads=True); await ctx.add_init_script(NO_FS_API)
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(TABLETOP_URL); await pg.wait_for_timeout(400); await open_settings(pg)
        async with pg.expect_download() as d: await pg.click('#setSaveFile')
        tdata = json.loads(pathlib.Path(await (await d.value).path()).read_text(encoding='utf-8'))
        print('tabletop save', sorted(tdata)); assert tdata['format'] == 'risk-studio-settings' and isinstance(tdata['general']['keepInTab'], bool)
        await ctx.close()
        await b.close()
    print('errors', errs)

asyncio.run(main())
