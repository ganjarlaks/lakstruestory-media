#!/bin/bash
cd /home/claude/work_janet2
L=janet_long_v5_1080p.mp4
echo LONG ebur128; ffmpeg -nostdin -hide_banner -i $L -af ebur128=peak=true -f null - 2>&1 | tail -n 14
echo LONG loudnorm; ffmpeg -nostdin -hide_banner -i $L -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=summary -f null - 2>&1 | tail -n 12
echo LONG blackdetect; ffmpeg -nostdin -hide_banner -i $L -vf blackdetect=d=0.1:pic_th=0.98 -an -f null - 2>&1 | grep blackdetect
for n in A B C D; do f=sk/sh/janet_SHORT_${n}_v4_1080x1920.mp4; echo SHORT $n; ffmpeg -nostdin -hide_banner -i $f -af ebur128=peak=true -f null - 2>&1 | tail -n 12 | grep -E "I:|Peak:"; ffmpeg -nostdin -hide_banner -i $f -af loudnorm=I=-16:TP=-2:LRA=11:print_format=summary -f null - 2>&1 | grep -E "Input (Integrated|True)"; ffmpeg -nostdin -hide_banner -i $f -vf blackdetect=d=0.1:pic_th=0.98 -an -f null - 2>&1 | grep blackdetect; done
