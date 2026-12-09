// SPDX-License-Identifier: Apache-2.0
(() => {
  "use strict";
  const d = window.WORKBENCH;
  const $ = id => document.getElementById(id);
  const el = (tag, text, cls) => { const n=document.createElement(tag); if(text !== undefined)n.textContent=text; if(cls)n.className=cls; return n; };
  const add = (parent, ...children) => { parent.append(...children); return parent; };
  const events = [...d.conversationEvents].sort((a,b)=>Date.parse(b.occurredAt) - Date.parse(a.occurredAt));
  const event = events[0];
  d.relationship.nextReview = event.nextReview;
  const eventCalls = events.map(e=>({eventId:e.id,date:e.dateLabel,title:e.title,decision:e.decision,evidence:e.evidence}));
  d.calls = [...eventCalls,...d.calls.filter(c=>!eventCalls.some(e=>e.date===c.date&&e.title===c.title))];
  $("client-header-name").textContent=d.client.name;
  $("header-event-date").textContent=event.shortDate;
  $("header-topic").textContent=event.topicShort;
  $("today-topic").textContent=event.nextTopic;
  $("open-latest-call").textContent=`From the last conversation · ${event.shortDate}`;
  $("last-decision").textContent=event.decision;
  d.client.contacts.forEach(person=>{
    const button=el("button",undefined,"contact-chip");button.type="button";
    add(button,el("span",person.initials,"contact-initial"),add(el("span"),el("strong",person.name),el("small",person.role)));
    button.setAttribute("aria-label",`About ${person.name}, ${person.role}`);
    button.addEventListener("click",()=>{$("person-name").textContent=person.name;$("person-role").textContent=person.role;$("person-context").textContent=person.context;$("person-question").textContent=person.question;$("person-dialog").showModal();});
    $("client-contacts").append(button);
  });
  event.priorities.filter(p=>!["done","completed","closed"].includes(p.state.toLowerCase())).forEach(priority=>{
    const details=el("details");const summary=el("summary");
    add(summary,el("strong",priority.title),el("span",priority.due,"due-date"));
    const body=el("div",undefined,"expectation-detail");const link=el("a",priority.link);link.href=priority.target;
    add(body,el("span",priority.state,"priority-state"),el("p",priority.detail),link);
    $("expectation-list").append(add(el("li"),add(details,summary,body)));
  });
  document.title = d.pageTitle || "Client Workbench";

  $("example-label").textContent = d.exampleLabel || "";
  $("example-note").textContent = d.exampleNote || "";
  $("project-footer").textContent = d.footer || d.studio || "";
  $("client-title").textContent = d.client.name;
  $("client-sector").textContent = d.client.sector;
  $("client-purpose").textContent = d.client.purpose;
  [["client-goals",d.client.goals],["client-people",d.client.people],["client-agreements",d.client.agreements],["client-success",d.client.success]].forEach(([id,items])=>items.forEach(text=>$(id).append(el("li",text))));
  $("current-title").textContent=d.title; $("summary").textContent=d.summary;
  $("status").textContent=d.status; $("updated").textContent=d.updated; $("release").textContent=d.release;
  d.metrics.forEach(m=>add($("metrics"),add(el("div"),el("span",m.label,"eyebrow"),el("strong",m.value))));
  d.deliverables.forEach(item=>{
    const card=el("article",undefined,"deliverable");
    const details=el("details"); const summary=el("summary",undefined,"deliverable-summary");
    add(summary,el("span",item.date,"muted"),el("strong",item.title),el("span",item.visibility,"tag"));
    const body=el("div",undefined,"deliverable-body"); add(body,el("p",item.description));
    const dl=el("dl"); [["Usage",item.usage],["Observed outcome",item.outcome],["Evidence",item.evidence]].forEach(([label,value])=>add(dl,el("dt",label),el("dd",value)));
    add($("deliverable-list"),add(card,add(details,summary,add(body,dl))));
  });
  const tabs=[];
  function selectStage(index,focus=false){
    tabs.forEach((t,i)=>{t.setAttribute("aria-selected",String(i===index)); t.tabIndex=i===index?0:-1;});
    const s=d.stages[index]; $("stage-panel").setAttribute("aria-labelledby",`tab-${s.id}`);
    $("stage-image").src=s.asset; $("stage-image").alt=s.alt; $("stage-title").textContent=s.title; $("stage-caption").textContent=s.caption;
    if(focus)tabs[index].focus();
  }
  d.stages.forEach((s,i)=>{const t=el("button",s.label); t.type="button";t.id=`tab-${s.id}`;t.setAttribute("role","tab");t.setAttribute("aria-controls","stage-panel");
    t.addEventListener("click",()=>selectStage(i));
    t.addEventListener("keydown",e=>{let next=i; if(e.key==="ArrowRight")next=(i+1)%d.stages.length;else if(e.key==="ArrowLeft")next=(i+d.stages.length-1)%d.stages.length;else if(e.key==="Home")next=0;else if(e.key==="End")next=d.stages.length-1;else return;e.preventDefault();selectStage(next,true);});
    tabs.push(t);$("stage-tabs").append(t);
  }); selectStage(0);
  $("call-count").textContent = `${d.calls.length} · NEWEST FIRST`;
  $("open-latest-call").addEventListener("click",()=>{const first=$("call-list").querySelector("details");first.open=!first.open;first.querySelector("summary").focus({preventScroll:true});});
  d.calls.forEach(c=>{const details=el("details",undefined,"call-entry");
    const summary=el("summary",undefined,"call-summary");
    add(summary,el("span",c.date.split(" · ")[0],"eyebrow"),el("strong",c.title));
    add($("call-list"),add(details,summary,add(el("div",undefined,"call-body"),el("p",c.date,"call-duration"),el("p",c.decision),el("p",c.evidence,"muted"))));
  });
  d.next.forEach(n=>add($("next-list"),add(el("li"),el("h3",n.task),el("p",`${n.owner} · ${n.due} · ${n.state}`,"muted"))));
  $("next-review-title").textContent=d.relationship.nextReview.title;
  $("next-review-detail").textContent=d.relationship.nextReview.detail;
  [["earlier",d.relationship.earlier],["parked",d.relationship.parked],["facts",d.relationship.facts]].forEach(([id,items])=>{
    $(id+"-count").textContent=items.length;
    items.forEach(text=>$(id+"-list").append(el("li",text)));
  });
  let photoIndex=0; const photoButtons=[];
  function showPhoto(index){
    photoIndex=(index+d.relationship.cards.length)%d.relationship.cards.length;
    const card=d.relationship.cards[photoIndex];
    $("relationship-image").src=card.asset;$("relationship-image").alt=card.alt;
    $("photo-title").textContent=card.title;$("photo-caption").textContent=card.caption;
    $("photo-count").textContent=`${photoIndex+1} / ${d.relationship.cards.length}`;
    photoButtons.forEach((b,i)=>b.setAttribute("aria-pressed",String(i===photoIndex)));
  }
  d.relationship.cards.forEach((card,i)=>{const button=el("button",String(i+1),"photo-dot");button.type="button";button.setAttribute("aria-label",`Show relationship card ${i+1} of ${d.relationship.cards.length}`);button.addEventListener("click",()=>showPhoto(i));photoButtons.push(button);$("photo-dots").append(button);});
  $("photo-prev").addEventListener("click",()=>showPhoto(photoIndex-1));
  $("photo-next").addEventListener("click",()=>showPhoto(photoIndex+1));
  $("relationship-gallery").addEventListener("keydown",e=>{if(e.key==="ArrowLeft"||e.key==="ArrowRight"){e.preventDefault();showPhoto(photoIndex+(e.key==="ArrowRight"?1:-1));}});
  document.querySelector(".gallery-controls").hidden=d.relationship.cards.length<2;
  $("photo-count").hidden=d.relationship.cards.length<2;
  showPhoto(0);
  d.questions.forEach(q=>add($("question-list"),add(el("article",undefined,"mini-card"),el("h3",q.question),el("p",q.target),el("p",q.observed),el("p",q.evidence,"muted"))));
  d.history.forEach(h=>add($("history-list"),add(el("article",undefined,"mini-card"),el("span",h.date,"eyebrow"),el("h3",h.title),el("p",h.text))));
  const themeKey = `workbench-theme:${location.pathname}`;
  let preference=null; try {preference=localStorage.getItem(themeKey);} catch {}
  const system=window.matchMedia("(prefers-color-scheme: dark)");
  function applyTheme(dark){document.documentElement.dataset.theme=dark?"dark":"light";$("theme").setAttribute("aria-pressed",String(dark));}
  applyTheme(preference?preference==="dark":system.matches);
  $("theme").addEventListener("click",()=>{const dark=document.documentElement.dataset.theme!=="dark";preference=dark?"dark":"light";applyTheme(dark);try{localStorage.setItem(themeKey,preference);}catch{}});
  system.addEventListener("change",e=>{if(!preference)applyTheme(e.matches);});
  function revealTarget(target){
    const major=target.matches("section")?target.querySelector(":scope > details"):null;
    if(major)major.open=true;
    for(let parent=target.parentElement;parent;parent=parent.parentElement)if(parent.tagName==="DETAILS")parent.open=true;
  }
  document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener("click",()=>{const target=document.querySelector(a.getAttribute("href"));if(target){const menu=a.closest("details.section-menu");if(menu)menu.open=false;revealTarget(target);target.setAttribute("tabindex","-1");target.focus({preventScroll:true});}}));
  function revealHash(){if(location.hash){const target=document.getElementById(location.hash.slice(1));if(target)revealTarget(target);}}
  window.addEventListener("hashchange",revealHash);revealHash();
})();
