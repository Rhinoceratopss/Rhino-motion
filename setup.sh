#!/usr/bin/env bash
# Rhino Motion - instalação no macOS / Linux.  Uso: bash setup.sh
set -e
tem(){ command -v "$1" >/dev/null 2>&1; }
falta=()
tem node    || falta+=(node)
tem python3 || falta+=(python3)
tem ffmpeg  || falta+=(ffmpeg)
if [ ${#falta[@]} -gt 0 ]; then
  if tem brew; then brew install ${falta[@]/python3/python}
  elif tem apt-get; then sudo apt-get update && sudo apt-get install -y ${falta[@]/node/nodejs npm} python3-pip
  else echo "Instale: ${falta[*]} e rode de novo."; exit 1; fi
fi
python3 -m pip install --user opencv-python numpy scipy librosa soundfile || python3 -m pip install --break-system-packages opencv-python numpy scipy librosa soundfile
npx -y playwright install chromium
for dest in "$HOME/.claude/skills" $( [ -d "$HOME/.agents/skills" ] && echo "$HOME/.agents/skills" ); do
  mkdir -p "$dest" && cp -R "$(dirname "$0")/motion-video" "$dest/" && echo "Skill copiada para $dest/motion-video"
done
echo; echo "Pronto. Abra um chat novo no Claude Code e peça um vídeo."
node --version; python3 --version; ffmpeg -version | head -1
