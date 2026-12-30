# @zhouluobo 10 种 AI 视频运镜配方卡·学习笔记

- 来源：X 用户 @zhouluobo（@萝卜哥）帖子 https://x.com/zhouluobo/status/2131196014589800608 ，帖文由 muse-xkit 经 FxEmbed 通道读到；10 张长图为帖子附图。
- 读取日期：2026-12-11；读取方式：逐张切成 3 段（768×1200）读图转录。10 张全部读完，无读不清的段落。
- 原帖要点：只写“电影感、高清、大片”出来的画面要么像 PPT、要么全靠模型自己发挥；真正拉开差距的是镜头语言。10 张卡每张包含：运镜轨迹与取景构图示意、画面光影色板 + 焦段/帧率参数、防融脸/防穿帮的必做与避坑、一段直接复制就能跑的英文 Prompt。
- 每张卡底部都标：`awesome-video-recipes`，`@萝卜哥`，以及一个 `video-md/<英文名>/RECIPE.md` 的文件路径（指向作者的配方库，本次只读了卡面，未拉取该库）。
- 说明：色板比例条在卡面上是色块条、无数字百分比，笔记只记录卡面写明的色号与色名。英文 Prompt 均为逐字转录，未改写、未缩写。

## 卡 01 · FPV Drone 穿越机一镜到底（标签：极速穿梭）

- 副标题：高速俯冲加桶滚翻越，从高空直穿室内的失重视觉冲击。
- 运镜轨迹与取景构图：15s 一镜到底，高速俯冲穿障 · 零剪辑无缝衔接。轨迹图三节点：01 高空俯冲 → 02 桶滚穿大厅 → 03 冲出天际。FOV 120°，ROLL -24°，88 KM/H。
- 画面光影色板：#0055FF 电光极速蓝、#FFFFFF 高反差纯白、#08142E 深空夜影蓝、#00F0FF 极光轨迹青。
- 焦段与帧率参数：14mm Ultra-Wide · 60fps · Dive。核心运镜：高速俯冲 + 侧倾桶滚；焦段与景别：14mm 超广角 · 动态边缘；光影与帧率：60fps · 轻微运动模糊。适配模型：Veo · HappyWan · 可灵。
- 必做：明确写出 3 个空间穿越节点（如屋顶→落地窗→中庭），锁定 "continuous single take" 防模型中途硬切。
- 避坑：不要塞超过 4 个复杂场景或让人物正脸高速迎面，否则穿越机速度下极易融脸畸变。
- 英文 Prompt（原文）：

```
Continuous single-take FPV drone shot, 14mm ultra-wide lens, diving rapidly down a glass skyscraper at blue hour, banking smoothly through an open neon-lit atrium and accelerating out toward the skyline, natural motion blur, 60fps, hyper-realistic cinema.
```

## 卡 02 · Historical POV 历史自拍 Vlog（标签：爆款叙事）

- 副标题：第一人称举镜穿越古代现场，极强反差感拉满完播率。
- 运镜轨迹与取景构图：24mm 广角自拍，古今反差直视镜头 · 边走边聊呼吸感。取景示意：POV · 24MM，EYE-AF LOCK（眼控对焦框），手持微晃动曲线。
- 画面光影色板：#FF6B1A 盛唐朱砂橘、#FFF9F0 暖阳宣纸白、#3B1706 焦茶墨黑字、#FFB800 长安鎏金黄。
- 焦段与帧率参数：24mm Handheld · Eye Contact · Vlog。核心运镜：手臂伸直手持 + 边走边晃；焦段与景别：24mm 广角 · 半身带大背景；光影与帧率：自然日光 + 空气微尘 · 30fps。适配模型：Veo · Sora · HappyWan。
- 必做：写明 "front-facing smartphone selfie vlog, speaking directly to camera"，背景加忙碌人群增强临场感。
- 避坑：不要让手机或自拍杆穿帮入画，也不要加电影级稳定器——轻微手持呼吸晃动才像真的 Vlog。
- 英文 Prompt（原文）：

```
Handheld smartphone selfie vlog POV of a Tang Dynasty messenger walking through bustling Chang'an market, 24mm wide-angle lens, looking directly into camera while talking excitedly, warm golden afternoon sunlight with dust motes, natural camera shake, 30fps authentic documentary feel.
```

## 卡 03 · Retro VHS / DV 千禧复古 DV（标签：胶片怀旧）

- 副标题：4:3 扫描线配荧光绿时间戳，一秒拉回 1998 年真实录像带。
- 运镜轨迹与取景构图：1998 录像质感，生硬电动变焦 · 真实磁带噪点。取景示意：REC，SP 00:04:18，光学硬变焦推进 ZOOM 1.0x → 4.2x，AUG 16 1998，HI-8 · 4:3。
- 画面光影色板：#6A00FF 千禧赛博紫、#160830 CRT 暗紫底、#FF2E93 霓虹洋红光、#39FF14 磁带荧光绿。
- 焦段与帧率参数：4:3 Camcorder · Hard Zoom · Grain。核心运镜：机械式急推变焦 + 略微失焦；焦段与景别：4:3 画幅 · 随手纪实中景；光影与帧率：直闪硬光 + 色散 · 24/30fps。适配模型：Sora · Veo · 可灵。
- 必做：加入 "1998 Sony Handycam, chromatic aberration, slight overexposure, jerky optical zoom" 唤醒真实物理瑕疵。
- 避坑：不要写 4K / 8K / ultra-sharp，一旦加上超清词，DV 复古的真实感会瞬间变回廉价 CG 滤镜。
- 英文 Prompt（原文）：

```
1998 Sony Handycam VHS home video footage, 4:3 aspect ratio, jerky mechanical optical zoom onto a neon night market alley in the rain, slight focus hunting, halation around street lamps, subtle scanlines and analog tape grain, authentic candid home-movie feel.
```

## 卡 04 · Tilt-Shift 微缩移轴视角（标签：微缩模型）

- 副标题：45° 高空俯拍配窄焦点带，把真实城市变成玩具小人国。
- 运镜轨迹与取景构图：45° 上帝移轴，上下极浅虚化 · 延时抽帧玩具感。取景示意：前景/远景强虚化带（Bokeh Blur），中央一条清晰焦点带 SHARP FOCUS PLANE · 45° TOP-DOWN，近景强虚化带（Shallow DOF）。
- 画面光影色板：#00C47D 鲜活翡翠绿、#FFFFFF 极净纯白卡、#063626 深松墨绿字、#FFCC00 微缩模型黄。
- 焦段与帧率参数：Tilt-Shift · Hyperlapse · Toy Scale。核心运镜：固定高机位或极缓平移；焦段与景别：45° 俯拍 · 极窄清晰焦点带；光影与帧率：高饱和明快日光 · 延时抽帧。适配模型：Veo · 即梦 · 可灵。
- 必做：强锁定 "45-degree high-angle tilt-shift miniature effect, narrow horizontal focus band, time-lapse motion"。
- 避坑：不要做大幅度俯仰摇镜头，机位必须稳如三脚架，否则玩具微缩的错觉会立刻穿帮。
- 英文 Prompt（原文）：

```
45-degree high-angle tilt-shift miniature time-lapse video of a busy Tokyo crosswalk, razor-thin horizontal focus band across the center while top and bottom blur into creamy bokeh, vibrant toy-like saturated colors, crisp bright midday sunlight, locked-off tripod camera.
```

## 卡 05 · Stop-Motion 毛毡定格动画（标签：治愈定格）

- 副标题：12fps 手作逐帧微跳感，微距毛毡纹理在小红书极易爆火。
- 运镜轨迹与取景构图：12fps 手作跳帧，羊毛毡微距纹理 · 暖棚柔和顶光。取景示意：F01–F04 四帧小人脸，12fps 阶梯步进曲线（保留手作顿挫）；TEXTURE: WOOL FELT + CLAY · SOFTBOX TOP LIGHT。
- 画面光影色板：#FF477E 多巴胺珊瑚粉、#FFFDF9 奶油手作白、#3B0D1D 深莓果棕字、#FFBE0B 暖棚蜜糖黄。
- 焦段与帧率参数：12fps Stepped · Wool Felt · Studio。核心运镜：固定机位或微距缓推；焦段与景别：50mm 微距 · 棚拍立体布景；光影与帧率：12fps 逐帧跳动 · 暖柔顶光。适配模型：HappyWan · 可灵 · 即梦。
- 必做：明确写 "handcrafted needle-felted wool texture, 12fps stop-motion animation, subtle clay fingerprint imperfections"。
- 避坑：不要追求丝滑 60fps 补帧，一变丝滑就像廉价 3D 卡通，失去真实手工定格的灵魂。
- 英文 Prompt（原文）：

```
Charming 12fps stop-motion animation of a tiny anthropomorphic coffee mug waking up inside a miniature wool-felt kitchen, handcrafted needle-felted fibers and tactile clay details, warm softbox studio lighting, locked miniature camera, Wes Anderson symmetrical framing.
```

## 卡 06 · Bullet-Time 微距子弹时间（标签：商业广告）

- 副标题：1000fps 凝固液滴飞溅瞬间，环绕镜头拉出万元商业大片感。
- 运镜轨迹与取景构图：1000fps 凝时环绕，微距液体飞溅 · 逆光金边轮廓。取景示意：1000 FPS · FROZEN SPLASH，凝时主体居中，CAM 180°，机位沿 180° 圆弧匀速环绕 · 主体悬停空中。
- 画面光影色板：#F59E0B 熔岩流金琥珀、#140F0A 奢华黑曜卡、#FFF8E7 液面强高光、#FF5400 烈焰轮廓橘。
- 焦段与帧率参数：100mm Macro · 180° Orbit · Rim Light。核心运镜：180° 匀速圆弧环绕（Orbit）；焦段与景别：100mm 微距 · 特写居中；光影与帧率：强逆光轮廓光 · 1000fps 慢放。适配模型：Veo · 可灵 · Runway。
- 必做：用 "frozen mid-air splash, 1000fps ultra slow-motion, smooth 180-degree orbital camera" 把时间凝住再环绕。
- 避坑：不要用杂乱环境光或复杂背景，纯黑棚拍 + 单一轮廓逆光才能让水滴折射出顶级质感。
- 英文 Prompt（原文）：

```
Commercial 100mm macro shot of espresso splashing into a crystal glass with ice cubes frozen mid-air, smooth 180-degree bullet-time orbital camera sweep, 1000fps ultra slow motion, dramatic golden amber rim lighting against pitch-black studio backdrop, crisp liquid refraction.
```

## 卡 07 · Dolly Zoom 希区柯克变焦（标签：悬疑张力）

- 副标题：机位后退同时镜头拉长，主体静止但背景空间骤然塌陷。
- 运镜轨迹与取景构图：空间挤压眩晕，主体大小锁定 · 背景透视剧变。取景示意：轨道后退（←）+ 焦距拉近（→）同步，SUBJECT LOCKED · BACKGROUND COMPRESSES。
- 画面光影色板：#E60026 电影悬疑正红、#140609 暗夜影院黑、#FFFFFF 极高对比白、#FF5C77 眩晕霓虹绯。
- 焦段与帧率参数：Track Out + Zoom In · Vertigo。核心运镜：轨道后拉 + 焦距前推同步；焦段与景别：24mm→85mm · 居中中近景；光影与帧率：顶光硬阴影 · 24fps 电影感。适配模型：Veo · 可灵 · Sora。
- 必做：把人物放在有纵深线条的走廊/街道正中央，明确写 "Dolly zoom vertigo effect, subject stays same size in frame"。
- 避坑：不要选纯白墙或无纵深空旷草地作为背景，没有透视参照物，希区柯克变焦就完全看不出效果。
- 英文 Prompt（原文）：

```
Dramatic Hitchcock dolly zoom (vertigo effect) on a lone protagonist standing dead center in a long dimly lit corridor, camera physically tracking backward while zooming in so the subject stays the same size as the background walls warp and compress dramatically, high-contrast thriller lighting, 24fps.
```

## 卡 08 · Wong Kar-Wai 王家卫慢门抽帧（标签：港风氛围）

- 副标题：墨绿霓虹雨夜配 1/15s 慢门残影，情绪浓度直接拉满。
- 运镜轨迹与取景构图：慢门抽帧残影，墨绿霓虹雨夜 · 前景虚化偷窥构图。取景示意：1/15s STEP-PRINTING · EMERALD & AMBER，人物偏置、行人拖影。
- 画面光影色板：#008763 港风霓虹翠绿、#061F17 雨夜暗墨绿、#FF3B5C 招牌霓虹红、#FFD166 钠灯暖琥珀。
- 焦段与帧率参数：Step-Printing · Slow Shutter · 35mm。核心运镜：前景遮挡缓移 + 抽帧慢门；焦段与景别：50/85mm · 偏置构图留白；光影与帧率：低速快门拖影 · 35mm 胶片。适配模型：Veo · Sora · 可灵。
- 必做：必加 "step-printing slow shutter motion blur, emerald green fluorescent cast, foreground window framing"。
- 避坑：不要把主角放在画面正中或打均匀正面平光，要让霓虹侧光和前景玻璃框制造疏离情绪。
- 英文 Prompt（原文）：

```
Wong Kar-Wai 1990s Hong Kong cinema aesthetic, step-printing slow shutter effect creating dreamy motion trails of passing pedestrians while a solitary figure stands still in a rain-soaked alley, emerald green fluorescent and warm sodium amber neon reflections, 35mm film grain, shot through a blurred storefront window.
```

## 卡 09 · Handheld UGC 街头手持访谈（标签：原生带货）

- 副标题：9:16 原生手机感配领夹麦入画，商业转化率最高的纪实风。
- 运镜轨迹与取景构图：原生零广告感，9:16 竖屏跟拍 · 街头自然光。取景示意：9:16 竖屏原生手机构图，领夹麦入画（强信任锚点），画中字 "真没想到这么好用"。
- 画面光影色板：#00A6FF 多巴胺亮天蓝、#FFFFFF 清透纯白卡、#0A1E3D 纪实深蓝黑、#FF6B00 活力焦点橙。
- 焦段与帧率参数：iPhone 26mm · Over-Shoulder · Natural。核心运镜：肩扛微晃跟拍 + 过肩切镜；焦段与景别：26mm 手机主摄 · 半身特写；光影与帧率：阴天漫射自然光 · 30fps。适配模型：Veo · HappyWan · 即梦。
- 必做：写 "raw iPhone street interview, holding a tiny clip-on mic, overcast daylight, candid natural reactions"。
- 避坑：不要加 cinematic / dramatic lighting，灯光越像商业棚拍，用户划走得越快。
- 英文 Prompt（原文）：

```
Raw candid 9:16 iPhone street interview video on a lively Shanghai sidewalk, young interviewee holding a tiny wireless mic laughing naturally while answering, overcast natural daylight, slight authentic handheld micro-shake, casual passerby bokeh, zero cinematic color grading, 30fps UGC realism.
```

## 卡 10 · Epic Aerial 史诗航拍大拉远（标签：电影大片）

- 副标题：2.39:1 宽银幕缓缓拉升，从小小背影揭示浩瀚冰川全貌。
- 运镜轨迹与取景构图：2.39:1 史诗拉远，前景孤影起幅 · 巨物感逐渐展开。取景示意：ANAMORPHIC 2.39:1 LETTERBOX，缓速拉升揭示，IMAX 24FPS · SCALE REVEAL。
- 画面光影色板：#0077FF 冰川极光蓝、#071830 深海暮影蓝、#00E5FF 雪峰冷光青、#FF6B35 冲锋衣亮橙。
- 焦段与帧率参数：Anamorphic 2.39:1 · Slow Pull-Back。核心运镜：极缓后拉升空（Reveal）；焦段与景别：2.39:1 变形宽银幕 · 极远景；光影与帧率：冷蓝暮光 + 体积雾 · 24fps。适配模型：Veo · Sora · 可灵。
- 必做：用 "starts tight on a lone hiker in a bright orange parka, slowly pulling back and ascending to reveal..." 建立尺度反差。
- 避坑：不要拉升过快或突然大角度旋转，史诗感来自“极慢、极稳、克制”的宏大揭示节奏。
- 英文 Prompt（原文）：

```
Epic 2.39:1 anamorphic aerial reveal shot starting behind a lone explorer in a bright jacket on an icy ridge, slowly pulling backward and ascending smoothly to reveal colossal snow-capped glacial peaks shrouded in volumetric mist, blue-hour twilight lighting, majestic IMAX 24fps.
```

## 和现有流程的关系

### 能直接补进每日人物视频和复刻流程的

- **卡 02 历史自拍 Vlog**：和十二时辰、琵琶行是同一路——古装人物第一人称边走边聊。24mm 广角半身带大背景、暖金下午光 + 空气微尘、手持呼吸晃动，可直接套进古风题材的提示词。它的避坑和 2026-12-11 的 MV092 教训是同一条：“不要让手机或自拍杆穿帮入画”，MV092 已写死“手机在镜头外、不入画”。注意：卡面写了“边说边聊”，每日视频是无台词的，说话部分要改成表情/口型或留给旁白层。
- **卡 09 街头手持 UGC**：唯一原生 9:16 的卡，26mm 手机主摄、半身特写、阴天漫射自然光、30fps，和每日 9:16 格式直接对得上。“领夹麦入画是强信任锚点”是个现成的道具写法；“不要加 cinematic / dramatic lighting，灯光越像商业棚拍、用户划走得越快”是街头访谈类题材的否定清单，可直接抄。带货标签也对得上冲 500 粉开橱窗的方向。
- **卡 08 王家卫慢门抽帧**：墨绿霓虹 + 钠灯暖琥珀的配色、偏置构图留白、“不要把主角放在画面正中”的构图规则，可直接写进夜景雨夜类提示词。1/15s 慢门抽帧在 Muse Video 里不会真按快门算，但“step-printing slow shutter motion blur”这句能让模型出拖影残影，是风格词不是参数。
- **卡 07 希区柯克变焦**：一段式单运镜的范本——“Dolly zoom vertigo effect, subject stays same size in frame”一句锁死效果，人物放纵深走廊正中央。注意它的前提条件本身就是一条复刻铁律：没有透视参照物（走廊线条）就看不出效果，场景里必须先有参照物，写法和 viral-video-replication“先量硬数再写提示词”同理。实测前先当实验段用，Muse Video 未必能真做到轨道后拉 + 焦距前推同步。
- **卡 03 千禧复古 DV**：4:3 与每日 9:16 冲突，但质感写法可整段移植：“1998 Sony Handycam, chromatic aberration, slight overexposure, jerky optical zoom”+ 扫描线、磁带噪点、荧光绿时间戳。最关键是它的避坑，和 MV120、MV092 的教训同类：“不要写 4K / 8K / ultra-sharp”——超清词会把风格词顶掉，否定清单要和风格词一起写。

### 写法上通用、可当模板用的

- 每张卡都是同一套结构：轨迹示意图 + 色板（色号 + 色名）+ 焦段/帧率参数 + 一句必做锁定词 + 一条避坑 + 一段可复制 Prompt。这正是 ai-camera-director 笔记里“一段一种主运镜、四段式提示词、固定设定逐字复用”的落地方案，比那份 20 多种运镜字典更进一步——每种运镜都配了能直接抄的英文锁定句。
- 必做句的写法值得学：不是形容词堆叠，而是把效果写成可执行的物理描述（"subject stays same size in frame"、"narrow horizontal focus band"、"frozen mid-air splash"）。复刻流程里写提示词时，运镜段也应这样写一句锁定句，而不是只写“推镜”“环绕”。
- 避坑句的写法也值得学：每条都是“不要 X，否则 Y”的因果句（不要塞超过 4 个复杂场景，否则融脸；不要做大幅度俯仰摇，否则微缩错觉穿帮）。每日任务里已有的 MV120、手势舞、MV092 三条教训就是这种句式，以后新增教训按这个格式写。

### 不适用或要改了才能用的

- **帧率与时长数字不能照抄**：卡面有 60fps（卡 01）、1000fps（卡 06）、12fps（卡 05）、15s（卡 01）。Muse Video 出片是 24fps、单段约 10 秒，这些数字在 Muse 这里只是风格暗示，不会按字面执行；12fps 定格、1000fps 慢放这类要靠帧率本身成立的效果，在 Muse 里只能近似（写“逐帧跳动感”“超慢动作”），不要当真。
- **画幅冲突**：卡 03 是 4:3，卡 10 是 2.39:1 变形宽银幕，都和每日 9:16 冲突。想用时要先定画幅：要么当 16:9 横屏片做（墨舞者那条线是 16:9，卡 10 的拉远揭示适合它），要么只借配色和运镜写法、画幅改回 9:16。
- **卡 01 穿越机**：15s 一镜到底 + 3 个空间穿越节点，超出 Muse 单段 10 秒上限；要用就按 ai-camera-director 的拆段法拆成两段、上一段尾帧续下一段。它的“明确写出 3 个空间节点”方法本身可直接借用。
- **卡 04 微缩移轴**：45° 高空俯拍城市，不适合以人物特写为主的每日系列；人物在移轴里会变成玩具小人，和锁脸目标冲突。只适合城市空镜或开场 establishing shot。
- **卡 05 毛毡定格、卡 06 微距子弹时间**：主角不是真人（毛毡小人、咖啡液滴），和定妆图锁脸的每日系列不搭；卡 05 可作独立的治愈系支线选题，卡 06 是商业产品广告的路子（拍产品特写可用，拍人不适用）。
- **适配模型一栏没有 Muse Video**：卡面列的都是 Veo、Sora、可灵、即梦、HappyWan、Runway。英文 Prompt 是按这些模型写的，直接搬进 Muse Video 要按 Muse 的上限改：时长压到 10 秒、帧率改 24fps、画幅按 9:16 或 16:9 重定，人物描述换成定妆图锁脸 + 当天服装逐字写死。

## 原帖（2026-12-06）与长文的读取情况

- 原帖：https://x.com/zhouluobo/status/2129467182274822190（2026-12-06 06:45 UTC，1135 赞、153 转发、45 回复、2207 收藏）。帖文本身只有一句话，就是长文链接 https://x.com/i/article/2129200749712199681，没有别的正文。2026-12-11 经 muse-xkit 的 FxEmbed 通道读到。
- 长文已于 2026-12-11 11:34 读到全文（见下文“长文《100个分镜运镜提示词》全文提炼”一节）：xkit 不解析 article 链接，文字抓取和云端浏览器也都是 403；最后是装好的 x-post-reader 立的功——直接拿 /i/article/ 链接跑 `tweet` 解析不出 tweet id，拿裸 article id 跑三源全挂（fxtwitter 404、vxtwitter 空响应、syndication 404），改跑原帖 status 2129467182274822190 才成功，返回全文 697 行、44,955 字节。
- 2026-12-11 10:20 用户接管云浏览器尝试：接管期间原文章标签页被关闭、只剩空白页，未在窗口内打开长文；交还后重开链接仍是 403。结论不变：x.com 不让 Muse 访问，云浏览器里读不到长文；要拿到全文，要么用户在接管时亲自在窗口内打开链接并保持标签页打开再交还，要么直接把长文文字贴过来。
- 2026-12-11 10:27 用户在云浏览器窗口内亲自粘贴链接打开，同样是 403 错误页。结论更新：x.com 屏蔽的是这台云电脑的网络出口，与是不是助手操作无关，云浏览器这条路走不通；要拿到全文，只能走用户自己的手机浏览器复制文字或截图。
- 更正：长文不是这 10 张配方卡的完整版出处。10 张卡是同一作者的另一套超长配方卡（带色板、焦段、必做避坑、英文 Prompt，指向 awesome-video-recipes 库）；长文是 100 组“首帧生图提示词 + 运镜提示词 + 一句避坑”的短组合。两者有重叠的运镜（希区柯克变焦、穿越机、微缩移轴、手持），但不是同一份东西。卡面内容已全部转录在本笔记上半部分，长文全文提炼在下文新一节，逐字原文另存 `~/workspace/skill-install-staging/zhouluobo-article-100-shots.txt`。

## 长文《100个分镜运镜提示词》全文提炼（2026-12-11 已读到）

- 标题：收藏吧！100个分镜运镜提示词，学会之后直接成为AI视频大神。原帖 https://x.com/zhouluobo/status/2129467182274822190（2026-12-06 06:45 UTC；拉取时 1136 赞、153 转发、45 回复、32 引用、2213 收藏、227,936 浏览）。长文链接 https://x.com/i/article/2129200749712199681。全文逐字存 `~/workspace/skill-install-staging/zhouluobo-article-100-shots.txt`（697 行、44,955 字节），复用原文前读回该文件。
- 作者自述：在即梦、可灵、海螺里常用的玩法，100 组出片率高的组合；每条配首帧生图提示词和运镜提示词，先出图再让它动；主角和商品随时能换成自己的。
- 核心方法（引言提炼）：
  - 生图和生视频是两套逻辑；最稳的路子是先出一张高颜值首帧图，再用图生视频加运镜；一句话文生视频抽卡成本太高，跑十次出一条能用的算运气不错。
  - AI 生视频目前不建议直接替代真人出镜口播（嘴型和微表情时间一长露馅）；适合产品展示、情绪空镜、动态封面和片头转场。
  - 视频提示词基本拆成四截：运镜、主体动作、环境微动态、节奏画质（例：镜头缓慢推进 + 冰美式表面冒气泡 + 窗外树影晃动 + 浅景深电影质感、节奏舒缓稳定）。
  - 一条 5 秒的视频最多只放一种主运镜；推、环绕、拉远、甩镜头全塞一句，模型听不懂。
  - 真正决定一条片子能不能发出去的，是首帧图干不干净，还有这 5 秒想让观众感受到什么。
- 五组与 100 条标题（每条 = 首帧生图提示词 + 运镜提示词 + 一句“XX时别用”避坑；全文见 .txt）：
  - 基础运镜字典，先把镜头的脾气摸透（1–20）：1 固定机位、2 缓慢推进、3 急速推进、4 缓慢拉远、5 急速拉远、6 左向右横移、7 右向左横移、8 垂直上摇、9 垂直下摇、10 水平左摇、11 水平右摇、12 垂直上升、13 垂直下降、14 360 度环绕、15 半圆弧形环绕、16 前跟拍、17 后跟拍、18 侧跟拍、19 手持纪实感、20 甩镜头转场。
  - 电商带货和产品展示，最直接能变现的 20 招（21–40）：21 护肤品精华滴落、22 香水光影流转、23 咖啡冰块溅落、24 奶茶丝滑倾倒、25 热食蒸汽升腾、26 烘焙切开拉丝、27 数码 3C 金属扫光、28 电子产品爆炸拆解、29 服装面料微风吹拂、30 球鞋低角度仰拍、31 珠宝钻石火彩闪烁、32 家电家居融入生活、33 茶叶水中舒展、34 口红膏体丝绒特写、35 水果切面水珠滑落、36 礼盒丝带缓缓拉开、37 露营装备户外氛围、38 汽车展厅轮廓光影、39 宠物用品互动场景、40 极简桌面开箱质感。
  - 短视频吸睛开头和丝滑转场，前 3 秒把人留住（41–60）：41 希区柯克变焦、42 穿越机极速俯冲、43 穿过门窗进入室内、44 穿过镜面或水面、45 镜头倒放奇观、46 延时摄影日夜交替、47 花朵绽放延时、48 穿梭车流光轨、49 旋转翻转、50 遮挡物擦屏转场、51 先冲后慢的升格爆发、52 瞳孔微距拉远、53 第一人称视角探索、54 桌面物体滑轨穿梭、55 瞬间换装或场景切换、56 俯拍旋转上升、57 焦点前后切换、58 闪电撕裂氛围定格、59 书页快速翻动定格、60 镜头贴地向前疾驰。
  - 人物情绪、自媒体空镜和动态封面（61–80）：61 公众号动态封面微动、62 治愈系书桌学习空镜、63 人物回眸浅笑、64 人物眼神特写流露情绪、65 咖啡馆打字工作空镜、66 职场人疲惫靠窗背影、67 走路带风背影跟拍、68 翻看书本特写空镜、69 雨夜车窗外城市虚焦、70 人物在人群中静止、71 阳光洒在床单清晨氛围、72 手写笔记特写镜头、73 人物迎风闭眼感受自然、74 炉火与热茶冬日氛围、75 两人对坐聊天剪影、76 街角霓虹雨后倒影、77 耳机戴上切换世界、78 办公室键盘与咖啡节奏感、79 老人或匠人专注神态、80 日落海边散步远景。
  - 电影感大场景、国风和脑洞大片（81–100）：81 无人机高空俯冲航拍、82 沿海岸线贴海飞行、83 穿越云层见到奇观、84 国风水墨晕染成画、85 古风红墙落雪慢镜、86 赛博朋克雨夜航拍、87 沙漠孤影大广角拉远、88 森林丁达尔光束穿梭、89 浩瀚星空银河缓缓旋转、90 微缩模型移轴城市、91 粒子消散化作光点、92 火焰与火星慢动作爆发、93 冰川崩裂史诗瞬间、94 古代市井长镜头横移、95 宇宙行星轨道环绕、96 魔法书页浮现立体奇观、97 极光在雪原上空舞动、98 机械齿轮精密咬合微距、99 巨鲸在云海畅游超现实、100 废墟中绿芽破土延时。
- 结尾：运镜词写得越华丽不等于越像电影；决定能不能发的是首帧图干不干净和这 5 秒想让观众感受到什么；先跑出第一条能直接发出去的片子，剩下的 99 组自然就懂怎么套了。
- 搬进每日视频的适配：全文首帧都写 16:9 构图，抽中用时按每日标准改 9:16、10 秒、24fps、720×1280；每条只有首帧 + 运镜两句，要当每日提示词用，需按 viral-video-replication / Ultra 档补人物锁定（定妆图）、服装逐字写死、声音层、否定清单；“5 秒一种主运镜”与 ai-camera-director 的“一段一种主运镜”同理，每日 10 秒一段取一到两条运镜、按切点拆段。61–80 组最贴每日人物视频（63 人物回眸浅笑、64 人物眼神特写、67 走路带风背影跟拍、69 雨夜车窗外城市虚焦）；84 国风水墨晕染成画、85 古风红墙落雪慢镜、94 古代市井长镜头横移可作古风题材的运镜参考。
