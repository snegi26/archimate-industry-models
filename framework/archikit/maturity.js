/* ---------- architecture maturity ----------
   Shared by both page templates. The table comes from the properties that archikit/maturity.py writes. */
function renderMaturity(box) {
  const AT = /^ACMM level, end of (\d+)$/, rows = Object.entries(E).filter(([, e]) => e.p['Evidence for the target level']);
  const section = box.closest('section');
  if (!rows.length) { section.remove(); return; }
  const years = Object.keys(rows[0][1].p).map(p => AT.exec(p)).filter(Boolean).map(m => m[1]);
  const total = year => E.bo_acmm.p[`ACMM result, end of ${year}`];
  const body = rows.map(([k, e]) => `<tr><td><button type="button" class="chip" data-k="${k}">${esc(e.n.split(':')[0])}</button></td>`
    + years.map(y => { const l = e.p[`ACMM level, end of ${y}`]; return `<td class="lv lv${l}">${l}</td>`; }).join('')
    + `<td>${esc(e.p['Evidence for the target level'])}</td><td>${esc(e.p['Why this target'])}</td></tr>`).join('');
  const sum = (label, re) => `<tr class="sum"><td><b>${label}</b></td>${years.map(y => `<td class="lv"><b>${re.exec(total(y))[1]}</b></td>`).join('')}<td></td><td></td></tr>`;
  box.innerHTML = `<div class="scroll"><table class="stack case"><thead><tr><th style="width:17%">Characteristic</th>`
    + `${years.map(y => `<th>End ${y}</th>`).join('')}<th>Evidence at the target level</th><th>Why stop there</th></tr></thead><tbody>${body}`
    + sum('Mean', /mean ([\d.]+)/) + sum('Level claimed', /^Level (\d)/) + `</tbody></table></div>`
    + `<p class="casenote">Levels: 1 initial, 2 under development, 3 defined, 4 managed, 5 measured. The claimed level is the one that every `
    + `characteristic has reached. The first column is an estimate until an independent assessment replaces it. ACMM comes from the US `
    + `Department of Commerce; The Open Group <a href="https://pubs.opengroup.org/togaf-standard/architecture-maturity-models" target="_blank" `
    + `rel="noopener">presents it as an example</a>.</p>`;
  box.addEventListener('click', ev => { const b = ev.target.closest('button'); if (b) openEl(b.dataset.k); });
}
