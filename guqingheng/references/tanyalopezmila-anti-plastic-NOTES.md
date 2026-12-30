# @TanyaLopezmila（xiaolu）反塑料感写实法 笔记

来源：https://x.com/tanyalopezmila/status/2130619732520751474（2026-12-09 发，X Article 长文《别再用「8K 超写实」画 AI 美女了》）
学习日期：2026-12-13。经 x-post-reader 读到长文全文；文中 2 套英文 Prompt 模板在正文里为空（疑似图片形式，未读到原文）。

## 核心观点
越塞 8K、ultra-realistic、masterpiece、flawless skin、studio lighting，模型权重越拉向商业影棚精修数据集，越像蜡像假人。真实感拐点是主动给画面「降级」：人脑判断真拍看的是不完美的真实毛边，不是清晰度。

## 黑名单词（删掉）
8K、hyperdetailed、masterpiece、flawless skin、perfect symmetry、Unreal Engine、studio lighting、airbrushed。

## 物理瑕疵词（换上）
- 镜头：shot on iPhone front camera、raw unedited social media snapshot、casual framing、slight hand tremor blur（中文对应：手机前置实拍、随手抓拍构图、轻微手抖模糊）
- 皮肤毛发：natural skin micro-texture、visible pores、subtle vellus hair、natural skin oils、stray loose hairs、slight facial asymmetry（自然皮肤纹理、可见毛孔、细绒毛、自然油光、碎发、轻微面部不对称）
- 光线：uneven ambient indoor lighting、soft overcast window daylight、warm dim bedside lamp glow、subtle low-light CMOS digital grain（不均匀环境光、阴天窗边柔光、暖黄台灯、轻微高感噪点）

## 干掉塑料感 3 开关
1. 不均匀环境光：白天阴天侧窗柔光（一侧亮一侧柔和阴影）；晚上 3200K 暖黄台灯/屏幕微光，暗部留轻微噪点。影棚光打平脸=一眼假。
2. 皮肤次表面散射与血色：soft subtle under-eye blush、natural skin warmth、realistic skin highlights（眼下/鼻翼/脸颊微弱暖红血色+自然油光）。
3. 随手拍构图：不写 looking professionally at camera，写生活动作抓拍（托腮歪头、喝完冰美式随手自拍、窝沙发斜看镜头）。

## 锁脸流水线（与我们现有做法对照）
1. 人脸基准锚点：1080p 中性自然光正脸标准图（进阶补 3/4 侧脸+全侧脸三视图）——我们已有 char-sheet-9x16-v2.jpg（面部特写+全身）和三视图原图，对应。
2. 只换场景不换脸 1:1 参考法：真实生活参考图（姿势/光线/环境）+基准人脸图，只替换脸，保留恒定细节（眼下小痣等）。——对应我们的首帧图路线（2026-12-13 定近景走首帧图）。
3. 废片淘汰线：五官比例漂移、手指怪、皮肤泛油光直接删，不凑合发。——对应五项质检，不过不发。

## 路线选择（原文）
- 路线 A 轻量：FLUX.2/OpenArt/Midjourney --cref/Nano Banana，参考图锁脸+业余手机提示词。
- 路线 B ComfyUI 两阶段：FLUX.1 Dev+写实 LoRA（权重 0.6–0.8），CFG 2.5–4.0，Euler/FlowMatchEuler+Simple；第二阶段 FaceDetailer/SUPIR 补毛孔绒毛眼神光，锐化克制。我们云电脑无 GPU，路线 B 不适用，只借参数思想（低 CFG=少塑料）。

## 10 秒后期收尾
加 8–12 点轻微胶片颗粒；拉低 5–8 点清晰度/锐度；压一点高光模拟手机前置曝光宽容度。视频版对应：ffmpeg 加轻微噪点（noise）、降锐化、压高光，Concat/ffmpeg 后期可做。

## 落到我们视频提示词的用法（2026-12-13 起）
- 删黑名单词：提示词里不再写 8K、超写实、影棚光、完美皮肤类词（酒吧韩流舞原文的 8K 本就按质感词处理，继续忽略）。
- 质感段统一换物理瑕疵词：手机实拍、随手抓拍构图、轻微手抖、自然皮肤纹理可见毛孔、碎发、不均匀环境光、暗部轻微噪点、眼下鼻翼微弱血色。
- 光线写具体不均匀光源（阴天侧窗、暖黄台灯、冷白荧光灯管顶光），不写影棚光/电影光空词。
- 构图写生活动作抓拍，不写专业摆拍看镜头。
- 后期可选：成片太干净时加轻微颗粒+降锐度+压高光。
