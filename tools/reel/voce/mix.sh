#!/bin/sh
# Mix finale del Reel narrativo con voce: $1 video muto, $2 musica, $3 voce, $4 durata, $5 uscita
ffmpeg -loglevel error -y -i "$1" -i "$2" -i "$3" -filter_complex "[1:a]volume=0.22,equalizer=f=1800:t=q:w=1.2:g=-5,aresample=48000[m];[2:a]aresample=48000,asplit=2[v1][v2];[m][v1]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=500[md];[md][v2]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t "$4" -movflags +faststart "$5"
