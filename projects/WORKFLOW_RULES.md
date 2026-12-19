# ORA ad workflow rules
- Frames must be approved by the user BEFORE any video gen (master approval is not frame approval).
- Video gens: sound ON only for talking-head UGC and drama ads; all other clips sound OFF (see "Sound" section).
- Video prompts: give some clips 2-3 shots (e.g. wide -> hard cut to close-up -> reaction), not all single static shots.
- Prize checks always show the amount clearly, same single design across ads (Fresa $100,000 / Mamie $1,000,000). Explain planned changes to user before generating.
- "fire final (title)" = send: zip of vids (hooks H1+H2+H3 merged back-to-back in ONE file, user cuts manually), copyable instructions, copyable script-only, reference screenshots, and say whether ElevenLabs VO is needed.

## Music + VO (Dec 12)
- User always attaches a song per ad (different song each ad), EXCEPT UGC talking heads (no music).
- Put attached music + VO into FINAL/AUDIO and reference them by filename in INSTRUCTIONS.
- Hook variations ALWAYS back-to-back everywhere: one merged hooks vid, hooks first and together in SCRIPT, VO and instructions. User cuts manually.
- Normal b-rolls ALWAYS super realistic, organic iPhone-cam quality ("Real unedited iPhone photo, not a render…").
- Reuse clips from previous vids when they fit before generating new ones.
- Follow inspo format: if inspo has no talking heads, do VO + b-roll montage.
- VIDEO MODEL (team rule from Kevin): ORA PRODUCT b-rolls only (pouch/sachet/gummy product shots) use Grok Imagine Video 1.5 LITE = `grok_video_v15_lite` (start_image, 720p, 9:16; 5cr per 5s vs kling 10cr; full grok_video_v15 is 22.5cr = MORE expensive, do not use). Everything else (lifestyle, 3D anatomy, talking heads, characters) stays on kling3_0 pro.
- NO music in editor instructions (user adds music + cuts the 3 hooks manually herself). Still put attached VO in instructions.
- SCRIPT = plain lines only, no labels/headings/cues (no HOOKS/BODY, no H1:, no (sfx)). Hooks still first.
- Editor OUTPUT = ONE video with all 3 hooks back-to-back at the start, then body. User cuts hook versions.
- VO over lip-sync clips: editor must align mouth to VO using clip audio as guide; cover off-sync with b-roll.
- REUSE relevant clips/frames across ALL ads as much as possible (same lines, same characters, product shots, b-rolls) before generating new.
- Tier List thighs (#10) = DIFFERENT guy from Tier List belly (#9); can still reuse b-rolls/product shots.
- FIRE REPLY ORDER: FIRST say if ElevenLabs VO is needed + the exact lines (copyable, plain). Then zip/instructions/script.
- Talking head + b-rolls: always send a voice sample of the talking head (min 10s, max 10MB) built from their clips.
- EVERY fire: FIRST thing in the reply = VO needed? yes/no + exact lines to generate (copyable, no numbering). Then the rest.
- Talking head + b-roll ads: ALWAYS send a voice sample of the talking head (min 10s, max 10MB) built from the lip-sync clips, for ElevenLabs voice matching.
- Approvals ONE VIDEO AT A TIME. Finish first-batch fixes before new ads.

## Hook text (always)
- Hook title text must ALWAYS be bigger than the captions (about 1.5–2x the caption size).
- Hook text must never cover a character's face. Place it in empty space (usually the top); move it lower or higher per clip if needed.
- With the 3 hooks back to back, each hook shows its own hook text only for its own 5s, then switches to the next hook's text.

## ORA hero shots = Grok (reconfirmed by Kevin)
- Any clip where the ORA pouch/sachet/gummy is the hero and no specific model is needed -> grok_video_v15 (Grok 1.5 Imagine), not Kling, to save credits.

## Sound (REPLACES "all video gens sound ON")  [SUPERSEDED: see "Sound" section below]
- sound ON only for talking-head UGC and drama ads (clips with dialogue/lip-sync).
- Everything else (b-roll, anatomy, product, VSL montage): sound OFF.

## Fruit/object TikTok dramas batch (Fresa's Belly, Soulmate, Twin, etc.)
- Non-human characters (fruit/object heads), absurd plots, sped-up voices, NO filler shots, cut every pause.
- Inspo: TikTok fruit AI dramas (links in the Fresa's Belly brief).
- Hooks: the brief has ONE hook sequence (SEQ 1). Don't invent 3 hook variants unless asked; confirm with the user.

## Music + SFX on drama ads (from 2026-12-14)
- ALL drama ads get music + sound effects, relevant to each part (mood changes per scene).
- Music sits under the voices (~-20 to -24 dB, ducked under dialogue). SFX short, never louder than voices.
- Drama ad INSTRUCTIONS must include a MUSIC + SFX section (no more "No music" for dramas).
- Music/SFX notes must be SPECIFIC: per timestamp/clip give music genre + instruments + BPM + library search words, and each SFX with its exact moment. Not vague moods.

## B-roll vs talking head prompts (from 2026-12-14)
- B-roll clips: sound OFF, and NEVER put the script line in the prompt (avoids lip-syncing). Describe only natural action.
- Talking-head clips: sound ON, line included in the prompt for lip-sync, speak fast with no pauses.
- All clips must look and move natural (real iPhone feel, no AI-weird motion).

## Hook text on every fire (Dec 19)
- Scripts WITH hook variations: all hooks back to back in ONE video, and EACH hook gets its own hook text (switches per hook).
- Scripts WITHOUT hook variations: do NOT invent hook variations. Still add ONE hook text on the opening.
- Hook text always bigger than captions; never covers a face or the body part the ad talks about (move it top/bottom per clip).

## File limit (Dec 19)
- Editor takes AT MOST 40 files per edit. Every FIRE zip must have <=40 files total: join trimmed talking clips into one BODY file with a timestamp table; for VO ads join consecutive clips into group files with cut times listed.
