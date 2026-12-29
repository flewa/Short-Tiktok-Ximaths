#!/bin/bash
# Prépare la voix (niveau) et la musique (s'efface sous la voix, silences sur la panne, le décompte et la révélation).
cd "$(dirname "$0")/../assets/audio" || exit 1
ffmpeg -v error -y -i voix.mp3 -af "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140,volume=11dB,alimiter=limit=0.79:attack=3:release=60:level=false" -ar 48000 -b:a 192k voix-mix.mp3
V="0.2"
V="if(between(t,5.24,6.2),0.045,$V)"; V="if(between(t,20.0,22.2),0.09,$V)"; V="if(between(t,26.75,27.33),0,$V)"
V="if(between(t,27.33,27.6),0.4,$V)"; V="if(gt(t,45.5),min(0.7,0.2+(t-45.5)*0.6),$V)"; V="if(gt(t,48.2),0,$V)"
ffmpeg -v error -y -i musique-source.mp3 -t 48.9 -af "volume='$V':eval=frame,afade=t=in:d=0.05" -ar 48000 -b:a 192k musique-mix.mp3
ffmpeg -hide_banner -i voix-mix.mp3 -i musique-mix.mp3 -filter_complex "amix=2:normalize=0:duration=longest,ebur128=peak=true" -f null - 2>&1 | tail -12 | grep -E "I:|Peak"
