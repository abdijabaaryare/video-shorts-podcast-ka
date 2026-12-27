# video-shorts-podcast-ka

Captions English ah oo animation leh, loogu talagalay podcast shorts (1080x1920, 30 fps).

## Sida loo isticmaalo

Waxaad u baahan tahay `ffmpeg`, Python 3 iyo font-ka Inter Display Bold
(`/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf`; jidka waxaa laga beddelaa `cap.py`).

    pip install -r requirements.txt
    ./build.sh input.mp4

Natiijadu waxay ku soo baxaysaa `output/podcast_short_captions.mp4`.

## Faylasha

- `phrases.txt`: captions-ka. Qaabku waa `kor|ERAYGA WEYN|hoos`. `-eray` waa la qariyaa; `hore=cusub` waa la saxaa.
- `asr/words.json`: eray kasta iyo waqtigiisa.
- `asr/transcribe.py`: hadalka ayuu qoraal u beddelaa. Waxaa laga dhex ordaa `asr/`, wuxuuna u baahan yahay
  `a16.wav` iyo model-ka `sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` (k2-fsa/sherpa-onnx, release `asr-models`).
- `prep.py`: captions-ka iyo waqtiga ayuu isku xiraa, aamusnaantana wuu gooyaa (`plan.json`).
- `cap.py`: captions-ka ayuu sawiraa. `audio.py`: sound effects.

Video cusub: samee `words.json` cusub, dib u qor `phrases.txt`, `prep.py`-na ka beddel `end` (halka video-gu ku dhammaado).

Videos-ka repo-ga kuma jiraan.

## map-story

Video 3D ah oo khariidadaha ku saabsan. Eeg `map-story/README.md`.
