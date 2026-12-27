# map-story

Sheeko 3D ah oo khariidadaha ku saabsan (2 daqiiqo, 2160x3840, 30 fps): su'aal fur, ka jawaab, mid kale fur.

    pip install numpy scipy soundfile sherpa-onnx
    ./build.sh            # output/map_story_4k.mp4 (render-ku waa CPU, waqti ayuu qaataa)

Waxaa sidoo kale loo baahan yahay `ffmpeg`, Node + `playwright` (Chromium), iyo labadan model oo `models/` ku jira
(k2-fsa/sherpa-onnx releases): `kokoro-multi-lang-v1_0` (codka) iyo `sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` (waqtiga erayada).

- `script.txt`: sheekada. Qaabku waa `ID|aamusnaan ka dib|qoraal`.
- `main.js`: goobaha, shots-ka iyo captions-ka. Shot kastaa wuxuu ku xiran yahay eray (`shot('L5',0,...)`); haddii sheekada la beddelo, tirooyinkaas hubi.
- `lib.js`: dadka, wejiyada iyo sawirka khariidadaha. `serve.js`: `sheet` (sawirro tijaabo) iyo `render`.
- `audio.py`: muusigga iyo sound effects-ka, dhammaantood code ayaa sameeya.
- `geo.json`: Natural Earth (public domain).
