# Cook Alone Douyin Short

[简体中文](README.zh-CN.md)

Turn a portrait Chinese cooking clip from Douyin into a Wayne *Cook Alone in China* English diary. Each episode delivers a **1080×1920 H.264/AAC video**, two photorealistic lightly retouched cover posters (**720×960** and **720×1280**), and a social copy file (`Title and Description.txt` tagged `#chinesefood #cooking #recipe`). For Douyin episodes about mantou or bread, start on the tear with “I love pulling apart those soft, feathery layers.” and its captions from frame zero. Emphasize “love” and soften “soft” as the layers appear. Adapt the wording to the actual texture if needed. The usual series line follows the hook. For other dishes, start with the usual series line. With Wayne, use ‘Today, Wayne still cooks alone.’ when time permits. When Sherry is selected, they cook together. Across all dishes, write Sherry’s lines with cheeky adult double entendres grounded in the cooking. Give her a teasing smile, a brief pause and a softer emphasis on the key word. Let the next action deliver the punchline. Sherry’s series line is “Today, Wayne didn't cook alone.” She returns to a deadpan delivery for the two closing lines. She says “I cook.” After a 0.5-second pause, she says “Wayne does the dishes.” Only add a dish title on request. For a tight start, copy one or more highlights from the ending to give the line time to land. Keep the ending intact. For Wayne, use **“Cooking alone has its perks.”** only if the close has room. Keep English captions continuous throughout.

## Install and use

For a new Douyin clip, ask which skill to use if the user has not named one. Continue directly when they have already chosen a skill.

Install the **v1.5.1** tag. Set `REPO_URL` to the clone URL shown on the repository page, then choose the command for your agent. From an existing checkout you can read the URL from Git.

```sh
REPO_URL=${REPO_URL:-$(git remote get-url origin)}

# Codex
mkdir -p ~/.codex/skills && git clone --branch v1.5.1 --depth 1 "$REPO_URL" ~/.codex/skills/cook-alone-douyin-short

# Antigravity
mkdir -p ~/.gemini/config/skills && git clone --branch v1.5.1 --depth 1 "$REPO_URL" ~/.gemini/config/skills/cook-alone-douyin-short

# Claude Code
mkdir -p ~/.claude/skills && git clone --branch v1.5.1 --depth 1 "$REPO_URL" ~/.claude/skills/cook-alone-douyin-short
```

Open a new agent session and provide a cooking video or an accessible Douyin link.

> Use $cook-alone-douyin-short on this recipe. Cut the seasoning pitch, keep the pan sounds, and deliver the English video, both photographic covers and the social copy.

The two artwork helpers require Python 3.9+ and Pillow 9.2+. Video frame extraction requires FFmpeg. For production, provide FFmpeg with subtitle rendering, FFprobe, Whisper, a dialogue separator, an image editor that accepts reference frames, authorized source access, and a locally configured ElevenLabs PVC with `eleven_v4`. The two-Mac workflow also uses Sky Computer Use and HitPaw Edimakor on the Mini. Configure credentials, voice access and spending permissions locally.

## Ingredient lists and narration

When a recipe shows an upper-left list above lower narration, follow the [dual-zone guide](references/dual-zone.md). Keep the translated list left-aligned at the original shot times, with continuous centered narration below. The builder accepts optional `ingredients` frame ranges and writes one positioned ASS and separate narration and ingredient SRTs. Preserve stated measurements and qualitative amounts without guessing quantities. For these cooking clips, use **Chinese** in dish descriptions across voice, captions, covers and publishing copy.

## Episode workflow

1. **Lock the cut.** Download the highest native-quality source. Transcribe speech and map each shot to its action. Before HitPaw submission, cut explicit seasoning sales pitches, **cut every shot where a person's face, head, or full on-camera presence appears** (on-camera host/tasting/holding items to face—while retaining normal overhead/tabletop cooking shots showing hands, forearms, or a sliver of apron behind the pot), **trim overly long repetitive actions** (such as prolonged stirring, egg beating, or waiting) proportionally to keep the short snappy while preserving start, texture change, and finish, and remove any single-frame title flash. Remove any still cover. Measure the opening recording and leave a breath before the first cooking line. If the opening is too short, even when it starts in motion, copy one or more moving highlights from the ending to fill the gap. Use a single shot when it tells the story. Combine shots when each shows a distinct action or texture, such as pouring hot broth and lifting the chilled jelly with a spoon. Let the opening line and its caption span the sequence. Keep the complete original ending. Cut from the preview straight to the first cooking action. Use the clean master and sync the kitchen sounds to both occurrences while keeping one continuous music bed. Check each cut for black frames, zero leftover face/person frames and sync. Scan the full frame and record every Chinese caption’s bounds and active frames.
2. **Repair the native picture.** The MacBook coordinates the edit and delivery. The Mini operates HitPaw in the background through Sky Computer Use with a mask fitted to the subtitle band. Always remove dynamic watermarks with HitPaw **Watermark Remover**, including moving, jumping or fading text, translucent handles and logos. Tracking the mark into a stationary crop does not change this choice. Check the active tool, frame alignment and motion across the mask, especially at the last frame. Handle subtitles separately. Use **Text Remover** for plain hard subtitles, including outlined or shadowed text. For a solid or translucent bar or box, prefer **Watermark Remover** and tightly select the full backing together with the text, outline and shadow. Under Wayne’s authorization, submit once when the actual quote is at most 500 credits and funds suffice. Above 500, wait for approval. Keep the receipt, reuse the export and never split or duplicate the job. Feather each repaired region into the matching YUV planes and frames of the lossless native-resolution master, `clean_4k.mp4`. Pixels outside the feathered masks must match the locked picture; scan the clean master for zero surviving or flashing glyphs.
3. **Record and mix the diary.** Convert any RMB prices into rounded whole US dollars (e.g., `about seven dollars` instead of `yuan` or `RMB`). Record and cache Sherry’s opening and each closing line separately. Check the half-second pause between the end of “cook” and the start of “Wayne” in the finished mix. For Wayne, reuse or record `Today, Wayne still cooks alone.` as a standalone line. Deliver it once, deadpan, then switch to a first-person diary. For Wayne, close with `Cooking alone has its perks.` only when the ending has comfortable natural breathing room (~2s+)—**never speed up or time-compress lines (`atempo` distortion) just to squeeze in an opening or closing catchphrase**; if the ending is tight, omit `Cooking alone has its perks.` and let the last cooking lines land at natural 1.0× speed. Generate and cache each sentence separately with the configured ElevenLabs PVC. **Always strip both the original Chinese dialogue and the original source BGM**, keeping as much authentic cooking/kitchen sound effects (sizzling, pouring, chopping, pan clinks) as possible, then lay our own locally configured **Kitchen Groove** music bed underneath (gently ducked during narration). Target about −15 LUFS integrated and below −1 dBTP. Check the decoded mix with Whisper and listen to each cue boundary.
4. **Caption and render.** Sherry’s series cue is `TODAY, WAYNE\NDIDN'T COOK ALONE`. Hold `I COOK` through the pause, then switch as Sherry says Wayne’s name to `WAYNE DOES\NTHE DISHES`. Wayne’s series cue is `TODAY, WAYNE\NSTILL COOKS ALONE`. Use bold uppercase sans-serif captions without final punctuation. Write gram quantities as `15g` or `1.5g`, with a lowercase `g` attached to the number even in all-caps captions. For single-zone clips, match the center height of upper source captions and move bottom captions to the safe band at `(540, 363)`. When Wayne’s closing catchphrase is kept, the last cue reads `COOKING ALONE\NHAS ITS PERKS` (`\N` is the ASS line break), and when omitted for a tight ending, the final cooking cue holds cleanly to the last frame. Start at `0:00:00.00`, join each cue to the next and check every frame for gaps and overlaps. Overlay the transparent **Wayne Cook Alone in China** PNG at 0°, centered at (540, 1755). Render `assets/CaveatBrush-Regular.ttf` at 88 px at 2× (44 px at delivery size) in 50% white (`#FFFFFF`). Use only a soft shadow at 2× (alpha 90/255, Gaussian radius 8 px, offset 3 px down). Omit rules, diamonds, outlines and accent colors. The 441×71 canvas leaves 129 px below it. Burn captions and watermark in one encode and stream-copy the approved AAC mix.
5. **Retouch and crop-check the covers.** Start with a cooking action frame from the clean 4K master. Aim for 90%+ fidelity to the photograph. Preserve the food texture, cookware and gesture. Lightly adjust light and color, clean up the top into naturally defocused dark teal tiles and extend the real tabletop below. Avoid visible oil-paint or impasto strokes. Typeset both posters with Anton in `scripts/covers.py`. Use `--preview` to inspect the originals beside the 3:4 trim (48 px from each end) and the 9:16 Shorts crop (720×1080).
6. **Package, verify, and mirror the final delivery.** Name each episode's delivery folder and final video file strictly as **`<DishName><YYYYMMDD>`** and **`<DishName><YYYYMMDD>.mp4`** (dish name directly followed by the 8-digit delivery date with no hyphens, spaces, or suffixes—for example, `锅包大虾20261209/锅包大虾20261209.mp4`, `卤猪头肉20261209/卤猪头肉20261209.mp4`, or `菜名20270101/菜名20270101.mp4`). Inside it, include a UTF-8 `Title and Description.txt`: put the English title on line one (for example, `Sweet and Sour Shrimp | Cook Alone in China`), leave a blank line, write a short first-person English description, then leave a blank line before the fixed final line `#chinesefood #cooking #recipe`. Include the file in the SHA-256 manifest and pass `--copy-txt "Title and Description.txt"` at final verification. Once approved, store an identical SHA-256-verified copy of the **final-version** delivery folder on both Macs' external delivery drives (keeping intermediate workspace files only on the production host).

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
