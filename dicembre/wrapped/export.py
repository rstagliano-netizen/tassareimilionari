import asyncio, sys
from playwright.async_api import async_playwright

async def main(html, outdir):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + html)
        await pg.wait_for_timeout(800)
        for i in range(1, 12):
            el = await pg.query_selector(f"#s{i}")
            await el.screenshot(path=f"{outdir}/wrapped_{i:02d}.png")
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2]))
