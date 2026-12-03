# IMD PICKS — Beyond the Odds

## Deliverables

| File | Runtime | Picture | Sound |
| --- | ---: | --- | --- |
| `artifacts/video.mp4` | 73.600 s | 1920 × 1080, 30 fps, H.264, yuv420p | AAC, 48 kHz stereo |
| `promo/vertical-30s.mp4` | 30.014 s | 1080 × 1920, 30 fps, H.264, yuv420p | AAC, 48 kHz stereo |
| `promo/teaser-15s.mp4` | 15.014 s | 1080 × 1920, 30 fps, H.264, yuv420p | AAC, 48 kHz stereo |
| `promo/thumbnail.jpg` | — | 1920 × 1080 JPEG | — |
| `promo/subtitles.srt` | main film | English SRT | — |
| `promo/vertical-30s.srt` | 30 s cut | English SRT | — |
| `promo/teaser-15s.srt` | 15 s teaser | English SRT | — |

The score is an original generated instrumental, mixed under English sports-commentator-style narration and stadium effects. The main and social cuts have separate voice performances. Audio was encoded as AAC at 192 kb/s in the main film and 96 kb/s in the social cuts, with loudness normalization. All MP4s have their moov atom at the front for progressive browser playback. Subtitles are sidecar files; they are not burned into the image.

## What is shown

The first nine seconds of the main film feature six original generated sports shots: octagon fighting, ice hockey, women's beach volleyball, football, tennis, and American football. The IMD Swarm animation follows. The website section uses genuine browser captures of [imdpicks.com](https://imdpicks.com/): the landing page, actual wallet modal, event browser, and a selected event with the site's current pricing and request controls. The price cards match the site: 1–4 events cost 1 IMD, 5–9 cost 1.5 IMD, and 10–14 cost 2 IMD; Ethereum gas is additional.

The report sequence is an **editorial visualization of a genuine archived IMD PICKS research file**, explicitly labeled as an archived example. It is not presented as a screenshot of the report interface or a current betting opportunity. The Pittsburgh at St. Louis excerpt preserves the source's full-game St. Louis moneyline, 60% estimated probability, **MODERATE** confidence, **MODERATE–HIGH** overall risk, alternative markets, recent form, counter-evidence, and source references. It does not claim a result or a winning record.

## Source and verification trail

- [Website captures](sources/site/) were rendered from the actual live page on 3 December 2026 and saved as high-quality JPEGs for delivery. The supplied [favicon](sources/site/favicon.svg) provides the logo mark used in the title graphics; no league or team marks appear in the generated action footage.
- The archived report manifest is [real-report.json](sources/report/real-report.json), from [`ipfs://bafybeidvntoovz36fkyioog537g2y2iq46sbeg76elob4peem2undkczze/result.json`](https://ipfs.filebase.io/ipfs/bafybeidvntoovz36fkyioog537g2y2iq46sbeg76elob4peem2undkczze/result.json). Its SHA-256 is `6cda11cf34ee34df8bdc85bdc6f710c060108e5c3be89f2dfdccd1ab19965360`, and its Keccak-256 matches the on-chain result hash `0x35852fdcedb503a090e5cef4cfdeca3106695ccbbacec9f8375d490f71dc013a` for request `0x4aaf9c9d63e82eff53e0533754094f72645a321250575c67420c68caaee61f5b` at block 26545470.
- The linked [research text](sources/report/real-report.md) and [structured report](sources/report/real-report-data.json) have SHA-256 hashes `cdaaa8d0a3adf695f53b2b49e9b8e073fcbef4f7b835639fc0dfa95266182b48` and `5cdb006ce3e0d28e3bade7bf45e7a683f548a0a4ca53d904b2880a068bcf31b8`, matching their [published text](https://api.imd.fun/artifacts/cdaaa8d0a3adf695f53b2b49e9b8e073fcbef4f7b835639fc0dfa95266182b48) and [JSON](https://api.imd.fun/artifacts/5cdb006ce3e0d28e3bade7bf45e7a683f548a0a4ca53d904b2880a068bcf31b8) artifact URLs.
- Original sports footage was generated with `bytedance/seedance-1-lite` for this production. The instrumental was generated with `minimax/music-2.6`, narration with `minimax/speech-02-hd`, and stadium effects with `stability-ai/stable-audio-2.5`. Production IDs are recorded in [the asset manifest](production/asset-manifest.json). No broadcast clip, athlete likeness, testimonial, or performance claim was intentionally used.
- The graphic generators and edit lists are in [production](production/). They document the composition and timing. Their intermediate video and audio takes were kept in temporary scratch storage during production; they are not part of this delivery.

## Limitations

The available browser session had no connected payer wallet. The film shows the real wallet selection dialog, event selection, request control, and a verified public archived report, but it does **not** show a successful wallet connection, payment confirmation, or a completed private report inside the live site. A fully continuous wallet-to-report screen recording would require access to a genuine paid session or footage supplied by its owner. The site currently asks users to select events; the Swarm chooses markets and can decline to recommend a pick. The narration follows that behavior rather than asserting that the site chooses sports for the user.

## Checks

`ffprobe` confirmed H.264/yuv420p video, AAC stereo audio, frame size, and duration for all three cuts. Representative frames from every scene, the portrait crop, thumbnail, and the corrected report claim were inspected. SRT cue order and bounds were checked against each runtime. The branded end card includes “Predictions are informational. Results are not guaranteed. Bet responsibly.”
