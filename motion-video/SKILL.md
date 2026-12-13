---
name: motion-video
description: Cria vídeos de motion design e edição feitos por código (reels, shorts, aberturas, loops), em qualquer estilo, tema, referência ou música, do roteiro ao MP4 final. Use quando pedirem um vídeo animado, uma edição com efeitos ou para recriar o estilo de um vídeo de referência.
---

# Motion video por código

Todo quadro é desenhado numa página (canvas 2D ou three.js), filmado quadro a quadro com Playwright, tratado em Python/OpenCV e montado com ffmpeg. Nada é gravado em tempo real: tudo é determinístico e pode ser refeito quadro a quadro.

O estilo vem sempre do pedido ou da referência. Não existe paleta, fonte ou "look" padrão: decida a partir do material que a pessoa deu.

## 1. Entender o pedido

Antes de escrever código, tenha claro:
- **Tema e gancho**: o que aparece no primeiro segundo para segurar quem rola o feed.
- **Formato**: proporção (padrão 1080×1920, 30 q/s), duração, se precisa de loop perfeito.
- **Referência** (vídeo, imagem, link): é o que define o estilo.
- **Música**: arquivo e trecho. Se não houver, pergunte. Se a pessoa disser "você decide", sintetize uma (numpy/scipy) ou faça sem música.
- **Regras fixas da pessoa** (encerramento do perfil, palavras proibidas, marca): procure no CLAUDE.md do projeto e na memória e respeite sempre.

Se o pedido for claro, comece sem perguntar. Se faltar algo que muda o vídeo inteiro (a música, o formato), pergunte uma vez.

## 2. Ler a referência

Rode `python scripts/watch_reference.py ref.mp4 saida/`: ele detecta cortes, extrai quadros e monta folhas de contato. Olhe todas as folhas e anote:
- ritmo (duração média dos planos, onde caem os cortes em relação à música);
- tipografia (peso, caixa, tamanho, como entra e sai);
- movimento (molas, zoom, câmera viajando, rotações, motion blur);
- transições (corte seco, whip, máscara, zoom, íris, match cut);
- textura (grão, aberração, glow, cor, pontilhado);
- estrutura narrativa (gancho → desenvolvimento → virada → fechamento).

Recrie **a lógica** da referência, nunca os personagens, logos ou artes de terceiros. Se a referência usar um mascote ou personagem de marca, troque por algo próprio.

## 3. Ler a música

`python scripts/analyze_audio.py musica.mp3` informa a duração, o BPM com a fase da batida (busca fina na grade de onsets), a energia por segundo (grave e total), o drop (maior subida de grave), os acentos e os melhores trechos para loop (`--loop N` compassos). Depois:
- escolha o trecho (por exemplo, começar um pouco antes do drop para o drop cair num momento-chave);
- monte o **plano em batidas**: uma tabela cena → início/fim em batidas → efeito → texto. Cada corte e cada chegada caem numa batida. Os momentos fortes da história caem nos momentos fortes da música;
- para loop: escolha N compassos em que o fim se parece com o início (o script mede isso) e cruze ~25 ms na emenda.

## 4. Construir a cena

Parta de `base/scene_template.html`. O contrato:
- `<canvas id="c" width="1080" height="1920">`, `window.TOTAL` em segundos e `window.renderFrame(t)`, que desenha o quadro do tempo t;
- **determinístico**: nada de `Math.random()` solto nem de relógio real. Use hash/seed;
- fontes por `@font-face` (pacotes `@fontsource/*` do npm); imagens como data URL (arquivo local "suja" o canvas);
- cenas 3D: three.js empacotado com esbuild (`npx esbuild src.js --bundle --format=iife --outfile=x.bundle.js`), desenhado no canvas 2D final para permitir camadas por cima.

Os efeitos e transições saem da referência e do pedido, nunca de um repertório fixo. Regra de variedade: **não repita a mesma transição ou efeito duas vezes seguidas**, e cada cena tem uma ideia de movimento própria.

**Aprendizado próprio.** A skill começa sem estilos nem catálogo: cada pessoa constrói o seu. Antes de começar, leia o que já existe em `aprendizado/` (estilos e técnicas aprovados em vídeos anteriores dessa pessoa) e reaproveite quando servir. Depois que a pessoa aprovar um vídeo, ou pedir para "aprender" um estilo de referência, registre em `aprendizado/` um arquivo curto com o nome do estilo ou técnica: cores, fontes, tempos e curvas de cada movimento, transições, som e, se ajudar, a cena base. Nunca registre conteúdo copiado (textos, marcas, personagens) de terceiros: só a lógica. Se a pasta da skill não puder ser gravada (no app do Claude as skills são só leitura), gere uma versão nova da skill com o arquivo em `aprendizado/` e entregue para a pessoa salvar.

**Ease é obrigatório e decidido, nunca o padrão.** Antes de animar, leia `base/easing.md` e escolha a curva de cada movimento pelo papel (entrada = ease-out forte, saída = ease-in, câmera = ease-in-out, ênfase = mola/overshoot, loop = linear), pela duração (mais curto = curva mais forte) e pela música (o movimento assenta no beat). Use uma família pequena de curvas por vídeo, anotada no topo da cena, sempre com parâmetros explícitos para poder ajustar.

Texto na tela: curto (até ~4 palavras por batida), entrando com mola e dentro da área segura do Reels (y entre ~270 e ~1500, longe da coluna de botões da direita).

## 5. Revisar antes do render completo

1. Renderize 10 a 20 quadros-chave: `PAGE=cena.html node scripts/render.js teste 0 30 95 ...`.
2. `python scripts/contact_sheet.py teste folha.jpg` e **olhe a folha**. Confira texto cortado, elementos fora do quadro, legibilidade do gancho, sobreposições, enquadramento das câmeras 3D (em vertical o campo horizontal é estreito) e se o primeiro quadro já prende.
3. Corrija e repita até a folha estar boa. Só então faça o render inteiro. Em cenas 3D pesadas, divida os quadros em dois processos paralelos.

## 6. Pós-produção

- Texturas, desfoques e cor (grão, motion blur, glow, LUT...): só se o estilo pedir, escritas para este vídeo a partir da referência. Quando uma delas for aprovada, ela vira um item em `aprendizado/`.
- `scripts/critique.py frames --cuts 0,3.1,6.2,...`: mede movimento por quadro e acusa **quadros parados** (sem mudança perceptível). Meta: zero. Se houver, adicione movimento contínuo: empurrão de câmera, partículas, respiração, tremida na batida.

## 7. Áudio e entrega

- Corte o trecho da música com fade curto; sincronize os efeitos sonoros (whoosh, impacto, ticks) com os eventos.
- `bash scripts/encode.sh frames audio.wav "Nome"` gera `Nome - Reels.mp4` (H.264 CRF 16, até 10 Mbps, AAC 48 kHz), `Nome - leve.mp4` (3,5 Mbps, para baixar no celular) e `Capa - Nome.jpg`.
- Na resposta, descreva o que acontece em cada trecho do vídeo e o que foi decidido (trecho da música, ganchos), sem recapitular os passos técnicos. Ofereça um ajuste concreto se houver limitação.

## Ajustes depois do primeiro corte

Pedidos de ajuste ("esse texto antes", "tira isso", "mais rápido") mexem só no trecho certo. Re-renderize só os quadros afetados (`render.js pasta <quadros>`), refaça a pós e a montagem e entregue uma versão nova com número (v2, v3…).
