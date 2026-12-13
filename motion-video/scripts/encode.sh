#!/usr/bin/env bash
# uso: bash encode.sh <pasta_quadros> <audio.wav ou -> "Nome" [quadro_da_capa]
set -e; F="$1"; A="$2"; N="$3"; C="${4:-0}"
if [ "$A" = "-" ]; then AIN=""; else AIN="-i $A"; fi
ffmpeg -y -loglevel error -framerate 30 -i "$F/f_%04d.jpg" $AIN -c:v libx264 -preset veryfast -crf 16 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$N - Reels.mp4"
ffmpeg -y -loglevel error -i "$N - Reels.mp4" -c:v libx264 -preset veryfast -b:v 3.5M -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$N - leve.mp4"
cp "$F/f_$(printf %04d $C).jpg" "Capa - $N.jpg"; ls -la "$N - Reels.mp4" "$N - leve.mp4" "Capa - $N.jpg"
