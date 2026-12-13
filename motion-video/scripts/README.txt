Ferramentas da skill. Rode a partir da pasta do projeto do vídeo, passando o caminho do script:
  node <skill>/scripts/render.js quadros            (renderiza a cena quadro a quadro)
  python <skill>/scripts/watch_reference.py ref.mp4 saida/
  python <skill>/scripts/analyze_audio.py musica.mp3 --inicio 10 --fim 40
  python <skill>/scripts/contact_sheet.py quadros folha.jpg
  python <skill>/scripts/critique.py quadros --cuts 0,3.2,6.4
  bash <skill>/scripts/encode.sh quadros audio.wav "Nome"

Dependências: Node 18+, Python 3.10+, ffmpeg. Pacotes: ver setup.ps1 / setup.sh na raiz do repositório.
No projeto do vídeo: npm i playwright @fontsource/<fonte> (e three, se for 3D).
