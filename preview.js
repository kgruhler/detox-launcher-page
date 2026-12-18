// Shared by the German and English phone previews. All choices stay on this page.
function setupHeaderPreview(screen, sheet, showSheet, closeSheet) {
  const de = document.documentElement.lang === 'de';
  const label = de
    ? {clock:'Uhr', date:'Datum', font:'Schriftart', size:'Größe', weight:'Stärke', color:'Farbe',
       reset:'Zurücksetzen', done:'Fertig', home:'Startseite anpassen', colors:['Weiß','Aprikose','Mint','Flieder']}
    : {clock:'Clock', date:'Date', font:'Font', size:'Size', weight:'Weight', color:'Color',
       reset:'Reset', done:'Done', home:'Customize home screen', colors:['White','Apricot','Mint','Lilac']};
  const defaults = () => ({
    clock:{font:0, size:92, weight:700}, date:{font:0, size:20, weight:700}, color:0
  });
  const colors = ['#ffffff','#ffbf93','#9ce6ce','#d3c0ff'];
  const fonts = ['inherit', 'Georgia, serif', 'monospace'];
  let style = defaults();

  function apply() {
    for (const part of ['clock','date']) {
      const current = style[part];
      const factor = part === 'clock' ? .225 / 92 : .047 / 20;
      const element = document.getElementById(part);
      element.style.fontFamily = fonts[current.font];
      element.style.fontSize = `calc(var(--pw) * ${factor * current.size})`;
      element.style.fontWeight = current.weight;
      element.style.color = colors[style.color];
    }
    screen.querySelector('.info').style.color = colors[style.color];
  }

  function edit(part) {
    const current = style[part];
    const clock = part === 'clock';
    showSheet(`<div class="editor">
      <div class="pair">
        <button data-part="clock" aria-pressed="${clock}">${label.clock}</button>
        <button data-part="date" aria-pressed="${!clock}">${label.date}</button>
      </div>
      <label>${label.font}<select name="font"><option>System</option><option>Serif</option><option>Mono</option></select></label>
      <label>${label.size}<input type="range" name="size" min="${clock ? 48 : 14}" max="${clock ? 108 : 28}" step="${clock ? 4 : 1}" value="${current.size}"></label>
      <label>${label.weight}<input type="range" name="weight" min="100" max="900" step="100" value="${current.weight}"></label>
      <div class="colors">${label.color}
        ${colors.map((color,i) => `<button data-color="${i}" style="--swatch:${color}" aria-label="${label.colors[i]}" aria-pressed="${style.color === i}"></button>`).join('')}
      </div>
      <div class="pair"><button class="reset">${label.reset}</button><button class="done">${label.done}</button></div>
    </div>`);
    screen.classList.add('editing');
    sheet.setAttribute('aria-label', label.home);
    sheet.querySelector('[aria-pressed=true]').focus({preventScroll:true});
    const font = sheet.querySelector('select');
    font.selectedIndex = current.font;
    font.onchange = () => { current.font = font.selectedIndex; apply(); };
    sheet.querySelectorAll('input').forEach(input => {
      input.oninput = () => { current[input.name] = input.valueAsNumber; apply(); };
    });
    sheet.querySelectorAll('[data-color]').forEach(button => {
      button.onclick = () => {
        style.color = Number(button.dataset.color);
        sheet.querySelectorAll('[data-color]').forEach(b => b.setAttribute('aria-pressed', b === button));
        apply();
      };
    });
    sheet.querySelector('.reset').onclick = () => { style = defaults(); apply(); edit(part); };
    sheet.querySelector('.done').onclick = closeSheet;
  }
  sheet.addEventListener('click', event => {
    const button = event.target.closest('[data-part]');
    if (button) {
      if (button.dataset.part === 'info') editInfo();
      else edit(button.dataset.part);
    }
  });
  const infoLabel = de ? 'Anzeigen' : 'Show on home screen';
  function editInfo() {
    const info = screen.querySelector('.info');
    const items = [
      [info.querySelector('span'), de ? 'Wetter' : 'Weather'],
      [info.querySelector('button'), de ? 'Nächster Termin' : 'Next event'],
      [document.getElementById('usage'), de ? 'Bildschirmzeit' : 'Screen time']
    ];
    showSheet(`<h4>${infoLabel}</h4><div class="editor">
      ${items.map(([el, name]) => `<label>${name}<input type="checkbox" ${el.hidden ? '' : 'checked'}></label>`).join('')}
      <button class="done">${label.done}</button></div>`);
    sheet.querySelectorAll('input').forEach((input,i) => {
      input.onchange = () => {
        items[i][0].hidden = !input.checked;
        info.querySelector('.divider').hidden = items[0][0].hidden || items[1][0].hidden;
      };
    });
    sheet.querySelector('.done').onclick = closeSheet;
  }
  return part => {
    if (part === 'info') return editInfo();
    if (part) return edit(part);
    showSheet(`<h4>${label.home}</h4><div class="editor">
      <button data-part="clock">${label.clock}</button>
      <button data-part="date">${label.date}</button>
      <button data-part="info">${infoLabel}</button>
      <button class="done">${label.done}</button></div>`);
    sheet.querySelector('.done').onclick = closeSheet;
  };
}

function setupOneHandPreview(apps, norm, esc, reduced) {
  const de = document.documentElement.lang === 'de';
  const sc = document.getElementById('screen2');
  if (!sc) return;
  const list2 = document.getElementById('list2');
  const alpha2 = document.getElementById('alpha2');
  const bubble = document.getElementById('bubble2');
  const bTxt = document.getElementById('bubbleTxt');
  const bSub = document.getElementById('bubbleSub');
  const arrow = document.getElementById('arrow2');
  const thumb = document.getElementById('thumb2');
  const toast2 = document.getElementById('toast2');

  const examples = ['Scanner', 'Shazam', 'Shop', 'Slack', 'Snapchat', 'Snapseed', 'Solitaire',
    'SoundCloud', 'Speedtest', 'Steam', 'Strava', 'Sudoku'];
  const sorted = [...apps, ...examples].sort((a, b) => a.localeCompare(b, de ? 'de' : 'en'));
  const byL = {};
  sorted.forEach(a => { const L = norm(a)[0].toUpperCase(); (byL[L] = byL[L] || []).push(a); });
  const letters2 = Object.keys(byL);
  list2.innerHTML = sorted.map(a => `<div class="it" data-l="${norm(a)[0].toUpperCase()}">${esc(a)}</div>`).join('');
  alpha2.innerHTML = letters2.map(L => `<span data-l="${L}">${L}</span>`).join('');

  const u = () => sc.clientWidth / 300;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  let phase = 'idle', letter = null, holdT = null, holdRef = null, armRef = null, cur = { x: 0, y: 0 };
  let idx = 0, position = 0, lastY = 0, step = 20;
  let edgeTimer, deepest, pauseY, activePointer = null, clearTimer;
  const edge = () => sc.clientHeight - 44 * u();
  function stopEdge() {
    clearTimeout(edgeTimer);
    edgeTimer = null;
  }
  function updateEdge() {
    const y = cur.y;
    if (y < edge()) {
      stopEdge();
      deepest = y;
      pauseY = null;
    } else {
      deepest = Math.max(y, deepest);
      if (pauseY === null && deepest - y >= 2 * u()) {
        pauseY = y;
        stopEdge();
      }
      if (pauseY !== null) {
        pauseY = Math.min(pauseY, y);
        if (y >= Math.min(deepest, pauseY + 4 * u())) {
          pauseY = null;
          deepest = y;
        }
      }
      if (pauseY === null && !edgeTimer && idx < byL[letter].length - 1) {
        edgeTimer = setTimeout(advance, 500);
      }
    }
    bSub.textContent = pauseY !== null
      ? (de ? 'Pause · ↓ weiter' : 'Paused · ↓ resume')
      : (de ? 'Loslassen zum Öffnen' : 'Release to open');
  }
  function advance() {
    edgeTimer = null;
    if (phase !== 'selecting' || idx >= byL[letter].length - 1) return;
    position = idx + 1.5;
    selectIdx(idx + 1);
    if (idx < byL[letter].length - 1) edgeTimer = setTimeout(advance, 350);
  }

  function alphaBox() {
    const r = alpha2.getBoundingClientRect(), s = sc.getBoundingClientRect();
    return { top: r.top - s.top, h: r.height, cx: r.left - s.left + r.width / 2, bottom: r.bottom - s.top };
  }
  function letterAt(y) {
    const b = alphaBox();
    return letters2[clamp(Math.floor((y - b.top) / b.h * letters2.length), 0, letters2.length - 1)];
  }
  function yOf(L) { const b = alphaBox(); return b.top + (letters2.indexOf(L) + .5) * b.h / letters2.length; }
  function clearHit() { list2.querySelectorAll('.hit').forEach(el => el.classList.remove('hit')); }
  function scrollTo(L, i) {
    const items = list2.querySelectorAll(`[data-l="${L}"]`);
    const el = items[i] || items[0];
    if (el) {
      const top = list2.getBoundingClientRect().top - sc.getBoundingClientRect().top;
      const offset = clamp(cur.y - top - 60 * u(), 0, list2.clientHeight - el.offsetHeight);
      list2.scrollTop = el.offsetTop - offset;
    }
    return el;
  }
  function showLetter(L) {
    bubble.classList.add('on'); bubble.classList.remove('app');
    bTxt.textContent = L; bSub.textContent = '';
    alpha2.querySelectorAll('span').forEach(s => s.classList.toggle('cur', s.dataset.l === L));
    clearHit(); scrollTo(L, 0);
  }
  function setThumb(p, on) { thumb.style.left = p.x + 'px'; thumb.style.top = p.y + 'px'; thumb.classList.toggle('on', on); }
  function showArrow(p, txt) {
    arrow.textContent = txt; arrow.style.left = p.x + 'px'; arrow.style.top = (p.y - 22 * u()) + 'px';
    arrow.classList.add('on');
  }
  function setArmed(on) { alpha2.classList.toggle('armed', on); bubble.classList.toggle('armed', on); if (!on) arrow.classList.remove('on'); }
  function startHold(p) {
    clearTimeout(holdT); holdRef = p;
    holdT = setTimeout(() => {
      if (phase !== 'letter') return;
      phase = 'armed'; armRef = { ...cur }; setArmed(true); showArrow(cur, '←');
    }, 100);
  }
  function selectIdx(i) {
    idx = i;
    const a = byL[letter][i];
    bubble.classList.add('app'); bTxt.textContent = a;
    clearHit(); const el = scrollTo(letter, i); if (el) el.classList.add('hit');
  }
  function down(p) {
    clearTimeout(clearTimer);
    cur = p; phase = 'letter'; letter = letterAt(p.y); showLetter(letter); setThumb(p, true); startHold(p);
  }
  function move(p) {
    cur = p; setThumb(p, true);
    if (phase === 'letter') {
      const L = letterAt(p.y);
      if (L !== letter) { letter = L; showLetter(L); startHold(p); }
      else if (Math.hypot(p.x - holdRef.x, p.y - holdRef.y) > 6 * u()) startHold(p);
    } else if (phase === 'armed') {
      const inward = armRef.x - p.x, dy = Math.abs(p.y - armRef.y);
      if (dy > 12 * u() + Math.max(0, inward) * 1.25) {
        phase = 'letter'; setArmed(false); letter = letterAt(p.y); showLetter(letter); startHold(p);
      } else if (inward >= 32 * u()) {
        phase = 'selecting';
        position = .5;
        deepest = lastY = p.y;
        pauseY = null;
        step = clamp((edge() - p.y) / byL[letter].length, 18 * u(), 28 * u());
        selectIdx(0); updateEdge(); showArrow(p, '↕');
      } else showArrow(p, '←');
    } else if (phase === 'selecting') {
      if (armRef.x - p.x < 16 * u()) {
        stopEdge(); phase = 'armed'; armRef = p;
        showLetter(letter); showArrow(p, '←'); return;
      }
      const last = byL[letter].length - 1;
      position = clamp(position + (p.y - lastY) / step, 0, last + .5);
      lastY = p.y;
      if (position < idx - .2 || position >= idx + 1.2) selectIdx(Math.floor(position));
      updateEdge();
      showArrow(p, '↕');
    }
  }
  let t2;
  function toastIt(msg) { toast2.textContent = msg; toast2.classList.add('on'); clearTimeout(t2); t2 = setTimeout(() => toast2.classList.remove('on'), 1500); }
  function up(cancelled = false) {
    clearTimeout(holdT); stopEdge();
    const chosen = !cancelled && phase === 'selecting' ? byL[letter][idx] : null;
    phase = 'idle'; setArmed(false); bubble.classList.remove('on', 'app');
    alpha2.querySelectorAll('.cur').forEach(s => s.classList.remove('cur'));
    setThumb(cur, false);
    if (chosen) { opened(chosen); clearTimer = setTimeout(clearHit, 900); } else clearHit();
  }

  const local = e => { const r = sc.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; };
  function opened(app) { toastIt(de ? app + ' öffnet sich …' : 'Opening ' + app + ' …'); }
  alpha2.addEventListener('pointerdown', e => {
    if (activePointer !== null || e.button !== 0) return;
    e.preventDefault();
    activePointer = e.pointerId;
    alpha2.setPointerCapture(e.pointerId);
    down(local(e));
  });
  alpha2.addEventListener('pointermove', e => { if (e.pointerId === activePointer) move(local(e)); });
  for (const type of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    alpha2.addEventListener(type, e => {
      if (e.pointerId !== activePointer) return;
      activePointer = null;
      up(type !== 'pointerup');
    });
  }
  list2.addEventListener('click', e => { const it = e.target.closest('.it'); if (it) opened(it.textContent); });
  sc.addEventListener('pointerdown', stopDemo2, true);

  let demoRunning = false, runId = 0, scheduled, observer;
  const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  function wait(ms) { return new Promise(res => setTimeout(res, ms)); }
  function glide(to, ms, id) {
    const from = { ...cur }, t0 = performance.now();
    return new Promise(res => {
      (function f(now) {
        if (id !== runId) return res();
        const k = Math.min(1, (now - t0) / ms), e = ease(k);
        move({ x: from.x + (to.x - from.x) * e, y: from.y + (to.y - from.y) * e });
        k < 1 ? requestAnimationFrame(f) : res();
      })(t0);
    });
  }
  async function demo2() {
    if (activePointer !== null) return;
    stopDemo2();
    const id = ++runId; demoRunning = true;
    const live = () => id === runId;
    const b = alphaBox();
    cur = { x: b.cx, y: yOf('K') }; setThumb(cur, true);
    await wait(350); if (!live()) return;
    down({ ...cur });
    await glide({ x: b.cx, y: yOf('S') }, 900, id); if (!live()) return;
    await wait(550); if (!live()) return;
    await glide({ x: b.cx - 44 * u(), y: cur.y + 10 * u() }, 380, id); if (!live()) return;
    await wait(450); if (!live()) return;
    await glide({ x: cur.x, y: edge() + 22 * u() }, 600, id); if (!live()) return;
    await wait(1100); if (!live()) return;
    await glide({ x: cur.x, y: cur.y - 7 * u() }, 180, id); if (!live()) return;
    await wait(1150); if (!live()) return;
    await glide({ x: cur.x, y: cur.y + 7 * u() }, 180, id); if (!live()) return;
    await wait(980); if (!live()) return;
    demoRunning = false; up();
  }
  function stopDemo2() {
    clearTimeout(scheduled);
    if (observer) observer.disconnect();
    if (!demoRunning) return;
    runId++; demoRunning = false; up(true);
  }

  document.getElementById('replay2').addEventListener('click', demo2);
  if (!reduced && 'IntersectionObserver' in window) {
    observer = new IntersectionObserver(es => {
      if (es.some(e => e.isIntersecting)) { observer.disconnect(); scheduled = setTimeout(demo2, 500); }
    }, { threshold: .7 });
    observer.observe(sc);
  }
}
