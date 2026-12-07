#!/bin/sh
# Builds the YouTube banner and the landscape intro video from src/slides.html and the site's game video.
# Run from docs/marketing/youtube: sh src/make.sh
set -e
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
P=$(mktemp -d)
mkdir -p out
shot() { "$C" --headless=new --user-data-dir="$P" --disable-gpu --hide-scrollbars --allow-file-access-from-files \
  --force-device-scale-factor=1 --window-size="$2" --virtual-time-budget=3000 \
  --screenshot="$PWD/out/$1.png" "file://$PWD/src/slides.html?s=$1" 2>/dev/null; }
for s in s1 s2 s3a s3b s3c s4 s5 s6; do shot $s 1920,1080; done
shot b 2048,1152 && mv out/b.png out/banner.png
rm -rf "$P"

V=../../../site/video/en.mp4
R=50
# The site's game video: a duel from the first word to the last, 0-24.5 s (its end card starts after that).
ffmpeg -v error -y \
 -loop 1 -t 4.5 -i out/s1.png -loop 1 -t 6.5 -i out/s2.png \
 -loop 1 -t 8.3 -i out/s3a.png -loop 1 -t 8 -i out/s3b.png -loop 1 -t 8.2 -i out/s3c.png \
 -loop 1 -t 6 -i out/s4.png -loop 1 -t 7 -i out/s5.png -loop 1 -t 6 -i out/s6.png \
 -t 24.5 -i $V \
 -f lavfi -i "color=black:s=430x932:d=24.5,format=gray,geq=lum='if(gte(X,$R)*lte(X,W-1-$R)+gte(Y,$R)*lte(Y,H-1-$R)+lte(hypot(min(X,W-1-X)-$R,min(Y,H-1-Y)-$R),$R),255,0)'" \
 -f lavfi -t 51.5 -i anullsrc=channel_layout=stereo:sample_rate=48000 \
 -filter_complex "\
[0]fps=30,format=yuv420p,settb=1/30[a0];[1]fps=30,format=yuv420p,settb=1/30[a1];\
[2][3][4]concat=n=3:v=1:a=0,fps=30,format=rgba[base];\
[8:v]scale=430:932,fps=30,format=rgba[vid];[9]fps=30,format=gray[m];[vid][m]alphamerge[vm];\
[base][vm]overlay=1298:74:shortest=1,format=yuv420p,settb=1/30[a2];\
[5]fps=30,format=yuv420p,settb=1/30[a3];[6]fps=30,format=yuv420p,settb=1/30[a4];[7]fps=30,format=yuv420p,settb=1/30[a5];\
[a0][a1]xfade=transition=fade:duration=0.6:offset=3.9[x1];\
[x1][a2]xfade=transition=fade:duration=0.6:offset=9.8[x2];\
[x2][a3]xfade=transition=fade:duration=0.6:offset=33.7[x3];\
[x3][a4]xfade=transition=fade:duration=0.6:offset=39.1[x4];\
[x4][a5]xfade=transition=fade:duration=0.6:offset=45.5,format=yuv420p[v]" \
 -map "[v]" -map 10:a -c:v libx264 -profile:v high -crf 18 -preset slow -r 30 -c:a aac -b:a 128k -shortest \
 -movflags +faststart out/wordbelow-intro-en.mp4
ffmpeg -v error -y -ss 1.5 -i out/wordbelow-intro-en.mp4 -frames:v 1 -q:v 2 out/thumbnail.jpg
