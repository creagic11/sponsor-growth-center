/* First-visit guided tour: a few spotlight steps with Back, Next and Skip.
   It starts once on a person's first visit, never again after it is finished or skipped,
   and can be replayed from "Take the tour" in the menu. */
(function () {
  'use strict';
  const KEY = 'gc_pref_tour_done';
  const isDone = () => { try { return JSON.parse(localStorage.getItem(KEY)) === true; } catch (e) { return false; } };
  const markDone = () => { try { localStorage.setItem(KEY, 'true'); } catch (e) { /* storage blocked: the tour simply shows again next time */ } };
  const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const narrow = () => window.innerWidth <= 960;
  const visible = (el) => { if (!el) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== 'hidden'; };

  const STEPS = [
    { center: true, bot: true, title: 'Welcome to Sponsor Growth Center',
      text: 'This is the command center for raising sponsorship cash for RANGREZ, the Delhi festival. A one-minute tour shows where everything is. You can skip it and replay it any time from the menu.' },
    { sel: () => (narrow() ? '.menu-btn' : '#side .nav'), side: () => (narrow() ? 'bottom' : 'right'), title: 'Six pages, one job each',
      text: '<b>Overview</b> says where we stand. <b>Campaigns</b> says what to scale or stop. <b>Deals</b> and <b>Tasks</b> are where you update the work. <b>Initiatives & cash</b> tracks the RANGREZ 2027 plan. <b>Data & settings</b> holds targets, rules and your change log.' },
    { sel: '.controls', title: 'Choose the data and the date',
      text: '<b>Workspace</b> switches between last year\'s real dataset and the simulated RANGREZ 2027 plan. <b>Show data as of</b> rewinds every number to an earlier day, so you can see what the team knew then.' },
    { sel: '[data-tour="brief"]', title: 'Start every visit here',
      text: 'The briefing answers "are we on track?" in one line and lists the three things to do next. <b>Create task</b> turns any of them into an assigned task.' },
    { sel: '[data-tour="kpis"]', title: 'The headline numbers',
      text: 'Small tags show where a number comes from: <span class="tag fact">fact</span> straight from the records, <span class="tag calc">calc</span> computed here, <span class="tag assumption">assumption</span> a plan input you can change.' },
    { sel: '#fab', title: 'Ask the Growth Analyst',
      text: 'Click the robot to open the analyst beside the page. Ask in plain words, for example "Which campaigns should we stop?". It answers from this data, shows its working, and drafts tasks for you to confirm. Drag the panel\'s left edge to resize it.' },
    { sel: '.howto', title: 'Help on every page',
      text: 'Each page opens with <b>How to use this page</b>. Every edit you make is saved in this browser and comes with <b>Undo</b>, and <b>Data & settings</b> can reset everything to the original data.' },
    { center: true, final: true, title: 'You\'re all set',
      text: 'Start with the briefing, then explore. To see this tour again, open <b>Take the tour</b> in the menu.' },
  ];

  let layer = null; let idx = 0; let steps = [];
  const onResize = () => { if (layer) place(); };
  const onKey = (ev) => {
    if (!layer) return;
    if (ev.key === 'Escape') { ev.preventDefault(); ev.stopPropagation(); end(); }
    else if (ev.key === 'ArrowRight') { ev.preventDefault(); go(idx + 1); }
    else if (ev.key === 'ArrowLeft') { ev.preventDefault(); go(idx - 1); }
  };

  function start() {
    end(true);
    const App = window.GCApp;
    if (App && App.view !== 'overview') { App.view = 'overview'; if (location.hash !== '#overview') history.replaceState(null, '', '#overview'); App.render(); }
    if (App && App.chatOpen && window.innerWidth <= 1100 && App.setChat) App.setChat(false);
    window.scrollTo(0, 0);
    steps = STEPS.filter((s) => s.center || visible(document.querySelector(typeof s.sel === 'function' ? s.sel() : s.sel)));
    layer = document.createElement('div'); layer.className = 'tour-layer'; layer.setAttribute('role', 'dialog'); layer.setAttribute('aria-modal', 'true'); layer.setAttribute('aria-label', 'Guided tour');
    layer.innerHTML = '<div class="tour-hole none"></div><div class="tour-pop" tabindex="-1"></div>';
    layer.addEventListener('click', (ev) => {
      const b = ev.target.closest('[data-tour-act]'); if (!b) return;
      const a = b.dataset.tourAct; if (a === 'next') go(idx + 1); else if (a === 'back') go(idx - 1); else end();
    });
    document.body.appendChild(layer);
    window.addEventListener('resize', onResize); document.addEventListener('keydown', onKey, true);
    go(0);
  }

  function go(i) {
    if (i < 0) return;
    if (i >= steps.length) { end(); return; }
    idx = i; const s = steps[i];
    const pop = layer.querySelector('.tour-pop');
    const last = i === steps.length - 1;
    const dots = steps.map((_, k) => `<i class="${k === i ? 'on' : ''}"></i>`).join('');
    pop.className = 'tour-pop' + (s.center ? ' center' : '');
    pop.innerHTML = `${s.bot ? '<img class="t-bot" src="assets/analyst-bot.gif" alt="" width="84" height="84">' : ''}
      ${s.center ? '' : `<div class="t-step">Step ${i} of ${steps.length - 2}</div>`}
      <h3>${esc(s.title)}</h3><p>${s.text}</p>
      <div class="t-row"><span class="t-dots" aria-hidden="true">${dots}</span>
        ${i === 0 ? '<button class="btn sm ghost" data-tour-act="skip">Skip tour</button><button class="btn sm primary" data-tour-act="next">Start the tour</button>'
          : last ? '<button class="btn sm primary" data-tour-act="next">Finish</button>'
          : '<button class="btn sm ghost" data-tour-act="skip">Skip</button><button class="btn sm" data-tour-act="back">Back</button><button class="btn sm primary" data-tour-act="next">Next</button>'}</div>`;
    place();
    const primary = pop.querySelector('.btn.primary'); if (primary) primary.focus({ preventScroll: true });
  }

  function target(s) { return s.center ? null : document.querySelector(typeof s.sel === 'function' ? s.sel() : s.sel); }

  function place() {
    const s = steps[idx]; const hole = layer.querySelector('.tour-hole'); const pop = layer.querySelector('.tour-pop');
    const el = target(s);
    const vw = window.innerWidth; const vh = window.innerHeight; const pw = pop.offsetWidth; const ph = pop.offsetHeight;
    if (!el) {
      hole.className = 'tour-hole none'; Object.assign(hole.style, { left: vw / 2 + 'px', top: vh / 2 + 'px', width: '0px', height: '0px' });
      Object.assign(pop.style, { left: Math.max(12, (vw - pw) / 2) + 'px', top: Math.max(12, (vh - ph) / 2) + 'px' });
      return;
    }
    let r = el.getBoundingClientRect();
    if (r.top < 70 || r.bottom > vh - 20) { el.scrollIntoView({ block: r.height > vh * 0.6 ? 'start' : 'center' }); r = el.getBoundingClientRect(); }
    const pad = 8; const h = { left: r.left - pad, top: r.top - pad, width: r.width + pad * 2, height: Math.min(r.height + pad * 2, vh - Math.max(0, r.top - pad) - 8) };
    hole.className = 'tour-hole'; Object.assign(hole.style, { left: h.left + 'px', top: h.top + 'px', width: h.width + 'px', height: h.height + 'px' });
    const side = typeof s.side === 'function' ? s.side() : s.side;
    let left; let top;
    if (side === 'right' && h.left + h.width + 16 + pw < vw) { left = h.left + h.width + 16; top = h.top + 10; }
    else if (h.top + h.height + 14 + ph < vh) { top = h.top + h.height + 14; left = h.left + Math.min(24, h.width / 2); }
    else if (h.top - 14 - ph > 0) { top = h.top - 14 - ph; left = h.left + Math.min(24, h.width / 2); }
    else if (h.left - 16 - pw > 0) { left = h.left - 16 - pw; top = h.top; }
    else { left = (vw - pw) / 2; top = vh - ph - 12; }
    if (el.id === 'fab') { left = r.right - pw; top = r.top - ph - 18; }
    left = Math.max(12, Math.min(left, vw - pw - 12)); top = Math.max(12, Math.min(top, vh - ph - 12));
    Object.assign(pop.style, { left: left + 'px', top: top + 'px' });
  }

  function end(silent) {
    if (!layer) return;
    layer.remove(); layer = null;
    window.removeEventListener('resize', onResize); document.removeEventListener('keydown', onKey, true);
    if (!silent) { markDone(); window.scrollTo(0, 0); const f = document.getElementById('fab'); if (f && !f.hidden) f.focus({ preventScroll: true }); }
  }

  window.GCTour = {
    start,
    isDone,
    maybeAutoStart() { if (!isDone()) setTimeout(() => { if (!layer && !isDone()) start(); }, 500); },
  };
})();
