# in-this-town

Sheeko cabsi/suspense ah oo 3D ah (qaabka TikTok "In this town..."), 2 daqiiqo, 2160x3840, 60 fps: **The Count, Part 1**.

    pip install numpy scipy soundfile sherpa-onnx pillow
    ./build.sh            # output/in_this_town_4k.mp4 + output/cover.png   (FPS=30 waa kala bar waqtiga)

Waxaa sidoo kale loo baahan yahay `ffmpeg`, Node + `playwright` (Chromium), iyo labadan model oo `models/` ku jira
(k2-fsa/sherpa-onnx releases): `kokoro-multi-lang-v1_0` (codka) iyo `sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` (waqtiga erayada).

## Qaacidada sheekada

1. **0–10 s: qaanuun + ciqaab + "aniga ayay igu dhacaysaa."** "In this town, you count your family every night... The number on our door says four. Tonight, I counted five."
2. Qofafka (hal eray qofkiiba), kaddib shaki: "One of us was never born."
3. Tusaale hore oo muujinaya khatarta (deriska).
4. Countdown shaashadda ku yaal, iyo tijaabo kasta oo su'aal cusub furta.
5. Rogaal: qofka sheekaynaya ayaa eedaysane noqda. Kaddib rogaal labaad.
6. Hal sadar oo dhammaad ah oo Part 2 u furan.

## Faylasha

- `script.txt`: sheekada. Qaabku waa `ID|aamusnaan ka dib|qoraal`.
- `main.js`: shots-ka, kaamirada, captions-ka, countdown-ka iyo cover-ka. Shot kastaa wuxuu ku xiran yahay eray (`shot('L5',0,...)`); haddii sheekada la beddelo, tirooyinkaas hubi.
- `sets.js`: guriga, waddada iyo qofafka. `kit.js`: texture-yada, wejiyada iyo jirka.
- `tts.py` + `lex_add.txt`: Kokoro si aamusnaan ah ayuu u boodaa erayada uusan aqoon. `check()` ayaa shaqada joojisa oo ku tusaysa; ereyga ku dar `lex_add.txt`.
- `voice.py`: codka sheekada, oo ku eg tusaalaha @larpniverse (cod "Adam" ah, 1.36x, qiyaastii 176 Hz). `PITCH=1.3` wuu dejiyaa, `PITCH=1.45` wuu kor u qaadaa; sawirka dib looma render-gareeyo. `swap.py` waqtiga erayada.
- `audio.py`: muusigga iyo sound effects-ka, dhammaantood code ayaa sameeya.
- `serve.js`: `sheet DIR k/n fracs [shots]` (sawirro tijaabo), `render`, `cover`. `render.sh`: qaybo la sii wadi karo.
