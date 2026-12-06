set -e
M=/home/user/video-editing-workspace/projects/ora-grandma-belly/fix/mom_take1.mp4
# loudness of mom line vs kid line
ffmpeg -nostdin -loglevel error -y -ss 0.7 -t 2.0 -i $M -ac 2 -ar 48000 mom.wav
# build: edit audio with 3 windows muted, plus mom audio at each window
W="16.0 39.33 61.7"
vol="volume=enable='between(t,16.0,18.0)+between(t,39.33,41.33)+between(t,61.7,63.7)':volume=0"
ffmpeg -nostdin -loglevel error -y -i edit_audio.wav -i mom.wav -filter_complex "[0:a]$vol[a0];[1:a]loudnorm=I=-16:TP=-1.5,volume=4dB,alimiter=limit=0.95,afade=t=in:d=0.03,afade=t=out:st=1.95:d=0.05,asplit=3[m1][m2][m3];[m1]adelay=16000|16000[d1];[m2]adelay=39330|39330[d2];[m3]adelay=61700|61700[d3];[a0][d1][d2][d3]amix=inputs=4:normalize=0[out]" -map "[out]" -c:a pcm_s16le -ar 48000 final_audio.wav
echo audio ok
