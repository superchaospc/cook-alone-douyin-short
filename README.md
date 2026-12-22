# Cook Alone Douyin Short

[简体中文](README.zh-CN.md)

Turn a portrait Chinese cooking clip from Douyin into a Wayne *Cook Alone in China* English diary. Each episode delivers a **1080×1920 H.264/AAC video**, two photorealistic lightly retouched cover posters (**720×960** and **720×1280**), and a social copy file (`Title and Description.txt` tagged `#chinesefood #cooking #recipe`). Start every episode with the series line and its caption from frame zero, then name the dish. For mantou and bread, say “I love pulling apart those soft, feathery layers.” only once, on the final tear just before the two sign-offs. Emphasize “love” and soften “soft” as the layers appear. Adapt the line to the texture on camera.

Wayne says **“Wayne still cooks alone.”** Sherry says **“Wayne didn't cook alone.”** Say the series line once, then name the dish in the first person. Leave “Today” out of the opening narration and captions. When Sherry narrates, the two cook together. Give her cheeky double entendres grounded in the action, a teasing smile and a brief pause before the key word.

Every episode ends with **“Done and dusted.”** followed by **“Out of this world!”** Record each sentence separately. Keep the final action and let the second line land on a close-up of the finished dish. Only add a separate dish title on request.

## Editing and pacing

Follow the steps that lead to the finished dish. Trim repeated gestures and side trips into serving by-products. Listen to the kitchen track alone against the footage. Omit sounds that do not match the material, force or timing of the action. Use just narration and music if the original track is contaminated and no convincing replacement is available.

Run the [pause checker](scripts/narration_gaps.py) on the isolated narration stem. Review pauses longer than one second. Trim repetition or add a useful observation while preserving natural breaths and essential actions. See the [lard example and command](references/lard-edit.md).

## Install and use

For a new Douyin clip, ask which skill to use if the user has not named one. Continue directly when they have already chosen a skill.

Install the **v1.9.0** tag. Set `REPO_URL` to the clone URL shown on the repository page, then choose the command for your agent. From an existing checkout you can read the URL from Git.

```sh
REPO_URL=${REPO_URL:-$(git remote get-url origin)}

# Codex
mkdir -p ~/.codex/skills && git clone --branch v1.9.0 --depth 1 "$REPO_URL" ~/.codex/skills/cook-alone-douyin-short

# Antigravity
mkdir -p ~/.gemini/config/skills && git clone --branch v1.9.0 --depth 1 "$REPO_URL" ~/.gemini/config/skills/cook-alone-douyin-short

# Claude Code
mkdir -p ~/.claude/skills && git clone --branch v1.9.0 --depth 1 "$REPO_URL" ~/.claude/skills/cook-alone-douyin-short
```

Open a new agent session and provide a cooking video or an accessible Douyin link.

> Use $cook-alone-douyin-short on this recipe. Cut the seasoning pitch, keep the pan sounds, and deliver the English video, both photographic covers and the social copy.

The two artwork helpers require Python 3.9+ and Pillow 9.2+. Video frame extraction requires FFmpeg. For production, provide FFmpeg with subtitle rendering, FFprobe, Whisper, a dialogue separator, an image editor that accepts reference frames, authorized source access, and a locally configured ElevenLabs PVC with `eleven_v4`. The two-Mac workflow also uses Sky Computer Use and HitPaw Edimakor on the Mini. Configure credentials, voice access and spending permissions locally.

## Ingredient lists and narration

When a recipe shows an upper-left list above lower narration, follow the [dual-zone guide](references/dual-zone.md). Keep the translated list left-aligned at the original shot times, with continuous centered narration below. The builder accepts optional `ingredients` frame ranges and writes one positioned ASS and separate narration and ingredient SRTs. Preserve stated measurements and qualitative amounts without guessing quantities. For these cooking clips, use **Chinese** in dish descriptions across voice, captions, covers and publishing copy.

## Episode workflow

1. **Lock the cut.** Download the highest native-quality source. Transcribe speech and map each shot to its action. Before HitPaw submission, remove all ads, standalone product showcases and sales pitches, **cut every shot where a person's face, head, or full on-camera presence appears** (on-camera host/tasting/holding items to face—while retaining normal overhead/tabletop cooking shots showing hands, forearms, or a sliver of apron behind the pot), **trim overly long repetitive actions** (such as prolonged stirring, egg beating, or waiting) proportionally to keep the short snappy while preserving start, texture change, and finish, and remove any single-frame title flash. Remove any still cover. Measure the opening recording and leave a breath before the first cooking line. Review the ending first. Open on the most appetizing close-up of the finished dish in motion or a high-impact hero pour/finish shot (such as sliding a full plate of fresh seafood straight into a simmering claypot), even when the original opening already has enough time. **When the clean cut runs shorter than a requested target length (such as over 1 minute / 1:02), keep the native frame rate and extend the opening by copying clean money shots from the verified clean master plus matching natural-speed narration—do not slow down the frame rate or interpolate frames.** Keep one complete demonstration at the end. Cut from the preview straight to the first cooking action. Use the clean master and sync clean kitchen sounds to both occurrences while keeping one continuous music bed. Check each cut for black frames, zero leftover face/person frames and sync. Scan the full frame and record every Chinese caption’s bounds and active frames.
2. **Repair the native picture.** The MacBook coordinates the edit and delivery. The Mini operates HitPaw in the background through Sky Computer Use; verify HitPaw is idle before importing and wait for any active task to finish and release first. Always remove dynamic watermarks with HitPaw **Watermark Remover**, including moving, jumping or fading text, translucent handles and logos. Tracking the mark into a stationary crop does not change this choice. Check the active tool, frame alignment and motion across the mask, especially at the last frame. Handle subtitles separately. Use **Text Remover** for plain hard subtitles, including outlined or shadowed text. For a solid or translucent bar or box, prefer **Watermark Remover** and tightly select the full backing together with the text, outline and shadow. For single-zone horizontal caption bands, crop a native-width strip (`1080×320` or `1080×352`) so HitPaw's 1080p long-edge cap does not downscale the repaired pixels. Under Wayne’s authorization, submit once when the actual quote is at most 500 credits and funds suffice. Above 500, wait for approval. Keep the receipt, reuse the export and never split or duplicate the job. Feather each repaired region into the matching YUV planes and frames of the lossless native-resolution master, `clean_4k.mp4`. Pixels outside the feathered masks must match the locked picture; scan the clean master for zero surviving or flashing glyphs.
3. **Record and mix the diary.** Convert any RMB prices into rounded whole US dollars (e.g., `about seven dollars` instead of `yuan` or `RMB`). Check the voice and the exact words before reusing a recording. Record the series line, dish introduction and both closing lines separately. Keep them at natural speed. Shorten earlier narration if necessary to fit both closing lines. Generate and cache each sentence separately with the configured ElevenLabs PVC. **Always strip both the original Chinese dialogue and the original source BGM**, checking the separated bed both by ear and spectrally for narrowband tonal BGM peaks even at low levels (around −40 dB)—drop the original bed entirely if any melody survives, retaining only clean action-matched kitchen sounds, then lay our own locally configured **Kitchen Groove** music bed underneath (gently ducked during narration). Target about −15 LUFS integrated and below −1 dBTP. Check the decoded mix with Whisper and listen to each cue boundary.
4. **Caption and render.** Use `WAYNE STILL\NCOOKS ALONE` or `WAYNE DIDN'T\NCOOK ALONE`. The final two cues are `DONE AND DUSTED` and `OUT OF THIS WORLD`. Switch at the onset of the second line and hold it through the last frame. Use bold uppercase sans-serif captions without final punctuation. Write gram quantities as `15g` or `1.5g`, with a lowercase `g` attached to the number even in all-caps captions. For single-zone clips, center English captions over the repaired Chinese text and backing strip, including lower captions. Check the actual lettering against the watermark. Start at `0:00:00.00`, join each cue to the next and check every frame for gaps and overlaps. Overlay the transparent **Wayne Cook Alone in China** PNG at 0°, centered at (540, 1755). Render `assets/CaveatBrush-Regular.ttf` at 88 px at 2× (44 px at delivery size) in 50% white (`#FFFFFF`). Use only a soft shadow at 2× (alpha 90/255, Gaussian radius 8 px, offset 3 px down). Omit rules, diamonds, outlines and accent colors. The 441×71 canvas leaves 129 px below it. Burn captions and watermark in one encode and stream-copy the approved AAC mix.
5. **Select a sharp frame, AI-retouch, and crop-check the covers.** Screen candidate hero frames from `clean_4k.mp4` for crisp focus (measuring sharpness variance and inspecting at full size—never pick a motion-blurred or steam-softened frame). Pass the sharp reference frame(s) to a real reference-capable image editor/generator (do not rely on simple code filters or flat composite patches) to produce a crisp 4K studio-food-photography text-free still at 90%+ fidelity to the real dish, cookware and gesture, with naturally defocused dark teal kitchen tiles at the top and a real wooden tabletop below, avoiding visible oil-paint or impasto strokes. Inspect at full size, then typeset both posters with Anton in `scripts/covers.py`. Use `--preview` to inspect the originals beside the 3:4 trim (48 px from each end) and the 9:16 Shorts crop (720×1080).
6. **Package, verify, and mirror the final delivery.** Name each episode's delivery folder and final video file strictly as **`<DishName><YYYYMMDD>`** and **`<DishName><YYYYMMDD>.mp4`** (dish name directly followed by the 8-digit delivery date with no hyphens, spaces, or suffixes—for example, `锅包大虾20261209/锅包大虾20261209.mp4`, `卤猪头肉20261209/卤猪头肉20261209.mp4`, or `菜名20270101/菜名20270101.mp4`). Inside it, include a UTF-8 `Title and Description.txt`: put the English title on line one (for example, `Sweet and Sour Shrimp | Cook Alone in China`), leave a blank line, write a short first-person English description, then leave a blank line before the fixed final line `#chinesefood #cooking #recipe`. Include the file in the SHA-256 manifest and pass `--copy-txt "Title and Description.txt"` at final verification. Once approved, store an identical SHA-256-verified copy of the **final-version** delivery folder on both Macs' external delivery drives (keeping intermediate workspace files only on the production host).

The delivery checker validates the opening and the final two narration cues by default. Use `--legacy-series` only to review an older cut with its original narration. Compare the spoken words in the exported video with the captions as well.

## Included helpers and references

| File | Role |
| --- | --- |
| [scripts/make_watermark.py](scripts/make_watermark.py) | Render the 0° level, 50% translucent white `Caveat Brush` watermark (`Wayne Cook Alone in China`) with whisper-soft shadow and no rules. |
| [scripts/covers.py](scripts/covers.py) | Typeset both JPEG posters from a retouched still or video timestamp. Add `--preview` for the four-panel crop check. |
| [scripts/continuous_subtitles.py](scripts/continuous_subtitles.py) | Build continuous English subtitle intervals across the locked cut. |
| [scripts/render_final.py](scripts/render_final.py) | Render the portrait master with replacement subtitles, the watermark and the approved mix. |
| [scripts/verify_delivery.py](scripts/verify_delivery.py) | Check the rendered delivery against the episode timeline and output requirements. |
| [references/guobao-shrimp-example.md](references/guobao-shrimp-example.md) | Follow the workflow through a guobao shrimp episode. |
| [references/pipeline-checklist.md](references/pipeline-checklist.md) | Check the handoff between machines and the final delivery. |

Run from the installed skill directory. Use your own episode files and a fresh poster output directory. The optional preview is an inspection sheet.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'Pillow>=9.2'
.venv/bin/python scripts/make_watermark.py
.venv/bin/python scripts/covers.py episode/retouched_still.jpg episode/posters --center 0.50 --preview
# Legacy video input: select the frame at 2.4 seconds
.venv/bin/python scripts/covers.py episode/clean_4k.mp4 2.4 episode/frame-layout --center 0.50
```

See the agent instructions for the shot log, audio checks, pixel comparisons and delivery procedure. [SKILL.md](SKILL.md)

## Privacy and license

Keep credentials, voice identifiers, balances, cookies, signed URLs, job identifiers, absolute home-directory paths and real episode media outside the public repository. The code and documentation use the MIT License. The bundled Anton and Caveat Brush fonts carry the SIL Open Font License 1.1. [MIT License](LICENSE) · [Anton license](assets/Anton-OFL.txt) · [Caveat Brush license](assets/CaveatBrush-OFL.txt)
