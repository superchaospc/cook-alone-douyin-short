# Cook Alone Douyin Short

[English](README.md)

把抖音竖屏中文做菜短视频剪成 Wayne 的《Cook Alone in China》英文日记。每集交付一支 **1080×1920 H.264/AAC 成片**、**720×960 与 720×1280** 两张贴近实拍轻精修封面，以及附带 `#chinesefood #cooking #recipe` 标签的社媒文案 `Title and Description.txt`。

Wayne 的系列句是 **“Wayne still cooks alone.”**。Sherry 版两人一起做饭，由她说 **“Wayne didn't cook alone.”**。开场配音和字幕都去掉 Today，系列句后用第一人称点明本集做什么。优先复制片尾动态成品特写开场，片尾保留一次完整成品展示。默认不另加菜名标题。

所有菜品和两种音色均以 **“Done and dusted.”** 和 **“Out of this world!”** 两句收尾。每句独立录制，字幕跟随实录，末句留到最后一帧。

**馒头和面包篇**也从第 0 帧显示系列句，第一句说系列句，第二句点菜名。出锅后展示成品，手撕时只说一次 “I love pulling apart those soft, feathery layers.”，重读 love，露出层次时轻声拉长 soft。可按实拍换词。接两句固定收尾，末句后不重播。

**Sherry 版所有菜品**都优先写贴合动作的荤段子。她先带着笑意说到双关词前，停半拍、放轻声音，再让镜头揭晓笑点。比如包馅时说 “Wayne thinks I can fit more in there.”，多塞一勺、捏拢后才补一句 “He was right.”。

## 剪辑与旁白节奏

围绕成品选镜，按制作逻辑接动作，去掉重复手势与偏题的副产品吃法。对照画面单听厨房声，动作、材质、力度或时间对不上就撤掉。没有干净原声或合适拟音时只用旁白和配乐。

用 [停顿检测脚本](scripts/narration_gaps.py) 检查纯旁白轨。超过 1 秒的段间停顿逐处回看，缩短重复画面或补一句有用的观察，保留必要换气和动作。见[《水熬猪油》剪辑示例与命令](references/lard-edit.md)。

## 安装与使用

处理新的抖音视频，用户未指定技能时先问用哪一个。已经点名或同一任务续做时直接执行。

安装 **v1.9.0** 标签。将 `REPO_URL` 设为仓库页面提供的克隆地址，再选择一条对应智能体的安装命令。在已有仓库中可直接从 Git 读取地址。

```sh
REPO_URL=${REPO_URL:-$(git remote get-url origin)}

# Codex
mkdir -p ~/.codex/skills && git clone --branch v1.9.0 --depth 1 "$REPO_URL" ~/.codex/skills/cook-alone-douyin-short

# Antigravity
mkdir -p ~/.gemini/config/skills && git clone --branch v1.9.0 --depth 1 "$REPO_URL" ~/.gemini/config/skills/cook-alone-douyin-short

# Claude Code
mkdir -p ~/.claude/skills && git clone --branch v1.9.0 --depth 1 "$REPO_URL" ~/.claude/skills/cook-alone-douyin-short
```

开启新会话，提供做菜视频文件或可访问的抖音链接。

> 用 $cook-alone-douyin-short 处理这条做菜视频。剪掉调料推销，保留锅里的声音，交付英文成片、两张实拍封面和社媒文案。

两个图像脚本需要 Python 3.9+ 和 Pillow 9.2+，从视频取帧还需要 FFmpeg。完整制作流程需准备支持字幕渲染的 FFmpeg、FFprobe、Whisper、人声分离工具、可接收参考帧的图像编辑工具、已获授权的原片访问方式，以及本机配置的 ElevenLabs PVC 和 `eleven_v4`。双机流程在 Mini 上使用 Sky Computer Use 和 HitPaw Edimakor。凭据、声音使用授权及付费权限在本地配置。

## 左上配料表与下方口播

原片带两组字幕时，按[双区流程](references/dual-zone.md)清理两处硬字幕。左上英文配料逐组左对齐，下方英文旁白连续居中。输入 `ingredients` 帧区间，生成双层 ASS 和分开的两份 SRT。用量依原片清单与口播，不补猜测数字。菜式介绍统一用 Chinese，同步配音、字幕、海报和发布文案。

## 单集制作流程

1. **锁定剪辑。** 下载最高原生画质，转写口播并逐镜记录动作。在提交 HitPaw 前剪除所有广告、独立产品展示和推销口播、**删除所有露脸/人物主体出镜镜头**（人脸、头部、正面口播、试吃、举物遮脸等；正常俯拍做菜镜头中锅后露出少许手臂或围裙衣角且无脸无头时保留），并**按整体时长适度删减长时间搅拌、打鸡蛋等冗长重复镜头**（保留起势、关键状态变化与结果以维持紧凑节奏）；单帧题字只删该帧。遇到静态封面就删净整段。量出开场录音和自然气口所需的时间，即使原片开头有动作且时间充足，也优先复制片尾成品特写或极具冲击力的下料/成品高光镜头（如整盘海鲜滑入沸腾砂锅）作第 0 帧开场；**需扩充至目标时长（如超过 1 分钟 / 1 分 2 秒）时，优先保持原生帧率、复用已去字高光镜头补入开场并扩充原速旁白，不要默认放慢帧率或做帧插值**。结尾保留一次完整成品动作。每个镜头各有看点时可以连剪，例如先看热汤入碗，再看勺子托起凝固的鱼冻。按菜品选开场，字幕连续。复用无字底片和对应厨房声，配乐全片连续。核对剪口无黑帧、无露脸残帧、音画同步。扫描整个画幅，记录每条原中文字幕的坐标与有效帧。
2. **修补原生画面。** MacBook 协调剪辑与交付，Mini 用 Sky Computer Use 后台操作 HitPaw；提交前先确认本机 HitPaw 空闲（不空闲时先等待其完成并释放）。先看原片代表帧。动态水印一律使用 HitPaw **Watermark Remover**，包括会移动、跳位、淡入淡出的半透明纯文字、账号名和图标。即使跟踪后位置固定，也不能用 Text Remover 处理动态水印。按原帧跟踪并紧框水印，提交前核对侧栏模式，回贴后复核首尾、转场及手和锅沿经过的画面。普通硬字幕单独判断，只有文字、描边或阴影时，优先用 **Text Remover**。带实色或半透明底条、底框时，优先用 **Watermark Remover**，紧框文字、描边、阴影和完整底条。单区水平字幕带优先裁成 `1080×320` 或 `1080×352` 原生宽度条带提交，避免 1080P 长边压缩，取回 1:1 原生分辨率修补帧。按 Wayne 已有授权，实际报价不超过 500 积分且余额充足时自动提交一次；超过 500 先报批。保存回执，复用原任务导出，禁止拆单和重复提交。逐字幕、逐帧将修补区按 YUV 平面羽化回贴到原生分辨率无损底片 `clean_4k.mp4`。羽化区外像素须与锁片逐样本一致；扫描底片，验收 0 残字、0 闪回。
3. **录制并混合日记旁白。** 凡涉及人民币价格一律折算为美元并四舍五入取整（如 `about seven dollars`，不保留 `yuan` 或 `RMB`）。系列句、菜名句和两句结尾分别录制，复用前逐句核对音色和内容。按实录留出自然气口，时间紧就精简前文，保留两句完整原速收尾。用已配置的 ElevenLabs PVC 逐句独立合成并缓存。**原片自带 BGM 一律彻底去除**，多阶段分离中文口播与原片背景音乐，并对去人声底轨做频谱谐波检查——即使响度很低，凡检出旧旋律谐波峰即彻底撤除原底轨；仅保留干净且与动作匹配的厨房声，然后铺入我们自己的本地授权固定配乐 **Kitchen Groove**（旁白期间温和压低）。混音约 −15 LUFS integrated、真峰值低于 −1 dBTP；以 Whisper 检查解码后的混音并逐句复听首尾。
4. **烧录英文字幕和底部水印。** 从第 0 帧显示口播字幕。克数统一写作 `15g`、`1.5g`，全大写字幕也用小写 `g`，数字和单位间不留空格、不换行。系列句为 `WAYNE STILL\NCOOKS ALONE` 或 `WAYNE DIDN'T\NCOOK ALONE`。末两条为 `DONE AND DUSTED` 和 `OUT OF THIS WORLD`，在第二句起音时切换。单区片的粗体无衬线大写英文字幕对齐原中文及底条修复区域的实测中心，底部原字幕也在原位覆盖，并检查字形与水印间距。从 `0:00:00.00` 排到末帧，逐帧核对零空白、零重叠。将透明 PNG 水印 **Wayne Cook Alone in China** 以 0° 水平居中叠放在 (540, 1755)。字体用 `assets/CaveatBrush-Regular.ttf`，2× 字号 88 px（成片约 44 px），字色为 50% 半透明纯白（`#FFFFFF`）。仅加极轻环境柔影，2× 下 alpha 90/255、高斯模糊半径 8 px、向下偏移 3 px。去掉横线、菱形、描边和撞色。441×71 的画布底边距成片底边 129 px。一次编码烧录字幕与水印，用 `-c:a copy` 封装已验收的 AAC 混音。
5. **选锐帧、AI 精修并试裁封面。** 从 4K 无字底片筛选主体最锐利、无运动模糊与蒸汽发糊的高光参考帧（可量化计算锐度方差，严禁选糊帧），交给具备参考图编辑能力的图像生成/精修工具（禁止仅靠简单滤镜或代码拼接）制作 90%+ 实拍还原的超清无字母图——消除视频压缩软糊、保留真实食材纹理与器皿手势，顶部清理为自然柔焦的深青绿瓷砖暗底，底部自然延展真实桌面，避开明显油画和厚涂笔触。放大审图后用 `scripts/covers.py` 以 Anton 排字，借助 `--preview` 四联图检查两版原图、3:4 上下各裁 48 px 和 9:16 裁成 720×1080 Shorts 卡片的效果。
6. **按规范命名交付目录、撰写社媒文案并双盘同步最终版。** 每集交付文件夹与成片视频文件一律按 **`<菜名><YYYYMMDD>`** 和 **`<菜名><YYYYMMDD>.mp4`** 格式命名（菜名紧接 8 位交付日期，不加连字符、空格或多余后缀，例如 `锅包大虾20261209/锅包大虾20261209.mp4`、`卤猪头肉20261209/卤猪头肉20261209.mp4`、`菜名20270101/菜名20270101.mp4`）。目录内必须包含 UTF-8 的 `Title and Description.txt`：第 1 行写英文标题（如 `Sweet and Sour Shrimp | Cook Alone in China`），空一行后写简短自然的第一人称英文正文，再空一行，末行固定为 `#chinesefood #cooking #recipe`。将文件列入 SHA-256 清单，最终验收显式传入 `--copy-txt "Title and Description.txt"`。验收通过后，将**最终版本交付目录**在两台 Mac 各自的 codex 移动硬盘交付目录中各储存一份，并逐文件校验 SHA-256（中间工程与无损底片只留在制作机私有工作目录）。

交付脚本默认检查开场和收尾的口播字幕。复核保留原台词的历史成片时才用 `--legacy-series`。另从成片回听首尾，核对实际读音和字幕。

## 内置脚本与参考文档

| 文件 | 用途 |
| --- | --- |
| [scripts/make_watermark.py](scripts/make_watermark.py) | 以 2× 渲染 0° 水平 `Caveat Brush` 纯白半透明水印（`Wayne Cook Alone in China`，无横线、柔影），输出紧凑 PNG。 |
| [scripts/covers.py](scripts/covers.py) | 从轻精修实拍母图或视频指定时间点排出两张 JPEG 海报。加 `--preview` 生成四联裁切检查图。 |
| [scripts/continuous_subtitles.py](scripts/continuous_subtitles.py) | 为锁定剪辑建立覆盖全片的连续英文字幕区间。 |
| [scripts/render_final.py](scripts/render_final.py) | 将原位英文字幕、水印和验收后的混音合成竖屏成片。 |
| [scripts/verify_delivery.py](scripts/verify_delivery.py) | 对照本集时间线与输出要求检查成片交付。 |
| [references/guobao-shrimp-example.md](references/guobao-shrimp-example.md) | 按锅包虾实例查看完整流程。 |
| [references/pipeline-checklist.md](references/pipeline-checklist.md) | 用于双机交接与最终交付验收。 |

在已安装的技能目录下运行。使用自己的单集素材，指定一个新的封面输出目录。可选预览图供审片使用。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'Pillow>=9.2'
.venv/bin/python scripts/make_watermark.py
.venv/bin/python scripts/covers.py episode/retouched_still.jpg episode/posters --center 0.50 --preview
# 兼容视频输入：取第 2.4 秒的画面
.venv/bin/python scripts/covers.py episode/clean_4k.mp4 2.4 episode/frame-layout --center 0.50
```

逐镜记录、声音验收、像素比对与文件交付的操作要求见技能正文。[SKILL.md](SKILL.md)

## 隐私与授权

凭据、音色标识、账号余额、Cookie、签名 URL、任务标识、个人主目录绝对路径和真实单集媒体都保存在公开仓库之外。代码与文档采用 MIT 许可证。随附的 Anton 与 Caveat Brush 字体采用 SIL Open Font License 1.1。[MIT 许可证](LICENSE) · [Anton 字体许可证](assets/Anton-OFL.txt) · [Caveat Brush 字体许可证](assets/CaveatBrush-OFL.txt)
