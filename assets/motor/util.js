// Utilidades para animações (VIS) e gráficos (GRAF). Ficam no escopo global de propósito:
// o visuais.js de cada projeto usa estas funções diretamente.
const VIS = {}, GRAF = {};
// gerador aleatório com semente: mesmas imagens toda vez (PDF e miniaturas iguais)
function mulb(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const gauss = R => Math.sqrt(-2 * Math.log(R() * .999999 + 1e-7)) * Math.cos(6.2832 * R());
// prepara o canvas na resolução real (nítido no projetor); devolve [ctx, largura, altura] em px do palco
function tela(cv) {
  const w = cv.clientWidth, h = cv.clientHeight, k = Math.min(3, (window.ESC || 1) * (devicePixelRatio || 1)); if (!w || !h) return null;
  const Wd = Math.round(w * k), Hd = Math.round(h * k); if (cv.width !== Wd || cv.height !== Hd) { cv.width = Wd; cv.height = Hd; }
  const x = cv.getContext('2d'); x.setTransform(k, 0, 0, k, 0, 0); x.clearRect(0, 0, w, h); return [x, w, h];
}
const imprimindo = () => document.body.classList.contains('print');
const movimentoReduzido = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
// mapas de cor perceptuais (bons para projetor e daltonismo): rampa(t) -> [r,g,b], t em [0,1]
function rampa(hex) { const c = hex.split(',').map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16))); return t => { t = Math.max(0, Math.min(.9999, t)) * (c.length - 1); const i = t | 0, f = t - i; return c[i].map((v, k) => v + (c[i + 1][k] - v) * f); }; }
const MAPA = {
  viridis: rampa('#440154,#482878,#3e4a89,#31688e,#26828e,#1f9e89,#35b779,#6ece58,#b5de2b,#fde725'),
  magma: rampa('#000004,#1d1147,#51127c,#832681,#b73779,#e75263,#fc8961,#fec488,#fcfdbf'),
  cividis: rampa('#00204d,#2c3e6e,#575d6d,#7c7b78,#a59c74,#d3c064,#ffea46'),
  divergente: rampa('#3b4cc0,#6f92f3,#aac7fd,#dddddd,#f7b89c,#e7745b,#b40426')
};
const cor = (m, t) => `rgb(${MAPA[m](t).map(Math.round)})`;
const corTabela = (m, n = 64) => Array.from({ length: n }, (_, i) => cor(m, i / (n - 1)));
// projeção 3D simples (caixa vista de cima e de lado), para nuvens de pontos e volumes
function projetor({ cx, cy, esc, yaw = -.5, incl = .26, centro = [0, 0, 0] }) {
  const a = Math.cos(yaw), b = Math.sin(yaw);
  return (X, Y, Z) => { const x = X - centro[0], y = Y - centro[1], u = x * a - y * b, d = x * b + y * a; return [cx + u * esc, cy - (Z - centro[2]) * esc * .966 + d * incl * esc, d]; };
}
// SVG: criar elementos e texto com poucas linhas
const sv = (t, a = {}, p, txt) => { const e = document.createElementNS('http://www.w3.org/2000/svg', t); for (const k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; p && p.appendChild(e); return e; };
const txt = (p, x, y, t, o = {}) => sv('text', { x, y, 'font-size': o.s || 20, fill: o.c || 'var(--tinta)', 'text-anchor': o.a || 'start', 'font-weight': o.w || 400 }, p, t);
const grupo = (p, s, e) => sv('g', { ...(s != null ? { 'data-s': s } : {}), ...(e != null ? { 'data-e': e } : {}) }, p);
// número no formato do idioma (vírgula decimal em pt-BR)
const fmt = (v, d = 2) => v.toLocaleString(PROJETO.idioma || 'pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
