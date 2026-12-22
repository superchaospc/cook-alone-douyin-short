# 左上配料与下方口播

原片同时有左上配料清单和下方口播时，用两层英文。即使配料表只在部分镜头出现，整集口播也保持在下方。单区原片沿用原有布局，不凭空添加清单。

## 从原片到时间线

1. 抖音链接含两个编号时，优先核验当前弹窗的 `modal_id`。用作品 ID、标题和实拍内容确认选片。保留原片。删除静态标题及全部露脸、露头或完整人物主体的镜头，检查切口两边，保留只露手臂的操作。
2. 分开记录下方长条字幕和左上每组配料的源帧区间、文字、阴影、描边和实际底条。看完整淡入淡出，包括 OCR 尚未读出文字的浅色帧。逐组换算到剪后帧号，跨剪口按保留区间取交集，预览副本也要单独映射。
3. 一次去字任务处理两处。优先选独立区域。应用只能选一个区域时，可在相同时间轴拼排两块原尺寸区域，记录裁切、旋转和逆变换，避免整幅修复。核对选区和报价，复用唯一回执。按未修复区域的运动和时间戳对齐，逐帧仅回贴实际字形、描边及底条。返回帧数有差异时先定位，保留每一帧原画。只在同镜运动与纹理匹配时借用邻帧局部修复，并记录。检查手指、刀口、碗沿、木纹和反光。
4. 逐项比对原片清单、口播、下方字幕。原片有明确用量才写，保留单位、数量和对应食材。少许盐可写作 “a little salt”，油能盖过配料可写作 “enough oil to cover the aromatics”。不要看画面估算克数、毫升、勺数或比例。只有配料名就只排配料名。长名称按短语断行，不能丢词。
5. 对本系列同类菜式、蘸料和火锅，英文介绍默认用 Chinese，例如 “Chinese dipping sauces” 和 “Chinese hot pot”。发布前交叉核对配音稿、实际读音、ASS、两份 SRT、封面字和发布标题正文。保留原片出处和中文菜名。语言名称、引语、专名及当次明确指定的地域说法按原意处理。返修改词时只重录受影响的完整句子，匹配原音色、语速、停顿和混音，复用无字底片和其余录音。

## 生成与核验

使用剪后恒定帧率和从零起算、含首不含尾的帧号。`fps` 支持 30 或字符串 `"30000/1001"`。变量帧率先按实际 PTS 映射到锁定的交付时间线。下面的数字只演示格式，实际片长、位置与清单来自本集。

```json
{
  "fps": 30,
  "video_duration": 12,
  "cx": 540,
  "cy": 1388,
  "fontsize": 48,
  "ingredient_x": 60,
  "cues": [
    {"start": 0, "text": "Wayne still cooks alone."},
    {"start": 2.8, "subtitle": "I MIX THE GINGER\nWITH SCALLION WHITES"},
    {"start": 5.4, "subtitle": "THEN I ADD A LITTLE SALT"},
    {"start": 7.8, "text": "Done and dusted."},
    {"start": 9.8, "text": "Out of this world!"}
  ],
  "ingredients": [
    {"start_frame": 84, "end_frame": 159, "cy": 365, "lines": ["MINCED GINGER", "SCALLION WHITES"]},
    {"start_frame": 162, "end_frame": 228, "cy": 365, "lines": ["MINCED GINGER", "SCALLION WHITES", "SALT"]}
  ]
}
```

- 下方 `Default` 层全程连续居中，对准原口播中心高度。靠近底部水印时略微上移，仍留在下方。上方 `Ingredients` 层只在各自区间出现，统一左边距，使用 ASS `\an4` 左对齐。各组 `cy` 按原位置设置。去净中文、阴影和原有半透明底色后，先关闭英文层复查手部、勺柄和碗沿的运动。残字或闪烁须回到去字步骤修复。英文直接叠在实拍画面上，仅用字形描边增强可读性，禁止添加任何大小的底板、半透明色块或模糊遮罩。用原配料字迹作位置参考，优先试较粗的窄体字，适度放大字号，按原行中心调整行距。用量与品名分列对齐。检查亮暗背景下字间留白和手部动作，在清晰易读的前提下用英文字形及描边多覆盖轻微修复痕迹。只改配料表时只编辑 Ingredients 样式和事件，逐行比对 Default 样式、全部口播事件及下方 SRT 与已确认版本完全一致。实测字框、首末帧和每次切换，确保长行不出界、不挡主要动作。
- 在新输出目录运行。交付 `en_subtitles.ass` 同时包含两层，`en_subtitles.srt` 仅下方，`ingredients.srt` 仅配料。SRT 不保留屏幕位置。两层允许同时显示，层内不能相互重叠。切勿为使配料全程连续而延长清单。

```sh
python3 scripts/continuous_subtitles.py build cues.json --out-dir delivery
python3 scripts/render_final.py clean_4k.mp4 delivery/en_subtitles.ass assets/wayne-cook-alone-watermark.png "delivery/$EPISODE.mp4" --audio final_mix.m4a
python3 scripts/continuous_subtitles.py verify clean_4k.mp4 "delivery/$EPISODE.mp4" delivery/en_subtitles.ass --band 0 1250 1079 1530 --ingredients-band 0 0 650 959
(cd delivery && shasum -a 256 "$EPISODE.mp4" en_subtitles.ass en_subtitles.srt ingredients.srt Cover-3x4.jpg Cover-9x16.jpg "Title and Description.txt" 验收报告.md > SHA256SUMS.txt)
python3 scripts/verify_delivery.py delivery --copy-txt "Title and Description.txt"
```

先设置 `EPISODE` 为菜名加交付日期。两组检测框为 1080×1920 上的闭区间，按字框调整，彼此分开且避开水印。对照成片 PTS，检查下方全覆盖、左上逐组进出点与原片映射一致、清单空窗没有旧字。再逐帧扫描成片人脸和中文，回听修改过的句子和前后气口。清单外单独比对两盘所有文件（含校验清单本身）。
