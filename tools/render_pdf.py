"""Render the self-contained reader to PDF. Requires playwright and Chromium."""
from pathlib import Path
import asyncio,shutil
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
async def main():
    async with async_playwright() as p:
        browser=await p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
        page=await browser.new_page()
        await page.goto((ROOT/'docs/index.html').as_uri(),wait_until='networkidle')
        await page.evaluate('document.fonts.ready')
        await page.pdf(path=str(ROOT/'downloads/borrowed-abilities-v0.1.0-draft.pdf'),format='A4',print_background=True,prefer_css_page_size=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="width:100%;text-align:center;font-size:8px;color:#617069">你借来的能力 · v0.1.0-draft　<span class="pageNumber"></span> / <span class="totalPages"></span></div>')
        await browser.close()
if __name__=='__main__':asyncio.run(main())
