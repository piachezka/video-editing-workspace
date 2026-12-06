# ORA "THE SLIDESHOW" — Song Instructions

All 54 Kling clips are SOUND OFF. Audio = 1 Suno song (whole ad) + 2 separate voice lines (clip 14 + clip 49) layered in the edit.

---

## STEP 1 — SUNO: Style of Music (copy)

```
Upbeat pop R&B, 136 BPM, 4/4, steady driving beat that never drops out, punchy drums, strong low-end kick, engaging and catchy, confident female rap-singing storytelling, warm Southern Black American woman early 40s, fast rhythmic flow about one word per beat right on the beat, clear diction, she voices other characters with small tone shifts, no slow moments, no breakdowns, energy builds section by section, ends at peak energy with no fade out
```

Exclude styles: `slow, ballad, breakdown, fade out, half-time, choir, male vocal`

Energy map (same 136 BPM beat throughout, only intensity changes) is written into the lyric section tags below.

Settings: latest Suno model · Custom mode · Title: `The Slideshow` · Target length ~3:10 (if it ends early, use Extend from the last section).

Generate 4+ takes. Pick the one with the clearest words and steady 136 BPM. Words must be understandable — this is the ad VO.

---

## STEP 2 — SUNO: Lyrics (copy)

```
[Intro: lighter drums, kick low in the mix, full tempo]
Fifteen years married. Sixty people. Lights down.
Slide one, our wedding. Slide two, our babies.
Slide forty: my best friend, in my car, in my seat, kissing my husband.
The whole room stopped breathing. I added that one.

[Verse 1: full groove, drums hit hard]
Let me take you back.
Doubles at the diner, feet on fire, couldn't feel my back.
Marcus on the couch, "between jobs" five months.
I paid the mortgage, his truck, his phone.
When Tasha's husband left, I gave her my guest room and paid her lawyer.
Every time I said "I'm tired," he said, "Baby, you're strong.
(low voice) That's why I married you."

[Verse 2: full groove, drums hit hard]
One Tuesday I drove his car to grab the kids.
The screen lit up: "Connected. Tasha's phone."
[Instrumental: 2 bars, beat keeps going]
(sweet little girl voice) "Aunt Tasha sits in your seat. Daddy said it's our secret."
I didn't swerve. I didn't cry.
I turned the radio up and sang with my baby.

[Verse 3: same beat, slightly lighter]
Sunday dinner, Tasha passed the cornbread:
(sly voice) "Girl, you look tired."
Marcus laughed. So did I.
That night, our anniversary dress stopped at my hips.
Belly pushing the seams, face puffed every morning.
Tasha's thirty-eight and looks like me before the kids.
She just never carried anybody.
Diets. Fasting. Internet gummies. Nothing moved.

[Pre-Chorus: energy building back up]
Saturday, crying in the garage, his mama got in my car.
Gloria. Sixty-six, waist like forty. (warm older voice) "Tell me."

[Chorus: energy building, fuller]
(warm older voice) "His daddy did the same to me in ninety-six.
And baby, that's not fat. It's gunk.
After forty, your tiny vessels leak trash into your tissue,
and your lymph can't keep up.
You can't sweat it out. You seal it and you drain it.
Hes-peer-i-din seals the walls.
Your lymph drains the sludge. You pee it out.
One a day. When's the anniversary?"
Four weeks. (warm older voice) "Good. We've got work to do."

[Verse 4: high energy, add a layer each week]
Week one, bathroom every hour. The house? My name only.
Week two, face down, jawline back. Moved my paycheck, left him forty dollars.
Week three, belly going flat. Pulled the dashcam card from his car.
(low voice) "Babe, send me our best pictures for the slideshow."
Of course.
Week four, the dress zipped. I wore gold anyway.

[Bridge: peak energy, everything in]
(low proud voice) "Fifteen years. To my rock."
Slide forty. Silence. Then the whole room screamed.
You asked for our best pictures. I sent them.
Rocks don't move. I just did. Your bags are on the porch.
Tasha, keep the car. You already know the seat.
(fierce older voice) "Son. Get out."

[Instrumental: 4 bars, high energy, beat keeps going]

[Outro: stays high energy, no fade]
Maybe you're the strong one too, and your belly won't move.
It's not you. It's gunk that never drained.
One sugar-free gummy a day. It's called Ora.
Buy one, get one free, with a sixty-day money-back guarantee.
Fifteen years being his rock. Four weeks being mine.
[End: hard stop on the last word]
```

Lyric changes vs the table (on purpose):
- Clip 13: "Tasha's iPhone" → "Tasha's phone" (no brand; the frame also says "Tasha's phone")
- Clip 24: "Instagram gummies" → "Internet gummies" (no brand)
- Clip 32: "Hespiridin" → written "Hes-peer-i-din" so Suno pronounces hesperidin right
- The `[Instrumental - 2 bars]` after clip 13 leaves room for the car robot line (clip 14)
- The `[Instrumental - 4 bars]` covers clips 47–49 (Marcus on the porch, "No device connected", Kiki + Renee spoken lines)

If Suno sings the bracket cues out loud, delete the `(voice)` notes and generate again.

---

## STEP 3 — Separate voice lines (NOT in Suno)

Make these as standalone voice audio files (Higgsfield audio / ElevenLabs TTS), then drop them on top of the song in the edit:

| Clip | Voice | Line | Notes |
|---|---|---|---|
| 14 | Dry robotic car / in-car text-reader voice, flat, no emotion | "Same time Thursday? I miss you already." | Put it on the 2-bar instrumental gap. Duck the song about -6 dB under it. |
| 49 | KIKI — sweet 6-year-old girl | "Whose music now?" | Over the 4-bar instrumental gap. |
| 49 | RENEE — warm woman's voice, a soft laugh | "Ours, baby." | Right after Kiki. First real laugh of the story. |

---

## STEP 4 — Sync guide (136 BPM)

- 1 beat = 0.44 s · 1 bar (4 beats) = 1.76 s
- Cut clips on the kick / bar lines. Most clips sit at 2–3 bars (3.5–5.3 s), so trim the Kling clips (4–6 s) to fit the sung line.
- The characters don't lip-sync (music-video style). Line up mouth movement and reactions with the beat.

| Section | Clips | Target time |
|---|---|---|
| Intro / Hook | 1–4 | 0:00–0:12 |
| Verse 1 / The injustice | 5–11 | 0:12–0:32 |
| Verse 2 / The discovery (+ robot line 14) | 12–17 | 0:32–0:58 |
| Verse 3 / The wound | 18–24 | 0:58–1:15 |
| Pre-Chorus + Chorus / The mentor | 25–35 | 1:15–1:52 |
| Verse 4 / The timeline | 36–40 | 1:52–2:18 |
| Bridge / Climax | 41–46 | 2:18–2:45 |
| Instrumental / Coda (+ Kiki/Renee 49) | 47–49 | 2:45–2:53 |
| Outro / The pitch | 50–54 | 2:53–3:10 |

Clip → line map:

| # | Line | # | Line |
|---|---|---|---|
| 1 | Fifteen years married… | 28 | And baby, that's not fat… |
| 2 | Slide one, our wedding… | 29 | After forty, your tiny vessels… |
| 3 | Slide forty: my best friend… | 30 | and your lymph can't keep up |
| 4 | The whole room stopped breathing… | 31 | You can't sweat it out… |
| 5 | Let me take you back | 32 | Hesperidin seals the walls |
| 6 | Doubles at the diner… | 33 | Your lymph drains the sludge… |
| 7 | Marcus on the couch… | 34 | One a day. When's the anniversary? |
| 8 | I paid the mortgage… | 35 | Four weeks. Good… |
| 9 | When Tasha's husband left… | 36 | Week one… |
| 10 | Every time I said "I'm tired"… | 37 | Week two… |
| 11 | That's why I married you | 38 | Week three… |
| 12 | One Tuesday I drove his car… | 39 | Babe, send me our best pictures… |
| 13 | The screen lit up… | 40 | Week four, the dress zipped… |
| 14 | (robot TTS) Same time Thursday?… | 41 | Fifteen years. To my rock |
| 15 | Aunt Tasha sits in your seat… | 42 | Slide forty. Silence… |
| 16 | I didn't swerve… | 43 | You asked for our best pictures… |
| 17 | I turned the radio up… | 44 | Rocks don't move… |
| 18 | Sunday dinner… | 45 | Tasha, keep the car… |
| 19 | Girl, you look tired | 46 | Son. Get out |
| 20 | Marcus laughed. So did I | 47 | (instrumental) |
| 21 | That night, our anniversary dress… | 48 | (instrumental) |
| 22 | Belly pushing the seams… | 49 | (spoken) Whose music now? / Ours, baby |
| 23 | Tasha's thirty-eight… | 50 | Maybe you're the strong one too… |
| 24 | Diets. Fasting… | 51 | It's not you… |
| 25 | Saturday, crying in the garage… | 52 | One sugar-free gummy a day… |
| 26 | Gloria. Sixty-six… | 53 | Buy one, get one free… |
| 27 | His daddy did the same to me… | 54 | Fifteen years being his rock… |

Captions / offer text (WEEK 1–4, BUY 1 GET 1 FREE, 60-DAY GUARANTEE) are added in the edit. They are not in the clips.
