# Grocery store rage (3D, angry narrator)

A 75.8 s first-person rant, rendered in the low-poly 3D "mannequin" style of the reference, with one-word pop captions. Profanity is spoken uncensored in the audio and censored in the captions (F*CKING, SH*T…). There is no music, only the voice and a few sound effects.

- Story: the narrator goes in for milk and comes home with forty candles, a box of cereal and a free-sample sausage, but no milk.
- Voice: Kokoro `am_fenrir`, synthesised phrase by phrase. Pitch, EQ, compression and saturation are raised by intensity tier (loud / scream / max). The self-checkout line uses `af_sky` through a robot filter.
- Render: three.js in headless Chromium (`render/scene.js`, `render/capture.js`). Word timings come from `render/make_vo.py`.
- The MP4 is git-ignored; rebuild it with `make_vo.py`, then `capture.js`, then `mix.py`, then mux.
