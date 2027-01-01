#!/bin/bash
# $1 = pre-gain dB ; output mix_final.wav ; prints I, TP
ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 1 -i mix_raw.f32 -af "volume=${1}dB,alimiter=limit=${LIM:-0.68}:attack=5:release=120:level=disabled" -ar 48000 mix_final.wav
ffmpeg -nostdin -hide_banner -nostats -i mix_final.wav -af ebur128=peak=true -f null - 2>&1 | awk '/Summary:/{s=1} s' | grep -E "I:|Peak:|LRA:"
