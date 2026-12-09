# Cook Alone Douyin Short

[简体中文](README.zh-CN.md)

Turn a portrait Chinese cooking clip from Douyin into a Wayne *Cook Alone in China* English diary. The finished episode includes a **1080×1920 H.264/AAC video** and two painted cover posters, **720×960** and **720×1280**. The first spoken words are always **“Cook alone in China.”** English captions stay over the original caption position from the first frame to the last.

## Install and use

Choose the destination for your agent. Run one of these commands once the public repository is available.

```sh
# Codex
mkdir -p ~/.codex/skills && git clone https://github.com/superchaospc/cook-alone-douyin-short.git ~/.codex/skills/cook-alone-douyin-short

# Antigravity
mkdir -p ~/.agents/skills && git clone https://github.com/superchaospc/cook-alone-douyin-short.git ~/.agents/skills/cook-alone-douyin-short

# Claude Code
mkdir -p ~/.claude/skills && git clone https://github.com/superchaospc/cook-alone-douyin-short.git ~/.claude/skills/cook-alone-douyin-short
```

Open a new agent session and provide a cooking video or an accessible Douyin link.

> Use $cook-alone-douyin-short on this recipe. Cut the seasoning pitch, keep the pan sounds, and deliver the English video and both painted covers.

The two artwork helpers require Python 3.9+ and Pillow 9.2+. Video frame extraction requires FFmpeg. For production, provide FFmpeg with subtitle rendering, FFprobe, Whisper, a dialogue separator, an image editor that accepts reference frames, authorized source access, and a locally configured ElevenLabs PVC with `eleven_v4`. The two-Mac workflow also uses Sky Computer Use and HitPaw Edimakor on the Mini. Configure credentials, voice access and spending permissions locally.

## Episode workflow

1. **Lock the cut.** Download the highest native-quality source. Transcribe speech and map each shot to its action. Cut explicit seasoning sales pitches, retain the ingredient going into the pan, and remove a single-frame calligraphy cover if present. Check each cut for black frames and sync. Scan the full frame and record every Chinese caption’s bounds and active frames.
2. **Repair the native picture.** The MacBook coordinates the edit and delivery. The Mini operates HitPaw in the background through Sky Computer Use with a mask fitted to the subtitle band. Under Wayne’s authorization, submit once when the actual quote is at most 500 credits and funds suffice. Above 500, wait for approval. Keep the receipt, reuse the export and never split or duplicate the job. Feather each repaired region into the matching YUV planes and frames of the lossless native-resolution master, `clean_4k.mp4`. Pixels outside the feathered masks must match the locked picture; scan the clean master for zero surviving or flashing glyphs.
3. **Record and mix the diary.** Write first-person English to the action. Open with the exact sentence `Cook alone in China.` Generate and cache each sentence separately with the configured ElevenLabs PVC. Separate Chinese dialogue from the sound of cooking and the original music. Keep existing BGM as the only music track. Target about −15 LUFS integrated and below −1 dBTP. Check the decoded mix with Whisper and listen to each cue boundary.
4. **Caption and render.** Center bold uppercase sans-serif English over the old Chinese, without final punctuation. The first cue starts at `0:00:00.00`. Each cue ends exactly where the next begins, through the last frame. Verify 100% rendered coverage, zero empty frames and zero overlaps. In one video encode, scale the clean master, burn the captions and overlay the transparent Anton **WAYNE COOK ALONE** mark near (540, 1755). Its cream and yellow lettering is centered between white rules using actual glyph pixels. A yellow diamond marks the lower rule. Stream-copy the approved AAC mix with `-c:a copy`.
5. **Paint and crop-check the covers.** Send a distinctive cooking frame from the clean master to an image editor. Paint a text-free gouache master preserving the ingredients, cookware and action. Leave dark teal tiles above the subject and expendable tabletop below. Typeset both posters, then inspect the 3:4 poster with 48 px trimmed from each end and the 9:16 poster center-cropped to a 720×1080 Shorts card.

## Included helpers and references

| File | Role |
| --- | --- |
| [scripts/make_watermark.py](scripts/make_watermark.py) | Render stroked Anton at 2×, measure the ink bounds, and export the transparent PNG with equal 13 px gaps. |
| [scripts/covers.py](scripts/covers.py) | Typeset both JPEG posters from painted art or a video timestamp. Add `--preview` for the four-panel crop check. |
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
.venv/bin/python scripts/covers.py episode/painting.png episode/posters --center 0.50 --preview
# Legacy video input: select the frame at 2.4 seconds
.venv/bin/python scripts/covers.py episode/clean_4k.mp4 2.4 episode/frame-layout --center 0.50
```

See the agent instructions for the shot log, audio checks, pixel comparisons and delivery procedure. [SKILL.md](SKILL.md)

## Privacy and license

Keep credentials, voice identifiers, balances, cookies, signed URLs, job identifiers, absolute home-directory paths and real episode media outside the public repository. The code and documentation use the MIT License. The bundled Anton font carries the SIL Open Font License 1.1. [MIT License](LICENSE) · [Anton license](assets/Anton-OFL.txt)
