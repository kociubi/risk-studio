import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from _common import APP_URL, DTREE_URL, CHROME
import asyncio
from playwright.async_api import async_playwright
# A panel section opened or closed just before the panel is drawn again stays as the person left it. The browser reports
# the change with a toggle event a moment later, so a redraw in that moment (pressing Enter in a field right after opening
# its section) used to close it again. Here the section is toggled and the panel redrawn in the same step, before any
# toggle event can arrive, on the Bowtie and Decision trees pages; the state also survives a reload.
SECTION = {APP_URL: ('owners', "__bowtie.select(null)"), DTREE_URL: ('key', "0")}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**CHROME)
        ctx = await b.new_context(viewport={'width':1600, 'height':1000})
        for url, (sid, unselect) in SECTION.items():
            pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(url); await pg.wait_for_timeout(300); await pg.evaluate(f"() => {{ {unselect}; }}")
            for want in (True, False, True):
                got = await pg.evaluate(f"""want => {{ const d = document.querySelector('#panel details.sec[data-sec={sid}]');
                    d.open = want; renderPanel(); return document.querySelector('#panel details.sec[data-sec={sid}]').open; }}""", want)
                print(sid, 'toggled to', want, 'after redraw', got); assert got == want, (url, sid, want, got)
            await pg.wait_for_timeout(100); await pg.reload(); await pg.wait_for_timeout(300); await pg.evaluate(f"() => {{ {unselect}; }}")
            kept = await pg.evaluate(f"() => document.querySelector('#panel details.sec[data-sec={sid}]').open")
            print(sid, 'after reload', kept); assert kept is True, (url, kept)
            assert not errs, errs; await pg.close()
        await b.close()
asyncio.run(main())
