// Motor de slides: palco fixo de 1600x900 escalado para a janela (o 16:9 nunca deforma),
// passos por clique, animações em canvas, janela do apresentador, PDF por passo e auditoria.
// Variáveis globais vindas do construir.py: IMG (imagens), DADOS (json), NOTAS (falas), PROJETO (opções).
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const Q = location.search, PR = Q.includes('print'), AUD = Q.includes('auditoria'), FOTO = Q.includes('foto') || AUD;
const W = 1600, H = 900, SEG = { x0: 80, x1: 1520, y0: 45, y1: 855 }; // área segura (5 %)
const ehApoio = s => /^A\d/.test(s.dataset.id || '');

// ---------- imagens e componentes que só precisam de dados ----------
$$('[data-img]').forEach(e => { if (IMG[e.dataset.img]) e.style.backgroundImage = `url(${IMG[e.dataset.img]})`; });
$$('img[data-src]').forEach(e => { if (IMG[e.dataset.src]) e.src = IMG[e.dataset.src]; });
$$('[data-g]').forEach(e => GRAF[e.dataset.g] && GRAF[e.dataset.g](e));

// ---------- PDF: slide que troca de conteúdo a cada clique vira uma página por passo ----------
const totalPassos = s => {
  const a = $$('[data-s]', s).map(e => +e.dataset.s);
  $$('[data-modos]', s).forEach(e => a.push(e.dataset.modos.split(',').length - 1));
  $$('[data-quadros]', s).forEach(e => a.push(e.dataset.quadros.split(',').length - 1));
  $$('[data-foco]', s).forEach(e => a.push(+e.dataset.foco));
  $$('[data-hl]', s).forEach(e => a.push(+e.dataset.hl));
  return Math.max(0, ...a);
};
if (PR) $$('.s').forEach(s => {
  const troca = $$('[data-e]', s).length || $$('[data-modos],[data-quadros],[data-hl]', s).length;
  if (!troca || s.classList.contains('pdf-unico')) return;
  let ult = s; s.dataset.passo = 0;
  for (let q = 1; q <= totalPassos(s); q++) { const c = s.cloneNode(true); c.dataset.passo = q; ult.after(c); ult = c; }
});

const stage = $('#stage'), SL = $$('.s'); let i = 0, p = 0, margem = 1;
let numPrincipal = 0; SL.forEach(s => { if (!s.dataset.passo || s.dataset.passo === '0') numPrincipal += ehApoio(s) ? 0 : 1; s.dataset.n = ehApoio(s) ? s.dataset.id : numPrincipal; });

// ---------- quadros: imagens que mudam por clique (tocador) ----------
function quadro(s, f) {
  $$('[data-quadros]', s).forEach(c => {
    $$('.sprite', c).forEach(e => { const n = +(e.dataset.n || 4); e.style.backgroundSize = `${n * 100}% 100%`; e.style.backgroundPosition = `${(e.dataset.f ?? f) * 100 / Math.max(1, n - 1)}% 0`; });
    $$('img[data-seq]', c).forEach(e => { const k = e.dataset.seq + '_' + f; if (IMG[k]) e.src = IMG[k]; });
    $$('.quadros button', c).forEach((b, k) => b.classList.toggle('at', k === f));
  });
}
$$('[data-quadros]').forEach(c => {
  const rot = (c.dataset.rotulos || '').split('|').filter(Boolean), bar = $('.quadros', c);
  if (bar) rot.forEach((t, k) => { const b = document.createElement('button'); b.textContent = t; b.onclick = () => { const q = SL[i].qd.indexOf(k); q >= 0 ? vai(i, q) : quadro(SL[i], k); }; bar.appendChild(b); });
});
SL.forEach(s => {
  s.np = totalPassos(s);
  const qd = $('[data-quadros]', s); s.qd = qd ? qd.dataset.quadros.split(',').map(Number) : null;
  s.vis = $$('canvas[data-v]', s).map(c => ({ c, v: null }));
  if (s.qd) quadro(s, s.qd[0]);
});

function passos(s, n) {
  $$('[data-s]', s).forEach(e => e.classList.toggle('on', n >= +e.dataset.s && n < (e.dataset.e ? +e.dataset.e : 999)));
  $$('[data-hl]', s).forEach(e => e.classList.toggle('hl', +e.dataset.hl === n));
  $$('[data-foco]', s).forEach(e => e.classList.toggle('apaga', n > 0 && +e.dataset.foco !== n));
  if (s.qd) quadro(s, s.qd[Math.min(s.qd.length - 1, n)]);
  s.vis.forEach(v => { const m = v.c.dataset.modos; v.m = m ? m.split(',')[Math.min(n, m.split(',').length - 1)] : undefined; v.v && v.v.passo && v.v.passo(n); });
}
function vis(v) { if (!v.v) { const f = VIS[v.c.dataset.v]; v.v = f ? f(v.c) : { q() {} }; } return v.v; }
function vai(k, n = 0) {
  k = Math.max(0, Math.min(SL.length - 1, k));
  const novo = k !== i || !SL[k].classList.contains('on'); i = k;
  p = n === 'fim' ? SL[i].np : Math.max(0, Math.min(SL[i].np, n)); const s = SL[i];
  SL.forEach((x, q) => x.classList.toggle('on', q === i));
  stage.classList.toggle('escuro', s.classList.contains('capa'));
  if (novo) s.vis.forEach(v => { const o = vis(v); o.entra && o.entra(); });
  passos(s, p);
  $('#num').textContent = s.dataset.n; $('#sec').textContent = s.dataset.sec || '';
  $('#pts').innerHTML = Array.from({ length: s.np }, (_, q) => `<i class="${q < p ? 'on' : ''}"></i>`).join('');
  $('#progresso').style.height = `${100 * progresso()}%`;
  $('#notas').innerHTML = nota(s.dataset.id);
  try { history.replaceState(null, '', Q + '#' + s.dataset.id + (p ? '.' + p : '')); } catch (e) {}
  apresentador();
}
const prox = () => p < SL[i].np ? vai(i, p + 1) : i < SL.length - 1 && vai(i + 1);
const ant = () => p > 0 ? vai(i, p - 1) : i > 0 && vai(i - 1, 'fim');
function nota(id) { const n = NOTAS[id]; return n ? `<b>${n.ideia || ''}</b>${(n.fala || []).map(t => `<p>${t}</p>`).join('')}` : ''; }

// ---------- escala do palco ----------
function ajusta() { const k = Math.min(innerWidth / W, innerHeight / H) * margem; window.ESC = k; if (!PR) stage.style.transform = `scale(${k}) translate(-50%,-50%)`; }
addEventListener('resize', ajusta);
// barra lateral: animação opcional VIS.trilho (recebe o progresso de 0 a 1)
const TRI = { c: $('#trilho canvas'), v: null }; if (VIS.trilho && TRI.c) TRI.v = VIS.trilho(TRI.c);
const progresso = () => { const fim = SL.findIndex(x => x.dataset.id === 'fim'); return Math.min(1, i / Math.max(1, fim < 0 ? SL.length - 1 : fim)); };
let ult = performance.now();
function laco(t) { const dt = Math.max(0, Math.min(.1, (t - ult) / 1000)); ult = t; for (const v of SL[i].vis) v.v && v.v.q(dt, v.m); if (TRI.v && !stage.classList.contains('escuro')) TRI.v.q(dt, progresso()); requestAnimationFrame(laco); }

// ---------- janela do apresentador ----------
let jan = null, t0 = null;
function apresentador() {
  if (!jan || jan.closed) return; const prx = SL[i + 1], tit = s => (($('h2,h1', s) || {}).textContent || '').trim();
  jan.document.body.innerHTML = `<div style="display:flex;justify-content:space-between;color:#777;font:600 20px system-ui"><span>Slide ${SL[i].dataset.n}, passo ${p} de ${SL[i].np}</span><span id="rl"></span></div><h1 style="font:600 30px system-ui;margin:14px 0">${tit(SL[i])}</h1><div style="font:23px/1.5 system-ui">${nota(SL[i].dataset.id)}</div><p style="color:#777;font:19px system-ui;margin-top:24px">Depois: ${prx ? tit(prx) : 'fim'}</p>`;
}
function abreApresentador() { jan = open('', 'roteiro', 'width=900,height=700'); if (!jan) return; jan.document.title = 'Falas'; jan.document.body.style.cssText = 'padding:28px;max-width:900px;margin:auto'; t0 = t0 || Date.now(); apresentador(); jan.document.onkeydown = tecla; }
setInterval(() => { if (jan && !jan.closed && t0) { const e = jan.document.getElementById('rl'), s = (Date.now() - t0) / 1000 | 0; if (e) e.textContent = `${s / 60 | 0}:${String(s % 60).padStart(2, '0')}`; } }, 500);

// ---------- teclado, clique, índice ----------
const cheia = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
const ACAO = { ant, prox, ind: () => $('#indice').classList.toggle('on'), tela: cheia, apr: abreApresentador };
function tecla(e) {
  if (e.target.tagName === 'INPUT' && e.key.startsWith('Arrow')) return; if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key;
  if (['ArrowRight', 'ArrowDown', ' ', 'Enter', 'PageDown'].includes(k)) { if (e.target.tagName === 'BUTTON' && (k === ' ' || k === 'Enter')) return; e.preventDefault(); prox(); }
  else if (['ArrowLeft', 'ArrowUp', 'Backspace', 'PageUp'].includes(k)) { e.preventDefault(); ant(); }
  else if (k === 'Home') vai(0); else if (k === 'End') vai(SL.length - 1);
  else if (/^[fF]$/.test(k)) cheia(); else if (/^[mM]$/.test(k)) ACAO.ind(); else if (/^[nN]$/.test(k)) $('#notas').classList.toggle('on');
  else if (/^[pP]$/.test(k)) abreApresentador(); else if (/^[bB]$/.test(k)) $('#preto').classList.toggle('on');
  else if (k === '+' || k === '=') { margem = Math.min(1, margem + .02); ajusta(); } else if (k === '-') { margem = Math.max(.7, margem - .02); ajusta(); }
  else if (k === 'Escape') ['#indice', '#preto', '#notas', '#ajuda'].forEach(s => $(s).classList.remove('on'));
  else if (k === 'h' || k === 'H' || k === '?') $('#ajuda').classList.toggle('on');
}
addEventListener('keydown', tecla);
stage.addEventListener('click', e => { if (e.target.closest('button,input,a,select,.ctl')) return; const r = stage.getBoundingClientRect(); (e.clientX - r.left) < r.width * .2 ? ant() : prox(); if (document.activeElement) document.activeElement.blur(); });
$$('input').forEach(x => x.addEventListener('change', () => x.blur()));
$$('#nav button').forEach(b => b.onclick = () => { ACAO[b.dataset.a](); b.blur(); });
$('#indice').innerHTML = SL.map((s, k) => `<button data-k="${k}"><b>${s.dataset.n}</b>${(($('h2,h1', s) || {}).textContent || '')}</button>`).join('');
$('#indice').onclick = e => { const b = e.target.closest('button'); if (b) { $('#indice').classList.remove('on'); vai(+b.dataset.k); } };
let tm; addEventListener('mousemove', () => { document.body.classList.add('mexe'); clearTimeout(tm); tm = setTimeout(() => document.body.classList.remove('mexe'), 2200); });

// ---------- auditoria (usada pelo verificar.py) ----------
const ERROS = []; addEventListener('error', e => ERROS.push(String(e.message)));
function auditoria() {
  const R = stage.getBoundingClientRect(), k = R.width / W, prob = [], visto = new Set(), add = t => { if (!visto.has(t)) { visto.add(t); prob.push(t); } };
  SL.forEach((s, q) => {
    for (let n = 0; n <= s.np; n++) {
      vai(q, n); s.vis.forEach(v => { try { vis(v).q(.03, v.m); } catch (e) { add(`${s.dataset.id}: erro na animação "${v.c.dataset.v}": ${e.message}`); } });
      if (s.classList.contains('capa')) continue;
      $$('h1,h2,h3,p,li,td,th,img,canvas,svg,.eq,.cod,.sprite,.num,button,input', s).forEach(e => {
        if (e.tagName === 'IMG' && (e.dataset.src || e.dataset.seq || e.getAttribute('src')) && !(e.naturalWidth > 0)) add(`${s.dataset.id}: imagem sem conteúdo (${e.dataset.src || e.dataset.seq || e.getAttribute('src').slice(0, 40)})`);
        if (e.closest('.fonte') || e.closest('svg') !== e && e.closest('svg')) return; const b = e.getBoundingClientRect(); if (!b.width || !b.height) return;
        if (getComputedStyle(e).visibility === 'hidden') return;
        const x0 = (b.left - R.left) / k, x1 = (b.right - R.left) / k, y0 = (b.top - R.top) / k, y1 = (b.bottom - R.top) / k;
        if (x0 < SEG.x0 - 1 || x1 > SEG.x1 + 1 || y0 < SEG.y0 - 1 || y1 > SEG.y1 + 1) add(`${s.dataset.id} (passo ${n}): <${e.tagName.toLowerCase()}> fora da área segura [${[x0, y0, x1, y1].map(Math.round)}] "${(e.textContent || '').trim().slice(0, 30)}"`);
        if (e.matches('.eq,.cod') && e.scrollWidth > e.clientWidth + 1) add(`${s.dataset.id}: ${e.className} mais larga que a caixa (diminua a fonte ou quebre a linha)`);
      });
    }
    const N = NOTAS[s.dataset.id];
    if (!N && !ehApoio(s) && Object.keys(NOTAS).length) add(`${s.dataset.id}: sem fala no roteiro`);
    if (N) { const m = Math.max(0, ...(N.fala || []).map(t => +((t.match(/^\[(\d+)\]/) || [])[1] || 0))); if (m !== s.np) add(`${s.dataset.id}: roteiro vai até o clique ${m}, mas o slide tem ${s.np} clique(s)`); }
  });
  Object.keys(NOTAS).forEach(id => { if (!SL.some(s => s.dataset.id === id)) add(`roteiro tem fala para "${id}", que não existe nos slides`); });
  ERROS.forEach(e => add('erro de JavaScript: ' + e));
  const pre = document.createElement('pre'); pre.id = 'auditoria';
  pre.textContent = JSON.stringify({ slides: SL.length, cliques: SL.reduce((a, s) => a + s.np, 0), problemas: prob });
  document.body.appendChild(pre);
}

// ---------- início ----------
if (PR) {
  document.body.classList.add('print'); window.ESC = 1;
  SL.forEach(s => { s.vis.forEach(v => vis(v)); passos(s, s.dataset.passo ? +s.dataset.passo : s.np); s.vis.forEach(v => { for (let k = 0; k < (+v.c.dataset.quadrosPdf || 90); k++) v.v.q(.03, v.m); }); });
} else {
  ajusta(); const h = location.hash.slice(1).split('.'), k = SL.findIndex(s => s.dataset.id === h[0]); vai(k < 0 ? 0 : k, +(h[1] || 0));
  if (FOTO) { const st = document.createElement('style'); st.textContent = '*{transition:none!important;animation-duration:.01s!important}'; document.head.append(st); for (let q = 0; q < 120; q++) SL[i].vis.forEach(v => v.v && v.v.q(.03, v.m)); if (TRI.v) TRI.v.q(.03, progresso()); }
  if (AUD) addEventListener('load', () => setTimeout(auditoria, 0)); else requestAnimationFrame(laco);
}
window.vai = vai; window.SLIDES = SL;
})();
