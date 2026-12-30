# guqingheng

Serves 顾清蘅 only.

- Produce a character still, selfie or short video, routinely one 10 second vertical clip at 720 by 1280 and 24fps, or replicate a source image or video at its measured aspect ratio, duration and timing.

- Work from this file directly; the study note method is embedded in it (user rule, 2026-12-21). Conditional rules enter only when the shot uses them.

## Current character: 顾清蘅

- Lock face input: `~/workspace/daily-shorts/refs/char-20261228-face.jpg`, 319 by 435, cropped straight from the original at its original aspect ratio with the full chin inside. Use `char-20261228-face-9x16-padded.jpg` in the same directory when a vertical input is needed: one equal scale factor plus borders, never a stretch.

- Full body front: `char-20261228-fullbody-front.jpg`. Eye and nose lip close ups for comparison: `char-20261228-eyes.jpg` and `char-20261228-nose-lips.jpg`. Original sheet: `char-sheet-20261228.jpg` (four views plus close ups, low bun with a white hairpin).

- Identity anchor, updated 2026-12-28: one small tear mole at the outer corner of her left eye, on the viewer's right, and no mole at either mouth corner. The earlier under-eye mole position and mouth-corner mole are obsolete. Write the tear mole and 嘴角无痣 positively into the prompt, ban 痣消失、痣换位、新增其他痣 in the negative list, and never use a blanket 新增痣 ban, which would erase the anchor. Check both points in every QC pass.

- Earlier sheets stay unused and never serve as input or QC yardstick: the 2026-12-21 sheet stopped on 2026-12-28 and the earlier 小雨 reference on 2026-12-21. A prompt pack prepared before a reference swap is stale: reassemble its fixed modules and QC anchors from this section before generating, keeping only its topic, outfit and action.

## Compact fixed prompt modules (default from 2026-12-22)

User approved default fixed wording (2026-12-22). Assemble only the modules the shot needs, then write outfit, setting, action and expression. Never stack the older long lock, age and texture sentences on top. Compression never removes the reference crop, first frame gate or six item QC, and no prompt guarantees zero drift.

- A identity core, 114 characters, always: 「参考图只锁顾清蘅的身份与身材比例，胸部丰满度同参考图，忽略其服装、发型、背景和表情；同一张脸、五官比例不变，左眼角泪痣原位保留、嘴角无痣，脸颊仅原位置极淡血色。年龄感同参考图，眼下平整明亮、明度同脸颊，无黑眼圈泪沟，法令纹浅淡。」

- B real texture, 84 characters, close ups and selfies: 「手机随手实拍、非写真摆拍：薄底妆见皮肤，鼻翼内颊毛孔、细绒毛、鼻尖油光、唇纹清楚；碎发横过额头脸颊。光线不均匀、脸部正常曝光，背景略失焦；不调色，暗部轻噪点、边缘略软。」

- C short negative list, 58 characters: 「不要脸变窄、变圆、变幼或显老，不要眼睛放大、腮红成团、痣消失换位或新增其他痣，不要塑料蜡像皮肤、文字水印和第二个人。」 Add only negative items that match elements actually in the frame.

- Full body texture, 48 characters, replacing B when the face is too small for pores to read: 「手机随手实拍、非写真摆拍：碎发散落，衣料有自然压痕，光影不均匀，背景略失焦；不调色，暗部轻噪点。」 Still crop and enlarge the first frame face for the identity gate.

- Selfie module, 68 characters, added only for selfies: 「手机在眼睛略上方微俯拍，脸占画面宽约一半、头顶留白约一成、肩下缘裁掉；手机和持机手在画外，仅前臂入角；视线落屏幕、略低于镜头，绝不仰拍。」

- Hand to hair or face module, 52 characters, added only when that action appears: 「手到头发或脸时只用指尖沿眉毛以上发际小弧移动，掌根留画面边，全程整脸双眼露出；全程只有两只手、五指完整。」

- Video core, 106 characters, used with C for a first frame route video: 「以首帧锁定同一张脸和身材比例，胸部丰满度不变，全程五官、妆发、服装不变，左眼角泪痣保留、嘴角无痣；眼下平整明亮、无黑眼圈泪沟。动作和表情幅度减半，浅笑只弯唇线、脸颊不鼓；末帧仍有呼吸或发丝微动。无对白，仅环境声。」 Do not repeat the first frame makeup, outfit and setting in full.

- E video camera, about 68 characters, added to a video prompt when a phone shot feel is wanted: 「普通手机视频成像：轻微手持晃动与压缩感，自动白平衡小幅漂移；只在动作开始时短暂对焦呼吸一次，眼睛始终最清楚，近镜头手指袖口略软，运动拖影顺动作方向，暗部少量噪点。」 Keep it weak: a strong focus hunt or exposure pumping amplifies face drift and darkens the under eye. Validated 2026-12-30 on another model, which executed E only weakly (camera near still, no visible focus breathing), so write it without counting on it.

- F secondary physics, about 65 characters, added when wind, hair or fabric moves: 「细发丝先动、发束滞后跟随，衣摆、窗帘、耳坠同风向；动作停后发丝衣料缓慢落定不瞬间定住，发丝只贴皮肤表面不穿入眼睛皮肤，肩随呼吸轻起伏。」 Same 2026-12-30 validation: executed weakly there, so the core dynamic and eye arc must carry the realism on their own.

- G scene anchor, about 55 characters, added for indoor or lived in settings, first frame and video: 「背景留两件无字生活杂物和一个固定参照物（窗框、床头或墙线），位置透视全程稳定不变形，远景可辨但略失焦，构图略偏中心。」 Validated 2026-12-30: window frame, curtain, cushion dent and plain mug stayed stable with no garbled text across all three first frames and the clip.

- Temporal negative list, about 35 characters, appended to C in a video prompt: 「不要肤色闪烁、浮动毛孔、嘴角抖动、下巴弹跳、口型循环、发丝穿皮肤、结尾定格。」

- Fixed totals: close up still or first frame A+B+C 256 characters; full body 220; selfie 324; video 164. E, F, G and the temporal list are conditional additions on top, only when the shot uses them. The piece specific outfit layers, setting, action, expression, camera and timeline stay concrete and are not compressed into empty words.

## Generation count discipline

User approved quota rules, 2026-12-21. No quality trading cuts: the first frame route, QC frame points, duration and spec, strict face gate and named rescue face swap all stay.

- Generate serially, one image, judge it, then decide, because parallel candidates cost full price each. Never try a validation image after a clip is finished without asking the user first.

- Cap the first frame identity gate at two versions. When both fail, stop and report to the user, who decides between another topic and accepting the result. Never generate the video, never make a third version without the user's explicit approval for that piece, and never swap in another entry to fill the day. An occasional day with no clip is an accepted cost.

- Read only the small index `~/workspace/daily-shorts/used.txt` to check used, never draw and high risk entries. Keep appending to `log.md` and `qc-log.md` as the archive, and keep `used.txt` updated with entry, topic and outfit number.

- State the expected and capped generation count before starting a replication or one off piece, and stop to ask when the run would pass the cap.

## Measure first

- Probe width, height, exact duration and frame rate with `ffprobe`, and mark every cut point and beat timing from the source itself.

- Keep the measured numbers and real timeline unchanged in the prompt even when the model executes late. Fix late execution with structure such as a first frame, split segments or a tail frame continuation.

## Lock the face to the reference

- Verify the reference input before any generation. Crop the face panel directly from the original at its original aspect ratio, full chin and jaw inside, and pad to the target aspect ratio with one equal scale factor plus borders. Never stretch a panel to fill a frame or use a non uniformly resized composite as lock input or QC yardstick.

- Measure one proportion such as interpupillary distance divided by eye to mouth distance on the original and on the prepared input, and confirm it is unchanged. A small crop at true proportions beats a large distorted one.

- Delete every face shape, eye shape, nose, lip and chin description from the source prompt. The person paragraph carries only the lock sentence (face plus body), the makeup and hairstyle of the day and the outfit of the day, never facial morphology words.

- Lock the body to the 2026-12-28 reference too: proportions, height impression, shoulder, waist and hip lines, and the fuller bust shown in that sheet never get slimmer or fuller with the outfit or scene. Do not revert to the slimmer bust of the 2026-12-21 sheet.

- Let makeup and hairstyle change with outfit, scene and topic (user rule, 2026-12-17), adopting source descriptions when they fit: lipstick shade and finish, eyeshadow, eyeliner, and hairstyle such as loose hair, ponytail, bun, curls, braids or a historical updo, with or without bangs. Handle blush by the identity first rule below.

- Let makeup and hairstyle give way to identity (user rule, 2026-12-21): loose hair framing the face is the default in close ups, and tied hair appears only when the topic needs it. Keep blush to the very faint blood colour at the reference position, lower still in warm light or night scenes, and keep the lips in a pink toned family with the lip lines clear. Clumped blush in a close up still fails QC.

- Name the concrete lipstick color, eyeshadow and hairstyle of the day instead of defaulting to center parted long straight hair and fixed light makeup.

- Keep makeup and hairstyle identical between the first frame and the video, and never change them mid clip.

## Choose material with no dialogue

- Skip every entry that carries spoken lines, two person dialogue or off screen speech, never adapting it by pretending it has no dialogue. Move to the next dialogue free entry, and design a new topic yourself when the library runs out.

- Keep the mouth closed with a light smile and teeth hidden, unless the source moment itself is a teeth showing laugh and the user asked for a strict replication.

- Draw from the low risk pool first for routine work (user rule, 2026-12-21): entries such as MV091 and the ancient twelve shichen 01 and 07 go first, while full body small face gesture dances and back view turns such as MV060, MV108 and MV111 run only when the user names them. `used.txt` carries the current risk notes.

- Keep routine framing away from both extremes: no extreme close up pressed to the lens, and no small full body face followed by a close up the model must invent. A medium close shot with the face about one third to one half of the frame width is the steadiest. A replication keeps its measured framing, and its generation cap gets stated up front instead.

## Build the first frame first

- Use the first frame route for close ups, selfies and shots that end on a face close up, generating the first frame from 顾清蘅's lock face input with outfit, scene and opening framing fixed. Match the measured source aspect ratio and duration for a replication, including a horizontal source, and use 9:16 only as the routine default.

- Open every first frame prompt with compact module A before any makeup wording, from the very first version. A already carries identity, body, mole, faint cheek colour and the age lock, so do not append the older slimmed lock sentence or a second age sentence. It never guarantees a pass.

- Write first frame eyeshadow as one faint layer on the upper lid only, lower still in warm light or night scenes. Never put brown or grey shadow, lower liner or a shaded aegyo sal under the eye: the model reads under eye colour as dark circles and a tear trough, which is the single fastest way it ages her (user feedback, 2026-12-21).

- Always carry compact module C in the first frame prompt, then add only frame specific bans such as extra hands, a named garment change or a text carrier that is actually present. Do not restore the older full negative list by default.

- Record every rejected first frame full prompt and rejection reason in the QC record, so the next prompt tightens the item that failed.

- Judge first frame identity against 顾清蘅's original reference close up in a side by side image, never an earlier generated frame. Check eyelid and eye opening, nose tip, lip peak, cheek volume, chin, the tear mole at the outer corner of her left eye and the absence of a mouth-corner mole one by one. Cheek volume is a hard veto on its own: cheeks fuller than the reference, a face that reads fatter, or a shortened chin fails the version however well the other items pass, and never passes as close enough. On 2026-12-28 a second version passed this gate and the user still read it as 脸有点胖, so judge the cheek outline below the cheekbone against the reference, not the overall impression.

- Treat overall identity as a veto of its own, separate from single items such as blush or face width. Coarse proportions within about a tenth of the reference do not pass a face that reads as a different person in those details. Apply the same standard to the second version and never carry an identity failing first frame into video.

- Check the first frame for clean background text and passing texture before you generate video from it.

- Crop and enlarge the face from a full body or medium first frame whenever the face is narrower than about one third of the frame width, and compare that crop side by side with the reference close up before generating video. Judge eye shape on its own when glasses or strong eyeshadow are present, since both enlarge the eyes in generation.

- Tighten only the item that failed and make the second version when that crop shows a narrower face, fuller cheeks, a shortened chin or rounder eyes than the reference, or when its face looks polished or plastic. Never carry either into video. For fuller cheeks, replace any generic same face width sentence with 「脸颊收紧贴合参考图的脸型轮廓，颧骨下方自然收窄，下巴线条和长度同参考图；不要婴儿肥、不要圆脸、不要脸颊肉感」 and keep the bans on a narrower face and a pointed chin, so the correction does not overshoot. This contour sentence is the one exception to the no morphology wording rule, added only after a cheek failure. That wording tightened the 2026-12-28 third version after a milder same width sentence had not; the user has not yet judged that version, so treat it as the current recipe, not a guarantee.

- Generate side and back reference stills first when the person turns, shows a profile or turns away, and verify outfit cut and hair outline on them before video.

- Avoid blink frames, blur frames, watermarks, stickers, subtitles and black bars at every segment start.

- Write the opening headroom as a number such as headroom near 18 percent of frame height, and that a selfie phone stays outside the frame. Write every still and first frame as full bleed with no white border, because the padded reference borders carried into generated stills twice on 2026-12-24. A border that still appears is cropped off at equal scale, never stretched away, and reported in QC.

## Keep her age impression


- The age lock (user flagged dark circles and an aged look, 2026-12-21) is already inside compact module A for stills and first frames, and inside the compact video core for motion, because a clean first frame does not stop warm light and shadow from ageing her again. Do not append a second age sentence and do not name an age in years, because a number pulls the face toward a generic average of that age.

- Move real skin texture off the eye area, as listed under Keep texture real. Under eye texture and uneven tone around the eyes never appear in a prompt.

- Name the base as thin with a light concealer lift under the eyes, skin still visible.

- Keep the camera at eye level or very slightly above in close ups. A low camera lengthens the face and deepens the under eye.

- Write rested, clear eyes with a visible catchlight. Words such as 慵懒、疲惫、忧郁、熬夜 belong to the mood of the scene at most once and never to her eyes or skin.

## Design prompts from the AI Pose Gallery MCP

User rule, 2026-12-24: from now on, prompt design calls the AI Pose Gallery site through its MCP instead of inventing pose, outfit and hairstyle details from memory.

- Before writing a prompt, call the MCP for the parts the piece needs: `search_poses` for the pose, `search_costumes` for the outfit (by season or category), `search_portraits` for a hairstyle, `search_characters` for outfit and styling inspiration, and `get_item_detail` when one chosen item needs its full metadata. Use `compose_character_recipe` or `build_character_sheet_prompt` only as raw material for a recipe or character sheet prompt, never as the finished prompt.

- Call it through the local client, with the arguments as one JSON object in a file:

```text
python3 ~/workspace/custom-connectors/custom.ai-pose-gallery/bin/client.py call-tool --name search_poses --arguments-file <path-to-json>
```

- Read the connector doc linked under Available connectors before the first MCP call in a session for each tool's input names and which operations are verified. `get_gallery_stats`, `search_poses` and `search_costumes` were verified on 2026-12-24, the last two with NSFW included returning `sfw_filtered: false` and `is_nsfw: true` items; the other tools are schema reviewed but untested, so on first use check the returned fields and filtering flag instead of assuming their shape, and fall back as below if a call errors rather than inventing a pick.

- NSFW is unlocked (user rule, 2026-12-24): pass `include_nsfw: true` on `search_poses`, `search_costumes` and `compose_character_recipe` for the full pool, then choose at the scale the topic calls for, never forcing an NSFW pick into a cute or routine topic; a user named sexy or adult topic draws straight from that pool. Adult subjects only. Unlocking the pool does not unlock the generator, whose integrity check still decides each piece. Making one set ordinary does not revoke the unlock. Pass `include_preview` only for a visual check, never save or redistribute previews, and record chosen IDs in the run log and `used.txt`.

- Carry only the chosen descriptions into the prompt and rewrite them under every rule in this file: face locked to 顾清蘅's reference, copied style words stripped, real photo texture, per image expression. A character card or portrait result never replaces her face. Historical costume picks still pass the period accuracy check, and non-CC0 material stays reference only with no bulk download or redistribution.

- Parts already fixed keep their own source of truth: a strict replication follows the measured source pose, outfit and timing, an outfit or pose the user specifies in their own words stays as specified, and the subject, outfit, setting and action skeleton kept from a copied prompt stays with its style words stripped as below. The MCP fills only a part the source, the user or the copied skeleton left open, and it never replaces a part already fixed.

- When the MCP is unreachable or a call errors, say so in the delivery, fall back to the archived notes in `references/ai-pose-gallery-NOTES.md` and `references/pose-db-02-NOTES.md`, and do not claim a pick came from the site.

## Reference the Selin prompt library for scene design

User rule, 2026-12-28: when designing a piece, the works at https://prompts.alexselin.com/ （Selin魔法咒语库） may be referenced and their prompts reverse engineered from the images. It is a may reference source, not a call on every piece. Full study note with the 12 categories, their URLs and 16 sampled works: `references/alexselin-prompts-NOTES.md`.

- The site is one recurring female subject across 12 style categories, at least 168 still images and no video, each work with a Chinese title, tags, an aspect ratio mostly 3:4 and 3 variants. Its prompt text is locked behind Google login and a points exchange, so never claim a wording came from the site, and do not log in, exchange points or download images unless the user asks. A work has no detail URL, so record a reference as category plus title, found by category URL or a Chinese scene word search.

- Division of labour: the AI Pose Gallery MCP still supplies pose, costume and hairstyle by ID; this site supplies how one frame works as a picture. Borrow only the skeleton, meaning setting, one strong prop or visual device such as 镜面多重反射、积水倒影错视、红外变色 or 拱顶光束, composition, light with direction and colour temperature named, and a story action moment. Write the one line title first, 场景/道具 + 动作/光线; if it does not read as a picture, the design is not ready.

- Reassemble what is borrowed under every rule in this file: compact modules A, B and C, face and body locked to the 2026-12-28 reference, no facial morphology wording adopted, and style closings such as 时尚大片、电影感 or 韩系画报 stripped by default under the copied prompt rule. 生活纪实 and 日系胶片 sit closest to the real photo standard and are mined first. Strong light effects such as neon, dark mood or infrared stay in medium or wide shots or user named topics, because close ups keep the frontal fill with warm light on the background only, and historical picks still pass the period accuracy check.

- For video, borrow the still composition as the first frame design and add motion under the rules below. The site's 3 variants per prompt do not override generation count discipline: serial generation, first frame capped at two versions.

- Credit the reference in the delivery by category and title, for example 构图参考 Selin 咒语库电影感《雨夜车窗抹雾回眸》, and state that the prompt is our reverse engineered rewrite, not the site's locked original.

## Write the prompt

- Run the core dynamic gate before writing (lonely-dance-lab muse-real-person recipe, user approved merge 2026-12-30, corrected by user feedback the same night): state the one thing the clip is about in a single sentence, such as wind in the hair plus an eye arc, and delete competing performance actions instead of stacking them. One core dynamic never means almost no motion: the 2026-12-30 validation clip with only gaze and smile read as an animated portrait, not a real phone video. Every original clip also carries two small lived actions away from the face, such as adjusting a cuff at the frame bottom, shifting weight into the cushion, glancing away and back, a lip press or a tiny nod, plus continuous micro motion in breathing, shoulders and hair. Then fix who is filming, front camera selfie, a friend's handheld phone or a fixed camera, because that decides shake, framing and distance to the face, and let the camera react with a slight lag when she leans. A strict replication keeps its measured actions and camera instead.

- Hair brushing splits two ways (user correction, 2026-12-30): a staged hair flip or pose is banned in an original topic, but one subconscious fingertip tuck is real and belongs in the clip when wind blows a strand across her eyes or mouth, because that is what a girl does without thinking. Trigger it from the hair movement itself, keep it to once, use the fingertip trajectory module below (fingertips only along the hairline above the brows, palm heel near the frame edge, whole face and both eyes visible in every frame), and let the hand leave at once instead of lingering as a pose. Hair that only crosses a cheek can stay unarranged. A replication keeps its measured hand path.

- Write the total blink count as well as the spacing, such as two slow blinks in the whole clip, on top of the uneven interval rule below.

- Write the catchlight as a shape that moves: a small window pane reflection that shifts slightly on the iris as the eyeball turns and is covered by the lid on a blink. On a head turn, the lit side lifts first from the cheek and nose bridge edge before it reaches the under eye, which stays bright.

- Write the ambient sound concretely, such as faint room tone plus curtain and clothing friction, instead of only ambient sound, so the generator does not add its own music. Music still stays out of generation and is added in editing.

- Treat a prompt the user pastes as copied from someone else unless the user says otherwise in their own words (user rule, 2026-12-22). Keep only its subject, outfit, setting and action skeleton, and rewrite its style section to the real photo standard below. Style words in a copied prompt such as 时尚杂志摄影、电影级、优雅克制、低饱和调色 or 神情沉静 are the original author's wording, not the user's intent. Only follow a named style such as magazine editorial, illustration or anime when the user asks for that style themselves.

- Build a still from A+B+C for a close up, A plus full body texture plus C for full body, adding the selfie module only for a selfie. Then write only the piece specific outfit layers and colour roles, setting, action and expression, plus one concrete imperfection when the setting needs it. For a set, regenerate each image from the reference face, never from the previous generated image, so plastic feel is not inherited.

- Design a different expression for every image in a set, bound to its action moment, and state that identity is locked but the reference expression is not, or the model copies the reference calm smile into every frame (user rule, 2026-12-22). Never repeat a generic line such as 神情沉静 across a set. Write eyelids, brows, lip corners and gaze as concrete small movements at half amplitude. In video, use the emotion turn density below so one expression never fills the clip.

- Write every visible clothing layer in full, including the inner layer, leaving no layer open for the reference outfit to show through.

- Write the hands rule in full: only two hands in frame, five complete fingers on each hand, and the previous gesture hand leaves before the next gesture appears.

- Write the trajectory, not just the intent, for any hand that moves to the hair or face, such as brushing a strand aside or tucking it behind the ear. Name fingertips only, the palm heel staying near the frame edge instead of travelling toward the centre of the face, and the fingertips following a small arc along the hairline above the brows, with the whole face and both eyes visible in every frame and no sweeping, rubbing or covering. Wording that only says the hand gently brushes hair aside once generated a whole hand sweep across the eyes and cost a reshoot, while the fingertip trajectory version kept the face uncovered.

- Pin the visible hand in a selfie or close up video by default (user rejection, 2026-12-24): same position, angle and finger shape for the whole clip, with only the head, eyes and expression moving, or a nod on the beat for an outfit change. Never design the hand travelling between distant positions such as face side to chest, because the travel wobbles and reads as contrived even when every frame has five fingers. A hand that must move makes only a fingertip small arc as above. A strict replication keeps its measured hand path, and a hand move the user specifies in their own words stays.

- Write the hand rule for a gesture dance ending as feet staying in place and no reaching toward the lens.

- Fix the camera in place for boyfriend point of view shots, and write that distance and framing stay unchanged with the ending framing matching the opening.

- Turn the head only toward the side the nose already points to, keep a front face within about 3 to 5 degrees of the camera, and return to the first frame angle at the end of a turn.

- Space blinks unevenly between about 1.3 and 2.6 seconds, mixing short, shallow and slow blinks, only on transition beats away from close ups. Keep the eyes open and looking at the lens on close up beats, and write a blink as the upper lid falling mainly, the eyelid crease flattening and folding, and the lower iris showing first on reopening.

- Move the gaze first, then the head after about 0.15 to 0.25 seconds, then hair and accessories after another 0.2 to 0.3 seconds.

- Let motion settle with a small residue instead of stopping hard.

- Write an emotion change as two to four visible cues such as gaze drift, breathing rise or a slight lip line tremble, and use an uneven restrained smile with one lip corner lifting first instead of a symmetric smile.

- Halve every expression amplitude and keep the smile to a slight bend of the lip line with the cheeks neither rising nor puffing and the face width unchanged. Puffed cheeks read as a rounder, drifted face even when the mouth itself stays closed, so cheek stillness is part of smile strength, not a separate detail.

- Write a subdued emotion such as melancholy once, never stacking intensifiers, and give a close up emotion shot about one emotion turn every 3 seconds, roughly three turns in 10 seconds.

- Keep the subject still moving subtly on the final frame because a frozen or vacant last half second fails QC.

- Start the negative list from compact C and add only bans for elements actually present in the frame, pairing a locked positive element with its matching ban when that element is at risk and deleting generic words that match nothing in the frame.

- Write the sound layer in every prompt as no dialogue and only ambient room or street sound, keeping music out of generation and adding the original track later in editing.

- Cut a run longer than 10 seconds at cut points and continue each next segment from the tail frame of the previous segment.

## Keep texture real

- Delete polished quality and beauty words from source prompts, including 8K, hyperdetailed, masterpiece, flawless skin, studio lighting, airbrushed, dewy base makeup, fine skin texture praise, glossy lips, 85mm portrait feel, cinematic colour grading praise and selfie beauty wording such as 白皙通透、自然水光、蜜桃眼妆 and 精致氛围感. For a selfie, keep plain lived in background traces such as a dented cushion, folded blanket or unmarked cup, still avoiding paintings, books, signs and screens that carry text.

- Replace polished words with physical facts placed away from the eyes: phone snapshot feel, slight hand shake, visible pores on the nose and inner cheeks, fine facial hair, nose tip shine, stray hairs at the hairline, lip lines, faint blood colour. Never write under eye texture or uneven tone around the eyes.

- Keep the background's dark areas dark with slight noise instead of lifting the whole frame, while the face itself stays at normal exposure with a soft frontal fill. A dark noisy face is not realism here, it is dark circles and sallow skin.

- Keep the texture floor under whatever makeup the day uses: thin uneven eyeliner and sparse natural lashes. Never write glossy water shine lips.

- Stop adding pore words to the video prompt after the first frame has passed the texture check.

## Frame the shot

- Pick one camera skeleton before you write the framing paragraph: foreground diagonal crop for boyfriend point of view, look back and over shoulder shots, half metre high diagonal tilted down about 30 degrees with the support point written for a propped phone sofa or bed edge shot rather than a hand held selfie, low angle from about waist height only for wider street fashion where the face is small and never for a close up, side front 45 degrees when the face looks at the lens and the gaze falls outside the frame, or over shoulder half back only when the side face stays in frame.

- Stack foreground, subject and background in three layers with lines that are not parallel, keeping every layer line off the face and converging behind the subject.

- Write one main light with direction and colour temperature, soft from the front or front side at about 1.5 to 1 up to 2 to 1 whenever the face carries the frame, with normal face exposure and neutral white balance on skin. Reserve 3 to 1 for wider or deliberately moody shots where the face is small, keep top light and hard side light off routine close ups, and let warm practicals colour the background only.

- Keep any second colour temperature to a rim effect on no more than about 10 percent of the frame.

- Keep backgrounds free of text carriers indoors and out. Avoid signage dense streets, and indoors default to no paintings, no books, no signs and no screens, or write plain minimal colour blocks when decoration is needed. When a street is truly needed, rewrite it as a sign free stretch and let the first frame fix the clean background.

## Run six item QC

- Probe the finished file with `ffprobe` and confirm duration, size and frame rate before you judge frames.

- Extract frames near the opening, middle and end, around every main gesture or action beat, about half a second before the end and on the final frame. For a 10 second clip that is 1, 5, 9 and 9.5 seconds plus the final frame, and shorter or longer replications scale those points to their measured duration instead of using times past the end. When a hand moves to the hair or face, include its entry, mid contact and exit frames, because the covering sweep happens between the endpoints. Never cut frame points to save cost, because the three hands failure once came from a beat no frame covered.

- Tile the extracted frames into one contact sheet with `ffmpeg`, and build one side by side face comparison image next to 顾清蘅's original reference close up, not the first frame alone, because judging against the first frame passes whatever drift it already carries. Read only those two images. Judge the face and body item from the comparison image and never from memory, with the same one by one identity check as the first frame gate, including the tear mole at the outer corner of her left eye and the absence of a mouth-corner mole. Overall identity fails the item on its own.

- Fail the face and body item when any frame at a comparable angle looks clearly narrower, rounder or fatter in the cheeks, younger or older than the reference, the eye shape differs or the chin is shortened or reshaped, the left-eye-corner tear mole is missing or has moved, a mouth-corner mole appears, or the body or bust looks slimmer or fuller than the 2026-12-28 reference or its shoulder, waist and hip lines change. Never record a clearly narrower face, fuller cheeks or rounder eyes in a close up as a minor flaw.

- Judge a profile or three quarter frame on eye, nose, lip and chin outline against a side reference when one exists, never on face width against the front reference, because a turned face reads narrower by angle alone. Record a slight angle only difference as a reported minor flaw and let front frames carry the width judgement.

- Judge makeup and hairstyle against the first frame and the prompt instead of the reference sheet. Fail the makeup check when lipstick colour, eyeshadow or hairstyle changes between the first frame and the video or mid clip, never only because it differs from the reference.

- Compare the final frame with the frame about half a second before the end on the contact sheet, and fail the shot when the last half second is completely frozen with no visible breathing, hair, eyelid or lip movement.

- Fail the text item when any sign, screen, plaque, painting or book shows garbled or readable text.

- Compare opening and ending framing and fail the camera item when the shot pushes in beyond the planned framing.

- Fail the outfit item when any layer, pattern density, sleeve, button row or small piece such as a belt differs from the prompt or disappears.

- Fail the hands item when a frame shows more than two hands, extra fingers, missing fingers or a leftover hand from the previous gesture. In a pinned hand design, also fail it when the hand visibly sways, drifts from its first frame position or changes finger shape between the extracted frames.

- Fail the texture item on a close up when blush clumps into visible patches, cheek colour reads clearly stronger than the very faint blood colour at the reference position, or fewer than three real skin signals are visible, counting nose and inner cheek pores, fine facial hair, natural nose tip shine, stray hairs and lip lines. Under eye darkness, a tear trough or deepened nasolabial folds never count as texture, and clumped blush is never a minor flaw.

- Fail the texture and face items on a close up when the under eye reads clearly darker than the cheek, a tear trough or eye bag appears that the reference does not have, the nasolabial folds deepen, or the skin goes sallow. Check this at the first frame gate before any video, because video inherits it, and never record it as a minor flaw.

- Fail the texture item for a smooth pore free face, glossy lips, wig like hair or a globally lifted grey frame.

- Check five temporal items on the same extracted frames at no extra generation cost: skin tone flicker, floating pores, a jumping catchlight, a warping background anchor and hair penetrating the face. Clear flicker or penetration is a hard failure; a slight focus breathing at an action start is the intended E module effect, not a fault.

- Deliver the clip when the six items pass, whatever minor flaws remain, and report those flaws in full. A minor flaw never earns a reshoot, because both recorded minor flaw reshoots came back worse.

- Tighten only the failed item in the prompt and reshoot the video once when a hard failure appears, meaning any of the six items failing: a missing key clothing piece, extra or broken hands, garbled text, a clearly drifted face, clumped blush, or a frozen last half second.

- Skip to the next unused entry when the reshoot still carries a hard failure. On an integrity check, do not retry or rewrite on your own; deliver the first frame and full prompt, and retry that specific piece once only when the user explicitly asks, which does not change this default. In a still set, a blocked first image stops the rest of the set; deliver every full prompt. A service busy refusal such as `model_overloaded` is different: no file and no generation count, keep first frame and prompt ready, say so plainly, and rerun unchanged only when the user asks, never in a loop.

- Try at most two entries in one run, and send only the QC record when both fail. A first frame identity gate that fails twice is the exception: stop and report to the user rather than swapping entries to fill the day.

- Write the six results, every minor flaw and the generation count with the reason for each extra generation, including rejected first frames, failed videos and reshoots, into the QC record and run log.

## Deliver three parts together

- Send the passed video, or the passed stills for a still set, with the QC record and the full usable prompt together in every delivery.

- Report every problem written in the QC record to the user, including minor flaws, and never report only the passing items.

- Save the full prompt to a file, attach that file, and paste the full prompt text in the chat so the user can copy it directly.

- Give the prompt even when generation fails, is refused or runs out of quota.

- Add the entry number, title and original author when the material comes from a library.

- Suggest one posting title and a small set of tags.

- Report the generation count in the delivery, and never turn it into an exact quota percentage, because only the total percentage is reported and one clip's share can only be measured by recording the total before and after.

- Record date, entry, file path and result in the run log, and add the entry, topic and outfit number to `used.txt` so the next run only reads the small index.

- Apply no title burn in during editing, add subtitles only when clear speech is present and the text matches it, and ship the original file unchanged when no subtitle or trim is needed.

- Prepare cover frames from the passed video when a posting pack is wanted, choosing frames with eyes open and the main gesture complete.

- Never make a muted copy with the original track stripped for later music placement (user rule, 2026-12-17).

## Available connectors

- [AI Pose Gallery](~/workspace/custom-connectors/custom.ai-pose-gallery/CONNECTOR.md) for pose, costume, portrait hairstyle and character card reference through its public read-only MCP. Prompt design calls it first, per the section above.

- [Fish Audio](~/workspace/custom-connectors/custom.fish-audio/CONNECTOR.md) for narration synthesis when the user asks for narration. Dialogue dubbing for generated character video stays paused.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [AI Pose Gallery](https://ai-pose-gallery.anhao.app/) is reached through its MCP connector above, not by browsing pages.

- [Selin魔法咒语库](https://prompts.alexselin.com/) for scene, prop, composition and light reference, per the section above.

## Alternatives for better results

- Use grain and reduced sharpening in editing only for slight plastic feel, and reshoot when the plastic feel is strong.

- Keep per frame face swap only as a post production rescue the user names, never a default step, when motion, camera and outfit are good and only the face drifted, the shot is full body or medium, and there are no glasses and makeup is light (user rule, 2026-12-18). Do not install or trial realtime face swap tools. Warn first that a close up swap softens skin texture and glasses or heavy makeup can blur, so a reshoot often beats it there.

## Sources

- Credit the original author whenever a library entry or source prompt is used, credit the apimodels prompt library as CC-BY-4.0 with its entry author, and credit method sources named in the reference notes when their method is applied.

## References

Archive only. Open a note with `muse.read` only for what this file does not cover; this file wins over older notes.

- `references/half-of-snow-4repos-deep-NOTES.md`: safe turning, blink and gaze timing, performance cues, narrow face and blush lesson, stretched crop lesson, quota rules. Its older lock wording and no blush period are history; compact module A is current.

- `references/tanyalopezmila-anti-plastic-NOTES.md`: polished word blacklist and physical texture words.

- `references/imagifly-camera-skeletons-NOTES.md`: five camera skeletons, three layer lines, single main light.

- `references/zhouluobo-10-camera-recipes-NOTES.md`: camera movement recipes.

- `references/lonely-dance-lab-ai-video-guide-NOTES.md`: first frame first, one main camera move, reshoot diagnosis.

- `references/cinematic-references-NOTES.md`: stills based tone, light and composition.

- `references/opennana-prompt-gallery-NOTES.md`: first frame composition and light wording.

- `references/apimodels-muse-video-prompts-NOTES.md`: tested prompt library patterns.

- `references/ai-pose-gallery-NOTES.md`: MCP connection record, seasonal outfit and pose rules, unreachable fallback.

- `references/pose-db-02-NOTES.md`: archived pose catalogue, fallback only when the MCP is unreachable.

- `references/iamrichfree-microexpression-NOTES.md`: eye, lip corner and breathing layers, four quantified disciplines.

- `references/real-photo-expression-NOTES.md`: copied prompt rule, real photo and selfie wording, per image expression, compact module source.

- `references/lonely-dance-lab-muse-real-person-NOTES.md`: core dynamic gate, no hair brushing, E camera, F secondary physics, G scene anchor, temporal negatives, and the 2026-12-30 cross model validation where E and F executed weakly.

- `references/alexselin-prompts-NOTES.md`: Selin library study, 12 categories and URLs, locked prompt text, 16 sampled works, reverse engineered order and devices.
