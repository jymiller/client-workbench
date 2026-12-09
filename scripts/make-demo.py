#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Generate a captioned walkthrough and charts from this repository's fictional demo.
Optional dependencies: Playwright + Chromium, matplotlib, and ffmpeg on PATH.
"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import json
import os
import shutil
import subprocess
import tempfile
import threading
from playwright.sync_api import sync_playwright
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
MEDIA=ROOT/'docs/media'; VISUALS=ROOT/'docs/visuals'
MEDIA.mkdir(parents=True,exist_ok=True);VISUALS.mkdir(parents=True,exist_ok=True)
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*_): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
scenes=[
 ('Current status first','Understand the current question, checkpoint and release uncertainty.'),
 ('Client context','Keep shared goals, people, agreements and success criteria together.'),
 ('Visibility is not usage','Expand a deliverable to read actual usage, observed outcome and evidence.'),
 ('Before, during, result','Explore a prototype change without claiming a production release.'),
 ('Relationship and next steps','Browse visual notes, open call decisions and find the next review.'),
 ('Questions before impact claims','Keep targets, observations and missing evidence separate.'),
 ('Start another project','Use the template or run scripts/new-project.py; edit client-data.js.')
]
try:
    with tempfile.TemporaryDirectory() as temp, sync_playwright() as p:
        browser=p.chromium.launch(headless=True,executable_path=os.environ.get('CHROMIUM_EXECUTABLE') or shutil.which('chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
        context=browser.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce',record_video_dir=temp,record_video_size={'width':1280,'height':800},color_scheme='light')
        page=context.new_page();page.goto(base,wait_until='networkidle')
        # The caption bar is injected only into this generated recording, never the shipped app.
        page.evaluate('''() => { const bar=document.createElement('div');bar.id='demo-caption';bar.style.cssText='position:fixed;z-index:10000;bottom:0;left:0;right:0;padding:16px 32px;background:#172321f5;color:#fffefb;font:16px/1.5 system-ui;border-top:3px solid #b4d5a8';document.body.append(bar); }''')
        def caption(index):
            title,description=scenes[index]
            page.locator('#demo-caption').evaluate('(el, text) => el.textContent=text',f'{index+1}/7 · {title} — {description} All content is fictional.')
        video=page.video
        caption(0);page.screenshot(path=str(VISUALS/'overview.png'));page.wait_for_timeout(4500)
        page.locator('#client').scroll_into_view_if_needed();caption(1);page.wait_for_timeout(4500)
        page.locator('.deliverable summary').first.click();page.locator('#deliverables').scroll_into_view_if_needed();caption(2);page.wait_for_timeout(5000)
        page.locator('.viewer').scroll_into_view_if_needed();page.get_by_role('tab',name='During',exact=True).click();caption(3);page.wait_for_timeout(2000);page.get_by_role('tab',name='Result',exact=True).click();page.wait_for_timeout(3000)
        page.locator('#relationship').scroll_into_view_if_needed();caption(4);page.wait_for_timeout(1500);page.get_by_role('button',name='Next relationship card',exact=True).click();page.wait_for_timeout(1500);page.locator('.call-entry summary').first.click();page.wait_for_timeout(1500);page.locator('.compact-details summary').last.click();page.wait_for_timeout(1500)
        page.locator('#outcomes').scroll_into_view_if_needed();caption(5);page.wait_for_timeout(4500)
        page.evaluate('window.scrollTo(0,0)');caption(6);page.wait_for_timeout(5000)
        # Clean screenshots without the recording caption bar.
        page.locator('#demo-caption').evaluate('(el)=>el.remove()')
        page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(VISUALS/'overview.png'))
        page.locator('#relationship').screenshot(path=str(VISUALS/'relationship.png'))
        data=page.evaluate('window.WORKBENCH')
        context.close();recording=video.path();browser.close()
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(recording),'-c:v','libx264','-preset','fast','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart','-an',str(MEDIA/'client-workbench-walkthrough.mp4')],check=True)
finally:
    server.shutdown()
# A chart of actual example records, not an invented performance improvement.
visibility=[sum(x['visibility']==label for x in data['deliverables']) for label in ['Shared','Available','Prepared internally']]
counts={'fictional':True,'deliverable_visibility':dict(zip(['Shared','Available','Prepared internally'],visibility)),'production_release_confirmed':False,'measured_customer_improvement':None}
(MEDIA/'example-counts.json').write_text(json.dumps(counts,indent=2)+'\n')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(10,4.8),facecolor='#f7f6f1');ax.set_facecolor('#f7f6f1')
ax.barh(['Shared','Available','Prepared internally'],visibility,color=['#275c48','#789c83','#c68652'],height=.5)
ax.set_xlim(0,max(visibility)+1);ax.set_xticks(range(max(visibility)+2));ax.invert_yaxis();ax.set_xlabel('Number of fictional deliverables')
ax.set_title('Visibility is a record of exposure, not proof of use',loc='left',pad=20,fontweight='bold')
for i,value in enumerate(visibility):ax.text(value+.05,i,str(value),va='center')
fig.text(.02,.035,'FICTIONAL DEMO · 3 deliverables · no production release or customer improvement confirmed',fontsize=10,color='#52625f')
fig.tight_layout(rect=[0,.08,1,1]);fig.savefig(VISUALS/'evidence-chart.png',dpi=150);fig.savefig(VISUALS/'evidence-chart.svg');plt.close(fig)
print('Generated fictional walkthrough, screenshots, chart and count data.')
