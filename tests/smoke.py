# SPDX-License-Identifier: Apache-2.0
"""Optional browser checks: Python + Playwright + installed Chromium."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading
import shutil
import os
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_): pass
server = ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}'
(ROOT/'review').mkdir(exist_ok=True)
checks=[]
def record(message):
    checks.append(message)
    print('PASS', message)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, executable_path=os.environ.get('CHROMIUM_EXECUTABLE') or shutil.which('chromium'), args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-gpu-sandbox'])
        page = browser.new_page(viewport={'width':1440,'height':1000}, reduced_motion='reduce')
        errors=[]; failed=[]; external=[]
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('response', lambda r: failed.append(f'{r.status} {r.url}') if r.status>=400 else None)
        page.on('request', lambda r: external.append(r.url) if not r.url.startswith(base) and not r.url.startswith('data:') else None)
        page.goto(base, wait_until='networkidle')
        assert page.title() == 'Fieldnote Studio · Client Workbench'
        assert page.locator('#client-title').inner_text()=='Paper Harbor'
        assert page.locator('#client-people li').count()==3
        assert page.locator('#client-goals li').count()==2
        assert page.locator('.deliverable').count()==3
        assert page.locator('.deliverable .tag').all_text_contents()==['Shared','Available','Prepared internally']
        for card in page.locator('.deliverable').all():
            assert card.locator('dt').all_text_contents()==['Usage','Observed outcome','Evidence']
        assert 'no production release confirmed' in page.locator('#release').inner_text()
        assert page.locator('#history details').get_attribute('open') is None
        record('Current status, three visibility labels, per-deliverable usage/outcome/evidence, release caveat and collapsed history render.')
        tabs=page.get_by_role('tab')
        tabs.nth(0).focus()
        page.keyboard.press('ArrowRight')
        assert tabs.nth(1).get_attribute('aria-selected')=='true'
        assert tabs.nth(1).evaluate('(el)=>el===document.activeElement')
        assert page.locator('#stage-image').get_attribute('src')=='assets/during.svg'
        page.keyboard.press('End')
        assert tabs.nth(2).get_attribute('aria-selected')=='true'
        page.keyboard.press('ArrowRight')
        assert tabs.nth(0).get_attribute('aria-selected')=='true'
        page.keyboard.press('ArrowLeft')
        assert tabs.nth(2).get_attribute('aria-selected')=='true'
        page.keyboard.press('Home')
        assert tabs.nth(0).get_attribute('aria-selected')=='true'
        assert page.locator('[role="tab"][tabindex="0"]').count()==1
        for i in range(3):
            tabs.nth(i).click()
            page.wait_for_function('document.getElementById("stage-image").complete && document.getElementById("stage-image").naturalWidth>0')
            assert page.locator('#stage-panel').get_attribute('aria-labelledby')==tabs.nth(i).get_attribute('id')
            page.locator('.viewer').screenshot(path=str(ROOT/'review'/f'stage-{i+1}.png'))
        record('Viewer supports click, arrow wraparound, Home/End, roving focus, linked panels and all three local assets.')
        page.locator('#history summary').focus(); page.keyboard.press('Enter')
        assert page.locator('#history details').get_attribute('open') is not None
        page.keyboard.press('Space')
        assert page.locator('#history details').get_attribute('open') is None
        page.get_by_role('navigation').get_by_text('Next steps',exact=True).click()
        assert page.url.endswith('#next')
        assert page.locator('#next').evaluate('(el)=>el===document.activeElement')
        record('Keyboard opens/closes history; section links update the fragment and focus the destination.')
        page.locator('.deliverable summary').first.focus()
        page.keyboard.press('Enter')
        assert page.locator('.deliverable details').first.get_attribute('open') is not None
        assert page.locator('.deliverable dl').first.is_visible()
        page.keyboard.press('Enter')
        assert page.locator('.deliverable details').first.get_attribute('open') is None
        page.get_by_role('button',name='Next relationship card',exact=True).click()
        assert page.locator('#photo-title').inner_text()=='A shared destination'
        page.locator('#relationship-gallery').focus()
        page.keyboard.press('ArrowLeft')
        assert page.locator('#photo-title').inner_text()=='Room to think together'
        page.get_by_role('button',name='Show relationship card 3 of 3',exact=True).click()
        assert page.locator('#photo-title').inner_text()=='Small steps, clear owners'
        page.get_by_role('button',name='Next relationship card',exact=True).click()
        assert page.locator('#photo-title').inner_text()=='Room to think together'
        page.locator('.call-entry summary').first.focus()
        page.keyboard.press('Enter')
        assert page.locator('.call-entry').first.get_attribute('open') is not None
        assert page.locator('.call-body').first.is_visible()
        page.keyboard.press('Enter')
        assert page.locator('.compact-details[open]').count()==0
        page.locator('.compact-details summary').last.click()
        assert page.locator('#facts-list').is_visible()
        page.locator('.compact-details summary').last.click()
        page.locator('#relationship').screenshot(path=str(ROOT/'review'/'relationship-desktop.png'))
        record('Client context, carousel click/keyboard/wraparound, expandable conversations, collapsed context panels and expandable evidence timeline work.')
        page.get_by_role('button',name='Dark mode').click()
        assert page.locator('html').get_attribute('data-theme')=='dark'
        page.reload(wait_until='networkidle')
        assert page.locator('html').get_attribute('data-theme')=='dark'
        page.screenshot(path=str(ROOT/'review'/'desktop-dark.png'),full_page=True)
        page.get_by_role('button',name='Dark mode').click()
        page.goto(base,wait_until='networkidle')
        page.screenshot(path=str(ROOT/'review'/'desktop-light.png'),full_page=True)
        record('Dark mode toggle persists across reload; desktop light/dark review screenshots saved.')
        for width in [390,320]:
            page.set_viewport_size({'width':width,'height':844})
            assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth')
            assert all(page.locator('button').nth(i).bounding_box()['width']>0 for i in range(page.locator('button').count()))
            page.screenshot(path=str(ROOT/'review'/f'phone-{width}.png'),full_page=True)
        record('390 px and 320 px phone layouts have no horizontal overflow; screenshots saved.')
        # Serve a temporary review wrapper via interception: no extra product page.
        page.route('**/iframe-review', lambda route: route.fulfill(content_type='text/html',body=f'<html><title>Test frame</title><iframe title="Workbench" sandbox="allow-scripts" src="{base}/index.html" style="width:100%;height:900px"></iframe></html>'))
        page.goto(base+'/iframe-review',wait_until='networkidle')
        frame=page.frames[1]
        frame.get_by_role('navigation').get_by_text('Outcomes',exact=True).click()
        assert frame.url.endswith('#outcomes')
        assert page.url.endswith('/iframe-review')
        frame.get_by_role('button',name='Dark mode').click()
        frame.get_by_role('tab',name='Result',exact=True).click()
        assert frame.get_by_role('tab',name='Result',exact=True).get_attribute('aria-selected')=='true'
        record('Sandboxed iframe without same-origin storage supports section navigation, theme and viewer; parent URL stays unchanged.')
        page.unroute('**/iframe-review')
        # Verify data is inserted as text even when it contains HTML-like content.
        payload='<img src=x onerror=alert(1)>'
        source=(ROOT/'client-data.js').read_text()+f'\nwindow.WORKBENCH.title={payload!r};'
        page.route('**/client-data.js',lambda route:route.fulfill(content_type='text/javascript',body=source))
        page.goto(base,wait_until='networkidle')
        assert page.locator('h1').inner_text()==payload
        assert page.locator('h1 img').count()==0
        record('HTML-like content in the client data renders literally, without creating markup.')
        page.unroute('**/client-data.js')
        page.goto(base,wait_until='networkidle')
        assert not errors, errors
        assert not failed, failed
        assert not external, external
        record('No page exceptions, failed HTTP responses or external requests during the browser checks.')
        browser.close()
finally:
    server.shutdown()
(ROOT/'TEST-RESULTS.md').write_text('# Browser verification\n\nRun: '+datetime.now(timezone.utc).isoformat()+' · automated headless Chromium via Playwright.\n\n'+''.join('- PASS: '+c+'\n' for c in checks)+'\nLimitations: Chromium only; no manual screen-reader or Safari/Firefox run. Screenshots contain only the invented demo. No publication or external service was used.\n')
