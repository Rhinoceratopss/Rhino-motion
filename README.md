# Rhino Motion

**Uma skill para o Claude criar vídeos de motion design e edição sozinho, sem programa de edição**: reels, shorts, aberturas, loops, vinhetas, explicativos animados. Você descreve o vídeo (ou manda uma referência e uma música) e o Claude cria a animação, faz a pós-produção e entrega o MP4 pronto para postar.

Nada de After Effects, timeline ou keyframe arrastado à mão: tudo é preciso, repetível e ajustável por conversa ("deixa essa entrada mais rápida", "o texto aparece antes da batida").

---

## Sumário

1. [O que ela faz](#o-que-ela-faz)
2. [Onde usar: app do Claude ou Claude Code](#onde-usar-app-do-claude-ou-claude-code)
3. [Instalação](#instalação)
4. [Fazendo o primeiro vídeo](#fazendo-o-primeiro-vídeo)
5. [Pedindo ajustes](#pedindo-ajustes)
6. [A jornada do zero: o aprendizado](#a-jornada-do-zero-o-aprendizado)
7. [Ease: o que dá vida ao movimento](#ease-o-que-dá-vida-ao-movimento)
8. [Estrutura do repositório](#estrutura-do-repositório)
9. [Dúvidas comuns](#dúvidas-comuns)

---

## O que ela faz

- **Qualquer estilo, tema ou referência.** A skill não vem com paleta, fonte ou "look" pronto. O estilo sai do seu pedido ou do vídeo de referência que você mandar.
- **Entende vídeos de referência.** Analisa ritmo, tipografia, movimento, transições e textura para recriar a *lógica* do estilo (nunca copia personagens, marcas ou textos de terceiros).
- **Sincroniza com a música.** Encontra as batidas, o drop e os trechos que fecham loop, e coloca cortes e impactos no tempo certo.
- **Animação com ease de verdade.** Cada movimento tem a curva certa para o que ele faz, para a duração e para a música.
- **2D e 3D.** Tipografia, gráficos, interfaces, objetos, câmeras e cenas 3D.
- **Pós-produção.** Texturas, desfoques e cor, criados para cada vídeo a partir do estilo que você pedir.
- **Revisão antes de entregar.** O Claude confere enquadramento, legibilidade e trechos sem movimento antes do vídeo final.
- **Entrega pronta.** MP4 em alta, versão leve para o celular e capa, no formato do Instagram (1080×1920) ou no que você pedir.
- **Aprende com você.** Começa do zero e vai guardando os estilos e técnicas que você aprova (veja [a jornada do zero](#a-jornada-do-zero-o-aprendizado)).

---

## Onde usar: app do Claude ou Claude Code

A skill funciona nos dois. A diferença é **onde o vídeo é renderizado** e, por isso, **o que precisa estar instalado**.

| | App do Claude (claude.ai, desktop, celular) | Claude Code (no seu computador) |
|---|---|---|
| Onde renderiza | Num ambiente na nuvem do Claude | No seu PC |
| Precisa instalar programas? | **Não.** O Claude prepara tudo sozinho em cada conversa | **Sim**, uma vez: o `setup` instala tudo |
| Velocidade | Boa para vídeos curtos | Depende do seu PC; geralmente mais rápido |
| Seus arquivos | Você anexa a música/referência no chat | Ele lê direto das pastas do seu PC |
| Aprendizado (`aprendizado/`) | A skill é só leitura: o Claude te entrega uma versão nova da skill para salvar | Gravado direto na pasta da skill |

> Os requisitos listados na instalação valem **só para o Claude Code (uso local)**. No app do Claude não é preciso instalar nada.

---

## Instalação

### Opção A: app do Claude (sem instalar nada)

1. Baixe o arquivo [`dist/motion-video.skill`](dist/motion-video.skill).
2. No Claude, abra a parte de **Skills** nas configurações e envie o arquivo.
3. Pronto. Em qualquer conversa, peça um vídeo.

> As skills precisam estar habilitadas na sua conta. Em contas de organização, isso pode depender do administrador.

### Opção B: Claude Code no Windows

1. Baixe o repositório: botão verde **Code → Download ZIP** (e extraia), ou:
   ```
   git clone https://github.com/Rhinoceratopss/Rhino-motion.git
   ```
2. Dentro da pasta, rode o `setup.ps1`: clique com o botão direito → **Executar com o PowerShell**. Ou, no terminal:
   ```
   powershell -ExecutionPolicy Bypass -File setup.ps1
   ```
   Ele instala o que faltar no seu PC e copia a skill para `%USERPROFILE%\.claude\skills\motion-video`.
3. Abra um chat novo no Claude Code e peça um vídeo.

### Opção C: Claude Code no macOS / Linux

```
git clone https://github.com/Rhinoceratopss/Rhino-motion.git
cd Rhino-motion
bash setup.sh
```
Instala o que faltar e copia a skill para `~/.claude/skills/motion-video`.

### Instalação manual

Precisa de **Node.js 18+**, **Python 3.10+** e **ffmpeg** instalados. Depois copie a pasta `motion-video` para `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`) e, no primeiro vídeo, o Claude instala o resto. O `SKILL.md` precisa ficar em `skills/motion-video/SKILL.md`, sem pasta repetida no meio.

---

## Fazendo o primeiro vídeo

Não existe comando especial: peça em linguagem normal. A skill entra sozinha quando o pedido é de vídeo animado. Para garantir, comece com "use a skill motion-video".

Exemplos:

- *"Faz um reel de 20 segundos sobre café, estilo editorial minimalista, com essa música"* (anexe a música)
- *"Recria o estilo de animação desse vídeo, com outro texto"* (anexe a referência)
- *"Uma abertura de 8 segundos para o meu canal, com o logo entrando com mola"*
- *"Um loop perfeito com essa batida"*
- *"Um explicativo animado de 30 segundos sobre como funciona um motor, em 16:9"*

Quanto mais claro o gancho, o formato e o estilo, menos idas e vindas. Se faltar algo que muda o vídeo inteiro (a música, o formato), o Claude pergunta uma vez. Se você disser "você decide", ele decide e explica o que escolheu.

**Regras fixas suas** (um encerramento que aparece em todos os vídeos, palavras que não podem aparecer, sua marca): escreva num `CLAUDE.md` na pasta do projeto, ou diga ao Claude para lembrar. A skill sempre procura essas regras antes de começar.

---

## Pedindo ajustes

Peça como você sente, sem termo técnico:

- "esse texto tem que aparecer antes"
- "a entrada está mole" / "está dura" / "está quicando demais"
- "corta a música do começo e começa no drop"
- "tira esse efeito"
- "a câmera tem que mostrar os dois ao mesmo tempo"

Ajustes mexem só no trecho certo, e cada rodada vira uma versão numerada (v2, v3…).

---

## A jornada do zero: o aprendizado

A skill **não vem com estilos prontos nem catálogo de efeitos**. Cada pessoa constrói o próprio repertório na pasta `motion-video/aprendizado/`:

1. Você aprova um vídeo, ou pede: *"aprende esse estilo"* (com uma referência).
2. O Claude registra em `aprendizado/` o estilo ou a técnica: cores, fontes, tempos, curvas de movimento, transições, câmera e som.
3. Nos próximos vídeos, ele lê essa pasta primeiro e reaproveita o que servir.

Só a **lógica** é guardada, nunca textos, marcas ou personagens de terceiros.

> No Claude Code, o arquivo é gravado direto na pasta da skill. No app do Claude, as skills são só leitura: o Claude te entrega uma versão atualizada da skill para salvar por cima da anterior.

---

## Ease: o que dá vida ao movimento

O ease (a curva de aceleração de cada movimento) é o que separa uma animação viva de uma robótica. A skill trata isso como regra, não como detalhe. Resumo:

| Papel do movimento | Curva |
|---|---|
| Algo entrando | ease-out forte: chega rápido e freia |
| Algo saindo | ease-in: acelera para fora |
| Câmera / ponto a ponto | ease-in-out: suave nas duas pontas |
| Impacto / ênfase | mola ou overshoot, com moderação |
| Loop / deriva | linear |

- Quanto **mais curto** o movimento, **mais forte** a curva.
- O movimento **assenta na batida**, não começa nela.
- Poucas curvas por vídeo, sempre as mesmas.
- Com referência, o ease do vídeo original pode ser medido e reproduzido.

---

## Estrutura do repositório

```
Rhino-motion/
├── README.md                 este arquivo
├── setup.ps1                 instalação no Windows (Claude Code)
├── setup.sh                  instalação no macOS / Linux (Claude Code)
├── dist/
│   └── motion-video.skill    pacote pronto para enviar no app do Claude
└── motion-video/             a skill (é esta pasta que vai para a pasta de skills)
```

---

## Dúvidas comuns

**Preciso saber programar?**
Não. Você conversa e o Claude faz o resto.

**Quanto tempo leva um vídeo?**
De alguns minutos a uns 20, dependendo da duração, do 3D e da máquina.

**Posso usar a música que eu quiser?**
Tecnicamente sim; os direitos de uso são responsabilidade de quem publica. Sem música, o Claude pode sintetizar uma trilha ou efeitos sonoros.

**Funciona com voz/narração?**
A skill foca em motion e edição. Dá para sincronizar a animação com uma narração que você mandar.

**A skill não apareceu no Claude Code.**
Confira se o caminho é `skills/motion-video/SKILL.md` (sem pasta repetida) e abra um chat novo. Pergunte "quais skills você tem?" para conferir.

**Atualizei a skill e nada mudou.**
Conversas abertas continuam com a versão antiga. Abra uma conversa nova.

---

Feito por [@rhinoceratopss](https://instagram.com/rhinoceratopss).
