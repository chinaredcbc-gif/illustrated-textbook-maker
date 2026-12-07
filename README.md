# 图文课本机 Illustrated Textbook Maker

把任何课程、链接、PDF、文档或视频，变成**在页面里就能学完、还能动手练完**的图文课本——或者一份**照着做就能把项目做出来**的傻瓜式流程。一个给 AI 助手用的 Skill（技能包），当前版本 v4.0.0。

> **In English:** *Illustrated Textbook Maker* is an AI-agent skill that turns any course, link, PDF, document or video into a self-contained illustrated textbook that actually teaches on the page — or, for project tutorials, into a foolproof step-by-step flow (do this → paste this prompt → done when…) with the textbook as its reference appendix. Video sources are transcribed first with timestamps; prompts, code and settings shown in the source are extracted verbatim into an asset appendix, each with a confidence grade and a paste-ready "usable" version. Every delivery is a single self-contained HTML file that must pass automated content checks (16 items per chapter, 6 per flow) and a whole-package check before it counts as done. Pure Python standard library, no dependencies.

## 它解决什么问题

- 资料看着懵、点进去全是外链跳转，永远学不到手
- 看着懂了，一动手就不会——没有能跑的练习
- 视频里一闪而过的提示词、代码、设置，看过就丢，再也找不回来
- 教程课本写得又厚又密，不知道重点在哪
- 做好的文件发给别人，点什么都没反应（链接指向对方没有的文件）

## 三种模式

| 模式 | 什么时候用 | 产物 |
|---|---|---|
| **流程模式**（v4 主推） | 项目教程、跟做类视频/文章 | 编号步骤页：每步一句话做什么 + 可直接粘贴的提示词 + 完成标准，自带打勾；课本退为查细节的附录 |
| **单章模式** | 一个知识点、一份短材料 | 一章课本：知识图 + 白话讲解 + 完整例子 + 动手练习 + 易懵点 + 过关检查 |
| **整本模式** | 一整套课、系统学习路线 | 三级编号目录树（一课一点）+ 每课完整课本 + 上一课/下一课 + 打勾进度 |

三条贯穿所有模式的硬规则：**视频先转录**（带时间戳的转录稿和课本放在一起，转不了必须写明卡在哪，不许默默用画面代替）；**资产逐字提取**（原文里的提示词/代码/设置回原文件逐字收进资产附录，标出处和可信度，并配一份清好标记、可直接粘贴的可用版）；**交付过整本检查**（成品是单个 HTML 文件，锚点逐个有目标、零外部请求，检查不过不许交付）。

## 安装

把整个 `illustrated-textbook-maker` 文件夹复制到你的 AI 工具的 skills 目录即可，例如：

- Claude Code：`~/.claude/skills/illustrated-textbook-maker/`
- 其他支持 SKILL.md 规范的 Agent 工具：放到它文档指定的 skills 目录

脚本只用 Python 3 标准库，无需安装任何依赖。

第一次使用前，建议先填 `references/learner-profile.md`（认人档案模板）：写上你的程度、密度上限和你最熟的领域，课本会按你的情况选类比和例子。文件里附了一份填好的虚构示例可参考。

## 怎么用

对你的 AI 助手说，例如：

- “把这门课给我讲成课本” + 给出链接、文件或主题
- “把这个视频转成流程，照着教我做这个项目” + 给出视频
- “把这套课做成一本书” + 给出整套材料

给视频时，产物旁边会多一份带时间戳的转录稿文件。

## 目录结构

```
illustrated-textbook-maker/
├── SKILL.md            主手册：触发条件、铁律、三种模式、工作流
├── skill.yaml          技能元信息
├── references/         12 份知识库（章节蓝图、流程模式、交付检查、资产提取、
│                       认人档案模板、练习层、素材处理、验收表等）
├── templates/          章节 / 整本 / 流程三种 spec 示例（JSON）
├── scripts/
│   ├── build_textbook.py   课本 spec → 单文件 HTML
│   ├── build_flow.py       流程 spec → 单文件 HTML
│   ├── check_textbook.py   单课验收（16 项）
│   ├── check_flow.py       流程验收（6 项）
│   └── check_book.py       整本交付验收（4 项，FAIL 不许交付）
└── examples/           完整示例（spec + 生成的 HTML）
```

## 自己跑一遍验收脚本

```bash
cd illustrated-textbook-maker

# 课本示例：应 16/16
python3 scripts/build_textbook.py examples/agent-loop-v4.spec.json /tmp/agent-loop-v4.html
python3 scripts/check_textbook.py /tmp/agent-loop-v4.html

# 流程示例：应 6/6，整本检查应 4/4
python3 scripts/build_flow.py examples/flow-mini.spec.json /tmp/flow-mini.html
python3 scripts/check_flow.py /tmp/flow-mini.html
python3 scripts/check_book.py /tmp/flow-mini.html
```

`examples/` 里的旧版本示例（v1–v3）保留着，是为了演示验收尺子如何随版本变严：例如 v3 示例在 v4 验收下是 15/16，只差第 16 项“资产可用版”。

## 版本简史

- **v4.0.0**：双模式（项目教程默认流程先行、课本作附录）+ 整本交付检查 + 资产卡可用版；单课验收 15 → 16 项
- **v3.0.0**：转录前置硬规则 + 资产逐字提取层；验收 12 → 15 项
- **v2.0.0**：整本模式 + 强制练习层 + 认人档案；验收 7 → 12 项
- **v1.0.0**：单章课本，验收 7 项

## License

MIT，见 [LICENSE](LICENSE)。
