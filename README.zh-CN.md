# Cook Alone Douyin Short

[English](README.md)

把抖音竖屏中文做菜短视频剪成 Wayne 的《Cook Alone in China》英文日记。每集交付一支 **1080×1920 H.264/AAC 成片**、**720×960 与 720×1280** 两张贴近实拍轻精修封面，以及附带 `#chinesefood #cooking #recipe` 标签的社媒文案 `Title and Description.txt`。每集固定以 **“Cook alone in China.”** 开头、以 **“Cooking alone has its perks.”** 结尾；从第一帧到最后一帧，原中文字幕位置始终无缝显示英文字幕。

## 安装与使用

选择所用智能体对应的目录。公开仓库上线后，执行下面三组命令中的一组。

```sh
# Codex
mkdir -p ~/.codex/skills && git clone https://github.com/superchaospc/cook-alone-douyin-short.git ~/.codex/skills/cook-alone-douyin-short

# Antigravity
mkdir -p ~/.agents/skills && git clone https://github.com/superchaospc/cook-alone-douyin-short.git ~/.agents/skills/cook-alone-douyin-short

# Claude Code
mkdir -p ~/.claude/skills && git clone https://github.com/superchaospc/cook-alone-douyin-short.git ~/.claude/skills/cook-alone-douyin-short
```

开启新会话，提供做菜视频文件或可访问的抖音链接。

> 用 $cook-alone-douyin-short 处理这条做菜视频。剪掉调料推销，保留锅里的声音，交付英文成片和两张手绘封面。

两个图像脚本需要 Python 3.9+ 和 Pillow 9.2+，从视频取帧还需要 FFmpeg。完整制作流程需准备支持字幕渲染的 FFmpeg、FFprobe、Whisper、人声分离工具、可接收参考帧的图像编辑工具、已获授权的原片访问方式，以及本机配置的 ElevenLabs PVC 和 `eleven_v4`。双机流程在 Mini 上使用 Sky Computer Use 和 HitPaw Edimakor。凭据、声音使用授权及付费权限在本地配置。

## 单集制作流程

1. **锁定剪辑。** 下载最高原生画质，转写口播并逐镜记录动作。剪除明确的调料推销，保留下料动作；发现单帧书法封面时精确移除。核对剪口无黑帧、音画同步。扫描整个画幅，记录每条原中文字幕的坐标与有效帧。
2. **修补原生画面。** MacBook 协调剪辑与交付，Mini 用 Sky Computer Use 后台操作 HitPaw，紧包字幕带。按 Wayne 已有授权，实际报价不超过 500 积分且余额充足时自动提交一次；超过 500 先报批。保存回执，复用原任务导出，禁止拆单和重复提交。逐字幕、逐帧将修补区按 YUV 平面羽化回贴到原生分辨率无损底片 `clean_4k.mp4`。羽化区外像素须与锁片逐样本一致；扫描底片，验收 0 残字、0 闪回。
3. **录制并混合日记旁白。** 按镜头动作写第一人称英文，固定以 `Cook alone in China.` 开头、以 `Cooking alone has its perks.` 结尾。用已配置的 ElevenLabs PVC 逐句独立合成并缓存。分离中文口播，保留厨房声和原有音乐。有原 BGM 时只留这一条配乐。混音约 −15 LUFS integrated、真峰值低于 −1 dBTP；以 Whisper 检查解码后的混音并逐句复听首尾。
4. **烧录字幕和水印。** 粗体无衬线大写英文在原字幕位置居中，无句末标点。第一条从 `0:00:00.00` 开始，每条结束精确等于下一条开始，直至末帧。验收画面覆盖率 100%、0 空白帧、0 重叠帧。从无字底片一次完成缩放、烧录字幕与叠加 0° 水平拉直的半透明纯白 `Caveat Brush` 手写体 **Wayne Cook Alone in China** 水印（50% 透明度 + 极轻环境柔影、无上下横线），中心约在 `(540, 1755)`（距底边约 129 px）；以 `-c:a copy` 复制已验收的 AAC 混音。
5. **精修并试裁封面与社媒文案。** 将无字底片中动作最有辨识度的一帧传给图像编辑工具，**贴近真实 4K 实拍质感**（避免重手绘笔触），仅做轻度光影精修并清理顶部为柔焦深青绿瓷砖暗底、底部延展真实桌面。分别排出两版海报，验收 3:4 上下各去掉 48 px 后的构图，以及 9:16 居中裁成 720×1080 Shorts 卡片后的效果；同时交付 `Title and Description.txt`（标签 `#chinesefood #cooking #recipe`）。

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
.venv/bin/python scripts/covers.py episode/painting.png episode/posters --center 0.50 --preview
# 兼容视频输入：取第 2.4 秒的画面
.venv/bin/python scripts/covers.py episode/clean_4k.mp4 2.4 episode/frame-layout --center 0.50
```

逐镜记录、声音验收、像素比对与文件交付的操作要求见技能正文。[SKILL.md](SKILL.md)

## 隐私与授权

凭据、音色标识、账号余额、Cookie、签名 URL、任务标识、个人主目录绝对路径和真实单集媒体都保存在公开仓库之外。代码与文档采用 MIT 许可证。随附的 Anton 与 Caveat Brush 字体采用 SIL Open Font License 1.1。[MIT 许可证](LICENSE) · [Anton 字体许可证](assets/Anton-OFL.txt) · [Caveat Brush 字体许可证](assets/CaveatBrush-OFL.txt)
