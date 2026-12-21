"""Run with Playwright installed and Chromium available."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv('CHROME_PATH'))
    for width in [360, 1280]:
        page = browser.new_page(viewport={'width':width, 'height':800})
        page.set_default_timeout(4000)
        errors = []
        page.on('pageerror', lambda e:errors.append(str(e)))
        page.on('dialog', lambda d:d.accept())
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        def download(selector):
            with page.expect_download() as event:
                page.click(selector)
            return event.value.path().read_bytes()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        srt = download('#export').decode()
        assert '1\r\n00:00:02,000 --> 00:00:06,000' in srt and 'ਗੱਡੀ' in srt
        page.locator('textarea').last.fill('सुबह छह बजे।')
        page.locator('article input').first.fill('1.125')
        srt = download('#export').decode()
        assert 'सुबह' in srt and '00:00:01,125' in srt
        data = download('#save')
        page.click('#new')
        def load(content):
            page.set_input_files('[type=file]', dict(name='demo.json',mimeType='application/json',buffer=content))
        load(data)
        page.wait_for_selector('article:nth-child(3)')
        assert download('#save') == data
        page.click('#add')
        page.locator('article input').last.fill('-1')
        assert page.is_disabled('#save') and page.is_disabled('#export')
        page.locator('[title="Remove shot"]').last.click()
        page.locator('[title="Move up"]').last.click()
        assert 'सुबह' in page.locator('textarea').nth(1).input_value()
        load(b'{}')
        page.wait_for_selector('p:has-text("valid Lite")')
        assert page.locator('article').count()==3 and not errors
        print(browser.version,width,'Passed')
        page.close()
    browser.close()
