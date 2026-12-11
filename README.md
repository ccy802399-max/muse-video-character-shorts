# muse-video-character-shorts

用 Muse Video 批量生产 9:16 人物短视频的 Agent Skill：一套在真实日更里跑出来的完整流水线——定妆图锁脸、提示词硬规则、五项质检、Concat MCP 后期剪辑。

An agent skill for producing 9:16 character short videos with Muse Video at daily cadence: character-sheet face locking, battle-tested prompt rules, a five-point QC gate, and automated post-production via Concat's MCP server.

## 这是什么

做 AI 角色短视频最容易翻的车就那么几类：换脸、服装穿帮、三只手、招牌乱码、表情过头、推镜越界。这个 skill 把每天一条 10 秒人物视频的完整流程写成可执行清单：

- **锁脸**：9:16 定妆参考图（面部特写+全身拼版）+ 锚点逐字复用，同一角色天天出镜不换脸。
- **提示词硬规则**：每一层衣服写死、情绪写轻、闭唇笑、手部写死句、构图写数字、手机不入画、完整性检查跳过不重试——每条都对应一次真实翻车。
- **五项质检**：脸/文字/推镜/服装/手，抽帧覆盖动作主拍点，不过不发；失败只收紧一项重拍一次。
- **后期剪辑**：用 [Concat](https://github.com/jub0t/Concat) 的 MCP 接口自动拼接、加字幕、转场、导出；超过 10 秒多段拼接，不烧标题、有人声才加字幕。
- **交付三样**：成片 + 质检记录 + 完整提示词，缺一不算交付。

## 怎么用

把 `SKILL.md` 放进你的 agent 的 skills 目录（或直接把全文喂给 agent），然后让它按流程出片。后期剪辑需要本机装有 Concat（[Releases](https://github.com/jub0t/Concat/releases) 下载对应系统安装包，不要编译源码），驱动脚本在 `scripts/concat_mcp.py`：

```bash
# 查 Concat MCP 工具与 schema
python3 scripts/concat_mcp.py tools
python3 scripts/concat_mcp.py tools project_create clip_add export_start

# 在一次会话里跑一个剪辑 job（JSON 数组：[{"tool": ..., "args": {...}}, ...]）
python3 scripts/concat_mcp.py run job.json
```

Concat binary 路径默认取环境变量 `CONCAT_BIN`，其次是 PATH 里的 `concat`。无 GPU 的机器导出报 `no GPU or software renderer` 时，装 Mesa lavapipe 驱动（Ubuntu：`sudo apt install mesa-vulkan-drivers`）。

## 结构

```
SKILL.md                  技能本体（流程、规则、质检、速查表）
scripts/concat_mcp.py     Concat MCP 驱动客户端（stdio JSON-RPC）
LICENSE                   MIT
```

## 参考与鸣谢

- 爆款视频复刻的「先量硬数再写提示词」思路来自 @lievancool 的复刻方法论。
- 提示词选材可参考 [apimodels/muse-video-prompts](https://github.com/apimodels/muse-video-prompts)（CC-BY-4.0，引用请署名）。
- 后期剪辑基于 [jub0t/Concat](https://github.com/jub0t/Concat)（AGPL-3.0）及其 MCP 接口。

## 许可

MIT
