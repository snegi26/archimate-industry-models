/* ---------- business case ----------
   Shared by both page templates. Rows come from the work-package properties, totals from the business case. */
function renderCase(C, box) {
  const P = n => `${n} (CAD m)`, num = s => esc(s).replace(/(^|\s)-/g, '$1−');
  const cell = (main, range) => `<b>${num(main)}</b>${range ? `<br><small>${num(range)}</small>` : ''}`;
  const list = (title, text) => `<div><b>${title}</b><ul>${text.split('; ').map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>`;
  const wps = Object.entries(E).filter(([, e]) => e.p['Recommendation']);
  const heads = ['Work package', 'Investment', 'Benefit a year', 'Running cost a year', 'Net present value', 'Payback', 'Advice'];
  const rows = wps.map(([k, e]) => { const p = e.p;
    return `<tr class="wp"><td><button type="button" class="chip" data-k="${k}">${esc(e.n)}</button><br><small>${esc(p['Build period'])}</small></td>`
      + `<td>${cell(p[P('Investment')], p[P('Investment range')])}</td>`
      + `<td>${cell(p[P('Expected annual benefit')], p[P('Annual benefit range')])}</td>`
      + `<td>${cell(p[P('Annual running cost')])}</td>`
      + `<td>${cell(p[P('Net present value')], p[P('Net present value range')])}</td>`
      + `<td>${esc(p['Payback'])}</td><td>${esc(p['Recommendation'])}</td></tr>`
      + `<tr class="why"><td colspan="${heads.length}" data-l="Basis"><details><summary>Assumptions</summary><div class="basis">`
      + list('Investment', p['Cost basis']) + list('Running cost a year', p['Running cost basis'])
      + list('Benefit a year at full run', p['Benefit basis'])
      + `<div><b>Not counted</b><p>${esc(p['Not counted'])}</p></div></div></details></td></tr>`; }).join('');
  box.innerHTML = `<p>Every figure is built from stated assumptions, such as team size, licences and what drives each benefit. `
    + `The organisation is fictional and every input is a sample value. Open a row's assumptions to see how it adds up.</p>`
    + `<p class="casenote">CAD millions, 2027 prices. The smaller figures are the range. ${esc(C.method)}</p>`
    + `<div class="scroll"><table class="stack case"><thead><tr>${heads.map(h => `<th>${h}</th>`).join('')}</tr></thead><tbody>${rows}`
    + `<tr class="sum"><td><b>All packages</b></td><td>${cell(C.investment, C.investmentRange)}</td><td>${cell(C.benefit, C.benefitRange)}</td>`
    + `<td>${cell(C.running)}</td><td>${cell(C.npv, C.npvRange)}</td><td>${esc(C.payback)}</td><td></td></tr></tbody></table></div>`
    + `<p class="casenote">${Object.entries(C.kinds).map(([k, v]) => `<b>[${esc(k)}]</b> ${esc(v)}`).join(' ')} `
    + `<a href="${esc(C.report)}" target="_blank" rel="noopener">Full report with break-even points</a></p>`;
  box.addEventListener('click', ev => { const b = ev.target.closest('button'); if (b) openEl(b.dataset.k); });
}
