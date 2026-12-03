// Visuais do exemplo. Cada VIS.nome desenha num <canvas data-v="nome">; cada GRAF.nome, num <svg data-g="nome">.

// Campo de temperatura numa placa (equação do calor, diferenças finitas explícitas).
// Animação didática: mostra o mecanismo, não reproduz um material específico.
function placa(nx = 72, ny = 44) {
  const T = new Float32Array(nx * ny), N = new Float32Array(nx * ny), F = [];
  return {
    nx, ny, T,
    fontes(lista) { F.length = 0; F.push(...lista); T.fill(0); },
    passo(alfa = .23, borda = 0) {            // alfa < 0,25 mantém o método estável
      for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
        const k = i + j * nx; N[k] = T[k] + alfa * (T[k - 1] + T[k + 1] + T[k - nx] + T[k + nx] - 4 * T[k]);
      }
      for (let i = 0; i < nx; i++) { N[i] = N[i + nx] * (1 - borda); N[i + (ny - 1) * nx] = N[i + (ny - 2) * nx] * (1 - borda); }
      for (let j = 0; j < ny; j++) { N[j * nx] = N[1 + j * nx] * (1 - borda); N[nx - 1 + j * nx] = N[nx - 2 + j * nx] * (1 - borda); }
      for (const [x, y, r] of F) for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) if (i * i + j * j <= r * r) N[(x + i) + (y + j) * nx] = 1;
      T.set(N);
    },
    desenha(x, X, Y, w, h, mapa = 'magma') {
      const c = placa.tmp || (placa.tmp = document.createElement('canvas')); c.width = nx; c.height = ny;
      const g = c.getContext('2d'), im = g.createImageData(nx, ny), tab = placa.tab || (placa.tab = Array.from({ length: 256 }, (_, i) => MAPA[mapa](i / 255)));
      for (let k = 0; k < nx * ny; k++) { const v = tab[Math.min(255, T[k] * 255 | 0)]; im.data[4 * k] = v[0]; im.data[4 * k + 1] = v[1]; im.data[4 * k + 2] = v[2]; im.data[4 * k + 3] = 255; }
      g.putImageData(im, 0, 0); x.imageSmoothingEnabled = true; x.drawImage(c, X, Y, w, h);
    }
  };
}

VIS.capa = cv => {
  const P = placa(40, 90), R = mulb(4); let t = 0;
  P.fontes([[20, 84, 3]]);
  return { q(dt) {
    const r = tela(cv); if (!r) return; const [x, w, h] = r; t += dt;
    for (let k = 0; k < 3; k++) P.passo(.24);
    if (R() < .03) P.fontes([[8 + (R() * 24 | 0), 80 + (R() * 6 | 0), 3]]);
    P.desenha(x, 0, 0, w, h);
    const gr = x.createLinearGradient(0, 0, w * .55, 0); gr.addColorStop(0, getComputedStyle(cv).getPropertyValue('--escuro') || '#1b1020'); gr.addColorStop(1, 'rgba(27,16,32,0)');
    x.fillStyle = gr; x.fillRect(0, 0, w * .55, h);
  } };
};

VIS.calor = cv => {
  const P = placa(), modos = {
    centro: [[36, 22, 3]],
    duas: [[18, 14, 3], [54, 30, 3]],
    borda: [[36, 22, 3]]
  };
  let ult = null;
  return { q(dt, m = 'centro') {
    if (m !== ult) { ult = m; P.fontes(modos[m]); }
    const r = tela(cv); if (!r) return; const [x, w, h] = r;
    for (let k = 0; k < 4; k++) P.passo(.23, m === 'borda' ? .35 : 0);   // o PDF chama q() ~90 vezes: mesmo estado da tela
    const ph = Math.min(h - 70, w * P.ny / P.nx), pw = ph * P.nx / P.ny, X = (w - pw) / 2;
    P.desenha(x, X, 0, pw, ph); x.strokeStyle = '#1d1a24'; x.lineWidth = 2; x.strokeRect(X, 0, pw, ph);
    if (m === 'borda') { x.strokeStyle = '#2563eb'; x.lineWidth = 8; x.strokeRect(X + 4, 4, pw - 8, ph - 8); }
    for (let i = 0; i < 200; i++) { x.fillStyle = cor('magma', i / 199); x.fillRect(w / 2 - 150 + i * 1.5, ph + 22, 1.6, 12); }
    x.fillStyle = '#5d5866'; x.font = '18px "Segoe UI",sans-serif'; x.textAlign = 'left'; x.fillText('frio', w / 2 - 150, ph + 58); x.textAlign = 'right'; x.fillText('quente', w / 2 + 150, ph + 58);
  } };
};

// Barra lateral: enche de "calor" conforme a apresentação avança.
// Recebe o progresso (0 a 1) e sobe suavemente até ele.
VIS.trilho = cv => { let nivel = 0; return { q(dt, alvo) {
  nivel += (alvo - nivel) * Math.min(1, dt * 4); const r = tela(cv); if (!r) return; const [x, w, h] = r, topo = 170, n = 40, alt = (h - topo - 30) / n;
  for (let k = 0; k < n; k++) { if ((k + .5) / n > nivel) break; x.fillStyle = cor('magma', .3 + .65 * k / n); x.fillRect(22, h - 30 - (k + 1) * alt + 2, w - 44, alt - 4); }
} }; };

// Curvas de temperatura (dados ilustrativos de dados/medidas.json): uma série por clique.
GRAF.curva = s => {
  const D = DADOS.medidas, X = t => 90 + t / 120 * 700, Y = v => 470 - (v - 20) / 65 * 430;
  for (const v of [20, 40, 60, 80]) { sv('line', { x1: 90, x2: 790, y1: Y(v), y2: Y(v), stroke: 'var(--linha)' }, s); txt(s, 78, Y(v) + 7, v, { a: 'end', c: 'var(--suave)' }); }
  for (const t of [0, 30, 60, 90, 120]) txt(s, X(t), 500, t, { a: 'middle', c: 'var(--suave)' });
  txt(s, 440, 540, 'Tempo (s)', { a: 'middle', s: 21 }); txt(s, 90, 22, 'Temperatura no centro (°C)', { s: 21 });
  D.series.forEach((se, k) => {
    const g = grupo(s, k), pts = se.temp.map((v, i) => `${X(D.tempo_s[i]).toFixed(1)} ${Y(v).toFixed(1)}`);
    sv('path', { d: 'M' + pts.join('L'), fill: 'none', stroke: se.cor, 'stroke-width': 5, 'stroke-linejoin': 'round', pathLength: 1, class: 'traca' }, g);
    txt(g, 800, Y(se.temp.at(-1)) + 7, se.nome, { s: 22, w: 650, c: se.cor });
  });
};
