# Ease: como decidir a curva de cada movimento

O ease é o que dá peso e intenção ao movimento. Ease errado, ou o mesmo ease em tudo, é a causa mais comum de vídeo "robótico" ou com cara de IA. Antes de animar qualquer coisa, decida a curva por estes critérios, nesta ordem.

## 1. Pelo papel do movimento

| papel | curva | por quê |
|---|---|---|
| algo **entrando** em cena | ease-out forte (chega rápido, freia no fim) | o olho pega o objeto já em movimento e ele assenta |
| algo **saindo** | ease-in (começa devagar, acelera para fora) | sai com intenção, sem ficar "boiando" no quadro |
| **câmera** ou objeto que vai de um ponto a outro dentro da cena | ease-in-out (suave nas duas pontas) | sem tranco ao começar nem ao parar |
| **impacto / ênfase** (texto batendo, logo, número) | overshoot ou mola (passa do ponto e volta) | dá peso; usar com moderação, 1 ou 2 por cena |
| **loop, deriva lenta, rotação contínua** | linear | qualquer freada vira um "soluço" visível no loop |
| **whip / transição rápida** | ease-in-out muito forte (quase tudo no meio) + motion blur | o meio vira borrão e as pontas ficam nítidas |

## 2. Pela duração

Quanto mais curto o movimento, mais forte a curva.
- 4 a 8 quadros (30 fps): expo ou quint. Um ease suave aqui parece mole.
- 10 a 20 quadros: cubic ou quart.
- 1 s ou mais: sine ou cubic. Um ease muito forte num movimento longo parece que parou no meio.

## 3. Pelo ritmo da música

O ponto em que o movimento **assenta** (fim do ease-out, pico da mola) cai no beat, não o início dele. Comece o movimento `duração × ~0,7` antes do beat. Cortes caem no beat; entradas assentam no beat.

## 4. Pela referência, quando houver

Dá para medir o ease de um vídeo: acompanhe a posição (ou escala) de um objeto quadro a quadro (OpenCV template matching ou marcando à mão em 8 a 15 quadros), normalize tempo e distância de 0 a 1 e compare com as curvas abaixo. Escolha a mais próxima ou ajuste um bezier. Assim se copia o *jeito* do movimento, não só o visual.

## 5. Consistência

Escolha uma família pequena por vídeo e repita:
- uma curva de **entrada** (ex.: `outExpo`);
- uma de **câmera** (ex.: `inOutCubic`);
- uma **mola** para ênfase;
- linear só para loops e derivas.

Cada elemento com um ease diferente fica bagunçado. Anote a família escolhida no topo do arquivo da cena.

## 6. Escrever com parâmetros explícitos

Toda curva com números, para dar para ajustar quando pedirem "está mole" (curva mais forte, duração menor) ou "está duro" (curva mais suave, ou mola com mais amortecimento).

```js
// curvas básicas: t de 0 a 1 → progresso de 0 a 1
const E = {
  linear: t => t,
  outCubic: t => 1 - Math.pow(1 - t, 3),
  outQuint: t => 1 - Math.pow(1 - t, 5),
  outExpo: t => t >= 1 ? 1 : 1 - Math.pow(2, -10 * t),
  inCubic: t => t * t * t,
  inExpo: t => t <= 0 ? 0 : Math.pow(2, 10 * t - 10),
  inOutSine: t => -(Math.cos(Math.PI * t) - 1) / 2,
  inOutCubic: t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
  inOutExpo: t => t <= 0 ? 0 : t >= 1 ? 1 : t < .5 ? Math.pow(2, 20 * t - 10) / 2 : (2 - Math.pow(2, -20 * t + 10)) / 2,
  outBack: (t, s = 1.70158) => 1 + (s + 1) * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2),   // s = quanto passa do ponto
};

// bezier como no CSS / After Effects: cubicBezier(x1, y1, x2, y2)(t)
function cubicBezier(x1, y1, x2, y2) {
  const bx = u => 3 * x1 * u * (1 - u) ** 2 + 3 * x2 * u * u * (1 - u) + u ** 3;
  const by = u => 3 * y1 * u * (1 - u) ** 2 + 3 * y2 * u * u * (1 - u) + u ** 3;
  return t => { let lo = 0, hi = 1, u = t; for (let i = 0; i < 30; i++) { u = (lo + hi) / 2; bx(u) < t ? lo = u : hi = u; } return by(u); };
}
// ex.: entrada "editorial" forte: cubicBezier(0.16, 1, 0.3, 1)

// mola amortecida (fechada, determinística): tempo em segundos desde o início
// k = rigidez (mais alto = mais rápido), z = amortecimento (0.3 quica muito, 0.6 quica pouco, 1 não quica)
function spring(t, k = 170, z = 0.45) {
  if (t <= 0) return 0;
  const w = Math.sqrt(k), wd = w * Math.sqrt(Math.max(1e-6, 1 - z * z));
  return 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + (z * w / wd) * Math.sin(wd * t));
}

// uso: valor entre a e b com a curva escolhida
const lerp = (a, b, p) => a + (b - a) * p;
const prog = (t, t0, dur, ease) => ease(Math.min(1, Math.max(0, (t - t0) / dur)));
// x = lerp(-400, 0, prog(t, 1.2, 0.35, E.outExpo));
```

## Ajustes rápidos

- "Está mole / lento": troque cubic → quint/expo ou corte a duração em ~30 %.
- "Está duro / seco": troque expo → cubic, ou use mola com `z` 0,6–0,8.
- "Quica demais": suba `z` da mola ou baixe `s` do `outBack`.
- "Parece que trava no fim": a curva é forte demais para a duração; suavize ou encurte.
- Movimentos rápidos ficam melhores com motion blur por subquadros (ver `effects.md`); o blur esconde a curva no meio e mostra as pontas.
