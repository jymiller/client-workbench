// SPDX-License-Identifier: Apache-2.0
/* Optional DOM test: node tests/dom-check.cjs /path/to/node_modules/jsdom */
const {JSDOM}=require(process.argv[2] || 'jsdom');
const fs=require('node:fs');const path=require('node:path');const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');const checks=[];
function boot({blocked=false,dark=false,title}={}){
 const dom=new JSDOM(fs.readFileSync(path.join(root,'index.html'),'utf8'),{url:'http://workbench.test/',runScripts:'outside-only',pretendToBeVisual:true});
 const w=dom.window;w.matchMedia=()=>({matches:dark,addEventListener(){}});
 if(blocked)Object.defineProperty(w,'localStorage',{get(){throw new w.DOMException('Storage denied','SecurityError')}});
 w.eval(fs.readFileSync(path.join(root,'client-data.js'),'utf8'));
 if(title)w.WORKBENCH.title=title;
 w.eval(fs.readFileSync(path.join(root,'app.js'),'utf8'));
 return dom;
}
function pass(s){checks.push(s);console.log('PASS',s)}
const dom=boot();const w=dom.window;const d=w.document;
assert.equal(d.querySelectorAll('.deliverable').length,3);
assert.deepEqual([...d.querySelectorAll('.deliverable .tag')].map(e=>e.textContent),['Shared','Available','Prepared internally']);
for(const c of d.querySelectorAll('.deliverable'))assert.deepEqual([...c.querySelectorAll('dt')].map(e=>e.textContent),['Usage','Observed outcome','Evidence']);
assert.equal(d.querySelectorAll('#call-list details').length,5);assert.equal(d.querySelectorAll('#next-list li').length,3);assert.equal(d.querySelectorAll('#question-list article').length,2);
assert.equal(d.querySelector('#history details').open,false);
pass('Actual app renders fictional status, deliverables, calls, steps, questions and initially collapsed history.');
const tabs=[...d.querySelectorAll('[role=tab]')];
function key(i,k){tabs[i].dispatchEvent(new w.KeyboardEvent('keydown',{key:k,bubbles:true,cancelable:true}));}
key(0,'ArrowRight');assert.equal(tabs[1].getAttribute('aria-selected'),'true');assert.equal(d.activeElement,tabs[1]);
key(1,'End');assert.equal(d.querySelector('#stage-image').getAttribute('src'),'assets/result.svg');
key(2,'ArrowRight');assert.equal(tabs[0].getAttribute('aria-selected'),'true');
key(0,'ArrowLeft');assert.equal(tabs[2].getAttribute('aria-selected'),'true');
key(2,'Home');assert.equal(tabs[0].getAttribute('aria-selected'),'true');
for(const t of tabs){t.click();assert.equal(t.getAttribute('aria-selected'),'true');assert.equal(d.querySelector('#stage-panel').getAttribute('aria-labelledby'),t.id);assert.ok(d.querySelector('#stage-image').alt);}
assert.equal(d.querySelectorAll('[role=tab][tabindex="0"]').length,1);
pass('Viewer click, arrow wraparound, Home/End, focus, one tab stop, labels and image alternatives behave correctly in DOM tests.');
d.querySelector('#theme').click();assert.equal(d.documentElement.dataset.theme,'dark');assert.equal(w.localStorage.getItem('workbench-theme:/'),'dark');assert.equal(d.querySelector('#theme').getAttribute('aria-pressed'),'true');
d.querySelector('#theme').click();assert.equal(d.documentElement.dataset.theme,'light');
const restricted=boot({blocked:true,dark:true});restricted.window.document.querySelector('#theme').click();assert.equal(restricted.window.document.documentElement.dataset.theme,'light');
pass('Theme choice updates semantics and persists; blocked storage is handled and initial system theme is honored.');
d.querySelector('nav a[href="#outcomes"]').click();assert.equal(d.activeElement,d.querySelector('#outcomes'));
pass('Navigation link focuses its in-page destination. Browser/iframe navigation is still unverified.');
const payload='<img src=x onerror=alert(1)>';const unsafe=boot({title:payload});assert.equal(unsafe.window.document.querySelector('h1').textContent,payload);assert.equal(unsafe.window.document.querySelectorAll('h1 img').length,0);
pass('Data containing HTML-like text remains literal and creates no injected element.');
for(const v of [dom,restricted,unsafe])v.window.close();
console.log('DOM suite passed. Layout and real browser behavior are covered separately.');
