// Slag-fanen: operasjoner → slag → trefninger som tre, gruppert etter år. Pågående hendelser på valgt dato markeres.
import { evIconSVG } from './evicons.js';
import { h, period } from './format.js';
import { t, evName } from './i18n.js';

export function createEventTree(el, { onSelect }) {
  let all = [], byId = new Map(), kids = new Map(), day = '1941-06-22', selected = null, query = '', onlyActive = false;
  const expanded = new Set();

  function setEvents(list) {
    all = list;
    byId = new Map(list.map((e) => [e.id, e]));
    kids = new Map();
    for (const e of list) { const p = e.parent && byId.has(e.parent) ? e.parent : '__root'; if (!kids.has(p)) kids.set(p, []); kids.get(p).push(e); }
    for (const l of kids.values()) l.sort((a, b) => (a.start < b.start ? -1 : a.start > b.start ? 1 : a.importance - b.importance));
    render();
  }

  const active = (e) => e.start <= day && day <= e.end;
  const text = (e) => [evName(e), e.name_no, e.name_en, e.name_de].filter(Boolean).join(' ').toLowerCase();
  let visible = null;
  function computeVisible() {
    if (!query && !onlyActive) { visible = null; return; }
    const q = query.toLowerCase();
    visible = new Set();
    for (const e of all) {
      if ((q && !text(e).includes(q)) || (onlyActive && !active(e))) continue;
      for (let c = e; c; c = c.parent ? byId.get(c.parent) : null) visible.add(c.id);
    }
  }

  function nodeHTML(e) {
    if (visible && !visible.has(e.id)) return '';
    const ch = kids.get(e.id) || [];
    const open = visible ? true : expanded.has(e.id);
    const on = active(e);
    let s = `<div class="node ev${selected === e.id ? ' sel' : ''}${on ? ' on' : ''}" role="treeitem" aria-expanded="${ch.length ? open : ''}" data-id="${h(e.id)}">` +
      `<button class="tog" ${ch.length ? '' : 'disabled'} aria-label="${t(open ? 'close' : 'open')}">${open ? '▾' : '▸'}</button>` +
      `<span class="nm">${evIconSVG(e.kind, 14)}<span>${h(evName(e))}<small>${h(period(e.start, e.end))}${ch.length ? ` · ${h(t('nSub', ch.length))}` : ''}</small></span></span>` +
      (on ? `<span class="mark live" title="${h(t('st_now'))}">${h(t('st_now'))}</span>` : '') + '</div>';
    if (ch.length && open) s += `<div class="kids" role="group">${ch.map(nodeHTML).join('')}</div>`;
    return s;
  }

  function render() {
    computeVisible();
    const roots = kids.get('__root') || [];
    let html = '', year = null;
    for (const e of roots) {
      const row = nodeHTML(e);
      if (!row) continue;
      const y = e.start.slice(0, 4);
      if (y !== year) { html += `<div class="yr-h">${y}</div>`; year = y; }
      html += row;
    }
    el.innerHTML = html || `<p class="empty">${h(t('noBattleHits'))}</p>`;
  }

  el.addEventListener('click', (ev) => {
    const node = ev.target.closest('.node[data-id]');
    if (!node) return;
    const id = node.dataset.id;
    if (ev.target.closest('.tog')) { expanded.has(id) ? expanded.delete(id) : expanded.add(id); render(); return; }
    if (ev.target.closest('.nm')) onSelect(id);
  });

  return {
    setEvents,
    setDay(d) { if (d !== day) { day = d; render(); } },
    search(q) { query = q.trim(); render(); },
    setOnlyActive(v) { onlyActive = v; render(); },
    select(id) {
      selected = id;
      if (id) { for (let c = byId.get(id); c && c.parent; c = byId.get(c.parent)) expanded.add(c.parent); if ((kids.get(id) || []).length) expanded.add(id); }
      render();
      if (id) el.querySelector(`.node[data-id="${CSS.escape(id)}"]`)?.scrollIntoView({ block: 'nearest' });
    },
    refresh: render,
  };
}
