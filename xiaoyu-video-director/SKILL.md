# Xiaoyu Video Director

- Produce one 10 second vertical short video at 720 by 1280 and 24fps, or replicate a source image or video at its measured timing.

- Lock the face to the supplied reference sheet and change only the outfit and scene the task asks for.

- Read the matching files in `references/` before you write any prompt.

- Treat notes that only sit on disk as unused.

- Put every method you rely on into the prompt or the task text for that run.

## Measure first

- Measure the source before you write words for it.

- Probe width, height, exact duration and frame rate with `ffprobe`.

- Mark every cut point and the beat timing from the source itself.

- Keep the measured numbers unchanged when you adapt the prompt.

- Write the real timeline into the prompt even when the model executes late.

- Fix late execution with structure such as a first frame, split segments or a tail frame continuation.

## Lock the face to the reference

- Delete every face shape, eye shape, nose, lip and chin description from the source prompt.

- Never repeat facial morphology words in the person paragraph.

- Write only the lock sentence, the hair structure and the outfit of the day in the person paragraph.

- Use this lock sentence for the first frame route: 「用首帧锁定同一张脸的骨相、脸型、眼距、眉形、眼型、鼻形、唇形，五官比例全程不变，不重新设计长相，具体特征全部以首帧为准。」

- Keep outfit layers and hairstyle structure because the reference does not decide those.

- Treat the older replication templates that repeat a face description word for word as overridden by this rule.

- Treat any older advice to dub dialogue later with a lip sync tool as overridden by the dialogue rule below.

## Choose material with no dialogue

- Skip every entry that carries spoken lines, two person dialogue or off screen speech.

- Do not adapt a dialogue entry by pretending it has no dialogue.

- Move to the next dialogue free entry when a chosen entry turns out to carry dialogue.

- Design a new topic yourself when the library of dialogue free entries runs out.

- Record the new topic in the run log so it is not drawn again.

- Keep the mouth closed with a light smile in generated shots.

- Keep the teeth hidden unless the source moment itself is a teeth showing laugh and the user asked for a strict replication.

- Pick the outfit of the day at random by season from the standard outfit collection when no outfit is fixed by the source.

- Record the outfit number in the run log so the same outfit is not drawn twice.

- Check any historical outfit against period accuracy before use.

## Build the first frame first

- Use the first frame route for close ups, selfies and shots that end on a face close up.

- Generate the 9:16 first frame from the reference sheet with the outfit, scene and opening framing fixed.

- Check the first frame for the same person, clean background text and passing texture before you generate video from it.

- Regenerate the first frame when its face looks polished or plastic.

- Never carry a polished face into video because the video inherits it for the whole clip.

- Generate side and back reference stills first when the person turns, shows a profile or turns away.

- Verify outfit cut and hair outline on those stills before you generate video.

- Avoid blink frames, blur frames, watermarks, stickers, subtitles and black bars at every segment start.

- Write the opening headroom as a number such as headroom near 18 percent of frame height.

- Write that a selfie phone stays outside the frame when the shot is a selfie.

## Write the prompt

- Write every visible clothing layer in full, including the inner layer.

- Leave no layer open for the reference outfit to show through.

- Write the hands rule in full: only two hands in frame, five complete fingers on each hand, and the previous gesture hand leaves before the next gesture appears.

- Write the hand rule for a gesture dance ending as feet staying in place and no reaching toward the lens.

- Fix the camera in place for boyfriend point of view shots.

- Write that distance and framing stay unchanged and the ending framing matches the opening framing.

- Turn the head only toward the side the nose already points to.

- Keep a front face within about 3 to 5 degrees of the camera.

- Return to the first frame angle at the end of a turn.

- Space blinks unevenly between about 1.3 and 2.6 seconds and mix short, shallow and slow blinks.

- Keep the eyes open and looking at the lens on close up beats.

- Put blinks only on transition beats away from close ups.

- Write a blink as the upper lid falling mainly, the eyelid crease flattening and folding, and the lower iris showing first on reopening.

- Move the gaze first, then the head after about 0.15 to 0.25 seconds, then hair and accessories after another 0.2 to 0.3 seconds.

- Let motion settle with a small residue instead of stopping hard.

- Write an emotion change as two to four visible cues such as gaze drift, breathing rise or a slight lip line tremble.

- Use an uneven restrained smile with one lip corner lifting first instead of a symmetric smile.

- Keep the smile strength low and the lips closed.

- Write a subdued emotion such as melancholy once and never stack intensifiers on it.

- Give a close up emotion shot about one emotion turn every 3 seconds, roughly three turns in 10 seconds.

- Halve every expression amplitude: write a slight lip corner lift, never a radiant smile.

- Cap cheek colour at a barely visible flush in the positive wording, and always ban blush clumping into patches in the negative list.

- Keep the subject still moving subtly on the final frame; a frozen or vacant last half second fails QC.

- Build the negative list from elements actually present in the first frame.

- Pair every locked positive element with its matching negative ban.

- Delete generic negative words that match nothing in the frame.

- Write the sound layer in every prompt as no dialogue and only ambient room or street sound.

- Keep music out of the generation prompt and add the original track later in editing.

- Cut a run longer than 10 seconds at cut points and continue each next segment from the tail frame of the previous segment.

## Keep texture real

- Delete polished quality words from source prompts, including 8K, hyperdetailed, masterpiece, flawless skin, studio lighting and airbrushed.

- Delete polished Chinese beauty words from source prompts, including dewy base makeup, fine skin texture praise, glossy lips, 85mm portrait feel and cinematic colour grading praise.

- Replace polished words with physical facts such as a phone snapshot feel, slight hand shake, visible pores, fine facial hair, natural shine on the nose, uneven skin tone, stray hairs, fine under eye texture and a faint blood colour.

- Name one concrete light source with its direction and colour temperature.

- Keep dark areas dark with slight noise instead of lifting the whole frame.

- Downgrade makeup to thin base that still shows skin, matte lips with lip lines, thin uneven eyeliner and sparse natural lashes.

- Stop adding pore words to the video prompt after the first frame has passed the texture check.

## Frame the shot

- Pick one camera skeleton before you write the framing paragraph.

- Use a foreground diagonal crop for boyfriend point of view, look back and over shoulder shots.

- Use a half metre high diagonal shot tilted down about 30 degrees for sofa and bed edge selfies and write the support point the subject rests on.

- Use a low angle shot from about waist height for street fashion shots.

- Use a side front 45 degree shot when the face looks at the lens and the gaze falls outside the frame.

- Use an over shoulder half back shot only when the side face stays in frame.

- Stack foreground, subject and background in three layers with lines that are not parallel.

- Keep every layer line off the face and let the lines converge behind the subject.

- Write one main light with direction and colour temperature.

- Keep the main to fill ratio near 3 to 1.

- Keep any second colour temperature to a rim effect on no more than about 10 percent of the frame.

- Avoid signage dense streets unless the first frame fixes a clean background with no readable signs.

## Run six item QC

- Probe the finished file with `ffprobe` and confirm duration, size and frame rate before you judge frames.

- Extract frames at 1, 5 and 9 seconds and at every main gesture or action beat.

- Build a side by side comparison image of the extracted face frames next to the reference face.

- Judge the face item from that comparison image and never from memory.

- Fail the face item when any frame looks rounder, younger, different in eye shape or different in chin shape.

- Fail the text item when any sign, screen or plaque shows garbled or readable text.

- Compare opening and ending framing and fail the camera item when the shot pushes in beyond the planned framing.

- Fail the outfit item when any layer, pattern density, sleeve, button row or small piece such as a belt differs from the prompt or disappears.

- Fail the hands item when a frame shows more than two hands, extra fingers, missing fingers or a leftover hand from the previous gesture.

- Fail the texture item on a close up when fewer than three real skin signals are visible.

- Count pores, fine facial hair, natural nose shine, uneven skin tone, under eye texture, stray hairs and lip lines as real skin signals.

- Fail the texture item for a smooth pore free face, glossy lips, wig like hair or a globally lifted grey frame.

- Tighten only the failed item in the prompt and reshoot once.

- Skip to the next entry when the reshoot still fails or generation hits an integrity check.

- Try at most two entries in one run.

- Write the six results and every minor flaw into the QC record.

## Deliver three parts together

- Send the passed video, the QC record and the full usable prompt together in every delivery.

- Save the full prompt to a file and attach that file.

- Paste the full prompt text in the chat so the user can copy it directly.

- Give the prompt even when generation fails, is refused or runs out of quota.

- Never report only a failure without the prompt.

- Add the entry number, title and original author when the material comes from a library.

- Suggest one posting title and a small set of tags.

- Record date, entry, file path and result in the run log.

- Apply no title burn in during editing.

- Add subtitles only when clear speech is present and the text matches it.

- Ship the original file unchanged when no subtitle or trim is needed.

## Available connectors

- [Fish Audio](~/workspace/custom-connectors/custom.fish-audio/CONNECTOR.md) for narration synthesis when the user asks for narration. Dialogue dubbing for generated character video stays paused.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [AI Pose Gallery](https://ai-pose-gallery.anhao.app/) for seasonal outfit and pose reference. Carry only the chosen outfit number and description into the prompt. Verify the outfit is in the standard collection before use and keep historical outfits within period accuracy.

## Alternatives for better results

- Reshoot with only the failed paragraph tightened when one QC item fails and the rest matches the plan.

- Switch to the next dialogue free entry when a reshoot fails or an integrity check stops generation.

- Fix a signage heavy scene with a verified clean first frame instead of relying on negative words alone.

- Use grain and reduced sharpening in editing only for slight plastic feel, and reshoot when the plastic feel is strong.

## Sources

- Credit the original author whenever a library entry or a source prompt is used.

- Credit the apimodels prompt library as CC-BY-4.0 and name its entry author in the delivery.

- Credit the method sources named in the reference notes when their method is applied.

## References

- Open `references/half-of-snow-4repos-deep-NOTES.md` with `muse.read` for safe turning, blink timing, the gaze lag chain, performance cues, uneven smiles and camera defect words.

- Open `references/tanyalopezmila-anti-plastic-NOTES.md` with `muse.read` for the polished word blacklist and physical texture words.

- Open `references/imagifly-camera-skeletons-NOTES.md` with `muse.read` for the five camera skeletons, three layer lines and single main light rules.

- Open `references/zhouluobo-10-camera-recipes-NOTES.md` with `muse.read` for camera movement recipes.

- Open `references/lonely-dance-lab-ai-video-guide-NOTES.md` with `muse.read` for first frame first, one main camera move per segment and reshoot diagnosis.

- Open `references/cinematic-references-NOTES.md` with `muse.read` for stills based tone, light and composition reference.

- Open `references/opennana-prompt-gallery-NOTES.md` with `muse.read` for first frame composition and light wording reference.

- Open `references/apimodels-muse-video-prompts-NOTES.md` with `muse.read` for the tested prompt library patterns.

- Open `references/ai-pose-gallery-NOTES.md` with `muse.read` for seasonal outfit and pose reference rules.

- Open `references/pose-db-02-NOTES.md` with `muse.read` for the pose catalogue used when the user gives no pose number.

- Open `references/iamrichfree-microexpression-NOTES.md` with `muse.read` for the eye, lip corner and breathing layers and the four quantified disciplines merged 2026-12-17.
