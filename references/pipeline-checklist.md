# 竖屏做菜短片交付清单

## 分工与剪辑

- [ ] 双机并行时指定同一版原片、帧率和剪辑表。协调机负责拆分任务、锁定台词和汇总；执行机负责本机媒体、GUI、付费回执和渲染。为每个文件指定唯一写入方，只由一台机器提交同一付费任务。
- [ ] 用 ffprobe 记录原片尺寸、帧数、时间基、音轨和片长。按原片帧号标出调料广告、**所有露脸/人物主体镜头**（人脸、头部、正面口播、试吃、举物遮脸等；正常俯拍做菜镜头中锅后露出少许手臂或围裙衣角且无脸无头时保留）、**冗长重复动作**（长时间搅拌、打鸡蛋、等待烧煮等按整体时长适度精剪压缩，保留起势与结果）与单帧题字，全部在提交 HitPaw 前删除，记录每段保留区间及成片帧号。切点前后逐帧看画面，确认 0 露脸残帧、0 黑帧，并听相邻词的起音、尾音及锅声。后续所有旁白、字幕、海报都用剪后时间轴。
- [ ] 量取独立开场录音及气口。静态封面整段移除。即使首镜已有动作，节奏紧也可从片尾复制一个或多个不同的精彩镜头补时，保留原结尾和第一步。逐段记录源帧与成片帧映射，核对每个内部剪口的动作和节奏。检查第 0 帧进入动作，切回第一步无缺帧，片尾完整。缺少片尾特写时按主流程选片中动作或直接开做。
- [ ] 确认无用户未要求的菜名叠字，整组预览共用一句开场。Wayne 说 `Today, Wayne still cooks alone.`，选 Sherry 时由 Sherry 说 `Today, Wayne didn't cook alone.`，字幕跨镜头连续显示。回听片头每个剪口、转入做菜处与原片尾，确认无重复旁白、无配乐跳拍、首末词完整。按重剪时长重新检查字幕覆盖与音画末点。

## 去除中文字幕

- [ ] 在原生分辨率记录每条字幕的首末帧、字面包围框、暗边、移动范围。选最难的锅气、运动或纹理片段试修，播放确认能保留食材和锅边细节。
- [ ] 在执行机本地通过 Sky Computer Use 后台模式操作 HitPaw。核对源文件、选区、帧窗及界面**实际报价**。单次报价 ≤500 积分且余额足够时提交一次，超过 500 积分先取得明确批准；余额不足时暂停。留存私有回执，提交状态不明时先查任务历史，避免拆单、重复扣费和自动充值。
- [ ] 将修复输出与剪后底片按真实 PTS、首尾帧和运动特征对齐。逐字幕、逐帧只在对应字形和暗边遮罩内回贴 Y/U/V。按采样格式映射色度坐标，保持底片的色域、范围和位深。无字幕帧整帧沿用底片，导出无损母版。
- [ ] 在无损母版上比较遮罩外的 Y/U/V 样本及整帧无字幕画面；另以原速和逐帧播放检查**遮罩内部**。重点看切点、运动边缘、手、油泡和蒸汽，出现条状模糊、拉伸、纹理复制或跳动时返修。记录少数保留文字的确切帧号。

## 台词、旁白与混音

- [ ] 先按镜头安排英文台词，把关键操作和句间可听见的原声写进表中。核对固定第一句原速、完整、只播一次，留出气口再进入第一人称正文。Wayne 版若省略，确认已尝试用片尾或片中镜头补时仍无法放下。Sherry 原速说 `I cook.`，停 0.5 秒，再说 `Wayne does the dishes.`。检查两段独立录音及成片的实际发声间隔，确认无附加台词。仅 Wayne 版在片尾有充裕自然留白（约 ≥2 秒且不挤占前文）时收尾用 **Cooking alone has its perks.**，**若片尾太赶则直接省略该尾句，严禁为塞首尾句而对台词做加速/时间压缩导致语速变形**（全片人声保持 1.0× 自然原速）；将下锅、翻炒或咬下第一口等动作留出呼吸空间。
- [ ] **原片自带 BGM 一律彻底去除**，先分离中文口播，再剥离原片器乐旋律，最大限度保留倒水、焯水、煎炒、切菜、落板等真实厨房音效。核听底轨确认无残余中文与可辨识原片 BGM，然后铺入我们自己的本地授权固定配乐 **Kitchen Groove**（旁白开口时温和压低，让厨房音效和旋律在句间自然呼吸）。
- [ ] 用户已选声时遵从选择，否则检查锁片出镜手部特征：**明显是男人的手不用问直接用 Wayne PVC 音色；看上去像女人的手时，先询问用户要不要改用 Sherry 的声音（`eleven_v4`，1.0× 原速）**，按用户答复执行。每个独立放置的台词单独合成，缓存键涵盖台词、音色、模型和生成参数。复用命中缓存；入选录音保留首尾气口。音色标识、凭证和回执只留在私有制作目录。
- [ ] 按实测有效发声放置音频并核对首末词。混音导出后从最终 MP4 回取音轨，用 Whisper 无台词提示独立转写片头和全片，逐词对照脚本。另按句回听前后留白和相邻音节，测综合响度及真峰值。

## 烧录与交付

- [ ] 准备带实际片长的输入。**当被去除的原中文字幕位于画面上半区（包括偏下位置，如 `1080×1920` 下中心 `cy = 510`）时，新增英文字幕直接对齐原中文字幕实测中心高度 `cy`**，用英文字幕自然遮挡去字幕留下的轻微修补柔化痕迹；仅当原中文字幕位于底部靠近水印区时，才统一移至顶部安全带 **`(540, 363)`**（`cx=540, cy=363`）。例如 `{"video_duration":6.4,"cx":540,"cy":510,"cues":[{"start":0,"text":"Today, Wayne still cooks alone."},{"start":2.8,"subtitle":"I SALT THE OIL,\nTHEN FRY THE FISH"}]}`。Sherry 版首条为 `TODAY, WAYNE\NDIDN'T COOK ALONE`，倒数第二条 `I COOK` 持续到 Wayne 起音，末条为 `WAYNE DOES\NTHE DISHES`。Wayne 版首条为 `TODAY, WAYNE\NSTILL COOKS ALONE`。Wayne 版保留尾句时末条为 `COOKING ALONE\NHAS ITS PERKS`（SRT 在同处实际换行），省略尾句时末条为最后一句烹饪字幕并延至末帧。只有数组时用 `--video-duration` 指定实测秒数。
- [ ] 从无字底片直接缩放、烧字幕、叠透明 PNG 并复制混音轨。用 `scripts/make_watermark.py` 生成 0° 水平拉直、无上下横线、50% 半透明纯白柔影的 `Wayne Cook Alone in China`（`assets/CaveatBrush-Regular.ttf`，约 `441×71`）。确认无菱形、描边或撞色，纯白为 `#FFFFFF`；2× 字号 88 px、阴影 alpha 90、高斯半径 8 px、向下偏移 3 px。默认画布中心置于 `(540, 1755)`（底边距约 129 px）。从成片取帧复核水平基线、透明自然度、左右边距与底边距。
- [ ] 在同一字体环境使用下列命令。像素核验需要 NumPy 及带 libass 的 FFmpeg。字幕带坐标 `--band` 需围绕实际选定的 `cy` 上下留足余量（如 `cy=363` 用 `80 280 1000 445`，`cy=510` 用 `80 420 1000 600`）。确保底片和成片逐帧对应；字幕带内只允许预期字幕改变画面。保存 JSON，确认 covered_frames 等于 total_frames，且 blank_frames、overlap_frames、mismatch_frames 均为 0，并目视核对首末帧和全部切点。

```sh
python3 scripts/continuous_subtitles.py build cues.json --out-dir delivery
python3 scripts/render_final.py clean_4k.mp4 delivery/en_subtitles.ass assets/wayne-cook-alone-watermark.png delivery/final.mp4 --audio final_mix.m4a
python3 scripts/continuous_subtitles.py verify clean_4k.mp4 delivery/final.mp4 delivery/en_subtitles.ass --band 80 280 1000 445
```

- [ ] 从无字底片选取菜品可辨、动作清晰的一帧。制作**贴近真实 4K 实拍质感的轻精修无字母图**（90%+ 实拍还原，避免油画与厚涂笔触；仅轻调光影色彩，清理顶部背景为自然柔焦深青绿瓷砖暗底、底部自然延展真实桌面）。用 `scripts/covers.py` 和 `assets/Anton-Regular.ttf` 排字，加 `--preview` 做四联裁切验收。分别输出 720×960 与 720×1280 两张 JPEG。3:4 上下各试裁 48 px；9:16 居中裁成 720×1080，上下各去 100 px，标题上沿距裁后顶边预留约 48 px。看完整海报和缩略图，检查字形、盘沿及主要动作。
- [ ] 最终交付目录名与成片视频文件名严格按 **`<菜名><YYYYMMDD>`** / **`<菜名><YYYYMMDD>.mp4`** 格式命名（菜名紧接 8 位交付日期，无连字符、空格或多余后缀，如 `卤猪头肉20261209/卤猪头肉20261209.mp4`、`锅包大虾20261209/锅包大虾20261209.mp4`、`菜名20270101/菜名20270101.mp4`）。**仅限验收通过的最终版本交付目录**须**在两台 Mac（MacBook 与 Mini）各自的 codex 移动硬盘交付目录中各储存一份完全一致的副本**，跨盘同步后逐文件核对 `SHA256SUMS.txt`（中间工程、原片与无损底片只留在制作机私有工作目录；若其中一台移动盘未挂载，先写入已挂载盘并如实提示补齐）。在 MacBook 侧查看或 `reveal in finder` 时优先定位本机移动盘中的最终成片。
- [ ] 在该目录生成 UTF-8 的 `Title and Description.txt`（首行英文标题，空行后简短自然的第一人称英文正文，空行后固定标签 `#chinesefood #cooking #recipe`）。若选 Sherry，正文开头用 Wayne 的口吻自然介绍朋友 Sherry 今天和自己一起做饭，例如 `My friend Sherry and I cooked together today.`，再写本集菜品。
- [ ] 生成含最终 MP4、ASS、SRT、两张海报和 `Title and Description.txt` 的 SHA-256 清单，每项使用交付目录内的相对文件名。按下例核验分辨率、方形像素、BT.709、音画差小于 0.05 秒、完整解码、字幕边界、海报、社媒文案和摘要。更新任一成品后重新生成并验证。公开仓库只收录脱敏的代码、参数和案例文字。

```sh
(cd delivery && shasum -a 256 final.mp4 en_subtitles.ass en_subtitles.srt Cover-3x4.jpg Cover-9x16.jpg "Title and Description.txt" > SHA256SUMS.txt)
python3 scripts/verify_delivery.py delivery --copy-txt "Title and Description.txt" --json delivery-report.json
```
