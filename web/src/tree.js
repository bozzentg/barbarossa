// Slagorden som tre for valgt dato. Ekspansjon huskes på tvers av datoer.
import { iconSVG, markOf, TAG } from './symbols.js';
import { echRank } from './data/temporal.js';
import { h } from './format.js';
import { t, L, locale } from './i18n.js';

export function createTree(el, { onSelect, templates }) {
  const expanded = new Set(['okh', 'okw', 'hgr-nord', 'hgr-mitte', 'hgr-sued', 'stavka']);
  const tplOpen = new Set();
  const iconCache = new Map();
  let units = [], kids = new Map(), byId = new Map(), selected = null, query = '';

  const icon = (u) => {
    const k = `${u.echelon}|${u.type}|${u.nation}|${u.template}`;
    if (!iconCache.has(k)) iconCache.set(k, iconSVG(u, 13));
    return iconCache.get(k);
  };
  const tplFor = (u) => (u.echelon === 'regiment' && (u.type === 'infantry' || u.type === 'motorized') ? 'infantry_regiment_1941'
    : u.echelon === 'regiment' && u.type === 'artillery' ? 'artillery_regiment_1941' : null);

  function setUnits(list) {
    units = list; byId = new Map(list.map((u) => [u.id, u])); kids = new Map();
    for (const u of list) { const p = u.parent && byId.has(u.parent) ? u.parent : '__root'; if (!kids.has(p)) kids.set(p, []); kids.get(p).push(u); }
    const ROOT = { okh: 0, okw: 1, okl: 2, stavka: 0 };
    const lat = (u) => (u.p ? -u.p.lat : 0);
    for (const l of kids.values()) l.sort((a, b) => (ROOT[a.id] ?? 9) - (ROOT[b.id] ?? 9) || echRank(a.echelon) - echRank(b.echelon)
      || lat(a) - lat(b) || a.name.localeCompare(b.name, locale(), { numeric: true }));
    render();
  }

  function matches(u) {
    if (!query) return true;
    const q = query.toLowerCase();
    return [u.name, u.short, u.name_orig, u.commander].some((v) => (v || '').toLowerCase().includes(q));
  }
  let visible = null;
  function computeVisible() {
    if (!query) { visible = null; return; }
    visible = new Set();
    for (const u of units) if (matches(u)) { let c = u; while (c) { visible.add(c.id); c = c.parent ? byId.get(c.parent) : null; } }
  }

  function nodeHTML(u, depth) {
    if (visible && !visible.has(u.id)) return '';
    const ch = kids.get(u.id) || [];
    const tpl = !ch.length && tplFor(u);
    const open = (visible ? true : expanded.has(u.id));
    const hasKids = ch.length > 0;
    let s = `<div class="node${selected === u.id ? ' sel' : ''}${u.template ? ' tpl' : ''}" role="treeitem" aria-expanded="${hasKids ? open : ''}" data-id="${h(u.id)}">` +
      `<button class="tog" ${hasKids ? '' : 'disabled'} aria-label="${t(open ? 'close' : 'open')}">${open ? '▾' : '▸'}</button>` +
      `<span class="nm">${icon(u)}<span>${h(u.name)}${markOf(u) ? ` <b class="br br-${markOf(u)}">${TAG[markOf(u)]}</b>` : ''}${u.commander ? `<small>${h(u.commander)}</small>` : ''}</span></span>` +
      (u.template ? `<span class="mark">${h(t('tplMark'))}</span>` : u.confidence === 'low' ? `<span class="mark">${h(t('lowMark'))}</span>` : '') + '</div>';
    if (hasKids && open) s += `<div class="kids" role="group">${ch.map((c) => nodeHTML(c, depth + 1)).join('')}</div>`;
    if (tpl) {
      if (tplOpen.has(u.id)) s += `<div class="kids" role="group">${templateHTML(templates[tpl], u)}</div>`;
      else s += `<button class="btn ghost small tplbtn" data-tpl="${h(u.id)}">${h(t('tplBtn'))}</button>`;
    }
    return s;
  }
  function templateHTML(tp, parent) {
    const row = (c) => { const pseudo = { echelon: c.echelon, type: parent.type, nation: parent.nation, template: true };
      return `<div class="node tpl"><button class="tog" disabled></button><span class="nm">${icon(pseudo)}<span>${h(c.suffix)} / ${h(parent.short || parent.name)}</span></span><span class="mark">${h(t('tplMark'))}</span></div>` +
        (c.children ? `<div class="kids">${c.children.map(row).join('')}</div>` : ''); };
    return `<p class="note">${h(L(tp, 'note'))}</p>` + tp.children.map(row).join('');
  }

  function render() {
    computeVisible();
    const roots = kids.get('__root') || [];
    const html = roots.map((u) => nodeHTML(u, 0)).join('');
    el.innerHTML = html || `<p class="empty">${h(t(query ? 'noHits' : 'noUnits'))}</p>`;
  }

  el.addEventListener('click', (ev) => {
    const tb = ev.target.closest('.tplbtn');
    if (tb) { tplOpen.add(tb.dataset.tpl); render(); return; }
    const node = ev.target.closest('.node[data-id]');
    if (!node) return;
    const id = node.dataset.id;
    if (ev.target.closest('.tog')) { expanded.has(id) ? expanded.delete(id) : expanded.add(id); render(); return; }
    if (ev.target.closest('.nm')) onSelect(id);
  });

  return {
    setUnits,
    search(q) { query = q.trim(); render(); },
    refresh: () => setUnits(units),
    select(id, reveal = true) {
      selected = id;
      if (reveal && id) { let c = byId.get(id); while (c && c.parent) { expanded.add(c.parent); c = byId.get(c.parent); } }
      render();
      if (reveal && id) el.querySelector(`.node[data-id="${CSS.escape(id)}"]`)?.scrollIntoView({ block: 'nearest' });
    },
  };
}
