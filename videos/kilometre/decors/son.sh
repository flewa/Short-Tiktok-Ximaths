#!/bin/bash
# Prépare la voix (niveau) et la musique (basse sous la voix, coupée sur le décompte, montée pendant l'appel).
cd "$(dirname "$0")/../assets/audio" || exit 1
ffmpeg -v error -y -i voix.mp3 -af "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140,volume=8.5dB,alimiter=limit=0.79:attack=3:release=60:level=false" -ar 48000 -b:a 192k voix-mix.mp3
V="0.14"
V="if(between(t,13.05,13.35),0,$V)"; V="if(between(t,28.55,29.5),0.05,$V)"; V="if(between(t,30.6,30.95),0.3,$V)"; V="if(between(t,35.2,36.9),0.06,$V)"; V="if(between(t,36.9,37.34),0,$V)"
V="if(gt(t,50.3),min(0.5,0.14+(t-50.3)*0.5),$V)"
ffmpeg -v error -y -i musique-source.mp3 -t 53.7 -af "volume='$V':eval=frame,afade=t=in:d=0.05,afade=t=out:st=53.3:d=0.4" -ar 48000 -b:a 192k musique-mix.mp3
ffmpeg -hide_banner -i voix-mix.mp3 -i musique-mix.mp3 -filter_complex "amix=2:normalize=0:duration=longest,ebur128=peak=true" -f null - 2>&1 | tail -12 | grep -E "I:|Peak"
