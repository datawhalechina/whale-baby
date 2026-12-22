# P03 · DSH 与 WorkBuddy 安装验证

被测版本为 commit `690bd29` 的三个技能：`whale-baby` 0.1.0（总控）、`whale-baby-learning` 1.2.0（L01）、`whale-baby-activities` 0.1.0（L02）。L03 `whale-baby-contribution` 还是占位符，不在被测版本内。以下是 2026-12-19 在 DSH 0.3.0-rc.4（WSL2 Ubuntu 24.04）和 WorkBuddy 桌面端上的开发自测。

只覆盖安装、加载、启停和路由，不含回答质量。功能评测（黄金问题集、触发、事实、规则评分）另见 `templates/evaluation-record.md`。

## 安装

DSH 用 `npm install -g @deepseek-ai/dsh@0.3.0-rc.4` 安装，在仓库根目录执行 `dsh web`，默认地址 `http://127.0.0.1:3080`。它的文件系统 provider 扫描 `<项目根>/.agents/skills`、`~/.agents/skills` 等目录下的一层 `SKILL.md`。

WorkBuddy 按官方入口「专家·技能·连接器 → 技能 → 添加技能」安装；这次是把技能目录从 `.agents/skills` 复制到 `~/.workbuddy/skills`。

| 客户端 | 位置 |
| --- | --- |
| DSH | `~/.agents/skills/whale-baby*` |
| WorkBuddy | `~/.workbuddy/skills/whale-baby*` |
| 仓库源 | `.agents/skills/`，DSH 项目级扫描根也会扫到 |

三个技能在两端都装进了官方路径。安装副本的 `SKILL.md` 与仓库源 MD5 一致。

| 技能 | 文件 | 参考 | 脚本 |
| --- | --- | --- | --- |
| whale-baby | 2 | 1 | 0 |
| whale-baby-learning | 30 | 19 | 10 |
| whale-baby-activities | 3 | 2 | 0 |

## 加载和启停

DSH：`dsh web --dump-config` 里有 `dsh-skill`、`dsh-skill-filesystem`、`dsh-client-ui-skill`，provider 挂在 agent preset 层。三个技能 frontmatter 的 `name` 为 kebab-case，`description` 存在，目录是一层 bundle，符合发现规则。配好 API Key 后，输入框打 `/` 能看到三个技能，`/whale-baby` 能加载总控。

DSH 的技能级启停只有 frontmatter 的 `disable-model-invocation` 和 `user-invocable` 两个键，不写默认 `true`。三个技能都没写，默认启用；`/whale-baby` 能手动调用，说明 user-invocable 通道有效。要整体关掉，得在 profile 的 `cordis.yml` / patch 里写组件级 `disabled: true`。DSH 没有设置页的技能开关。

WorkBuddy：三个技能在会话的技能清单里可见，通过官方 Skill 加载通道能读到总控和 L01 的正文。启停开关在设置页，状态记在用户全局配置里，多端同步，不改 `SKILL.md`。本次在新会话里试过开关：关掉后不再参与调用，重新打开即恢复。

## 路由

总控 `whale-baby/SKILL.md` 的 description 声明了三个子技能，路由表三行和技能名一一对应，没有错位。已完成的子技能 description 都写明，泛问或混合意图交回总控。

### DSH

2026-12-19 在 Web UI 输入了三条：

| 输入 | 回答 | 路由 |
| --- | --- | --- |
| `我现在想参与社区活动` | 列出组队学习、开放活动、训练营，追问具体场次 | L02 |
| `/whale-baby 你好` | 返回三类能力指引 | 手动调用总控 |
| `学习导航` | 追问学什么、基础、时间预算、目标 | L01 |

展开「已调用工具」还能看到：

- `/whale-baby 你好` 的上下文注入顺序是 `runtime-context` → `skill-catalog` → `whale-baby` → `time-context`。
- `学习导航` 的思考写着「The user is asking for learning navigation, which falls under the `whale-baby-learning` sub-skill. Let me load that skill first.」，后面是工具行 `加载技能 · whale-baby-learning`。

### WorkBuddy

先在新会话里确认了三个被测技能可见、设置页开关切换正常。随后开了一个没有对话历史的子会话，只发「学习导航」三个字，没带别的提示。子会话自己调用了 `functions.Skill`（`skill="whale-baby-learning"`），接着读了 `references/five-questions.md`、`output-format.md`、`direction-explorer.md` 三张知识卡，然后问「想先做出什么 / 每周几小时」。子会话的上下文里有 `<available_skills>` 清单，39 项，含三个被测技能。

## 两端对照

| | DSH | WorkBuddy |
| --- | --- | --- |
| 输入 | `学习导航` | `学习导航` |
| 工具行 | `加载技能 · whale-baby-learning` | `functions.Skill(skill="whale-baby-learning")` |
| 知识卡 | 没展开 | `five-questions.md`、`output-format.md`、`direction-explorer.md` |
| 追问 | 学什么 / 基础 / 时间预算 / 目标 | 想先做出什么 / 每周几小时 |
| 技能目录 | `skill-catalog` | `<available_skills>` 39 项 |
| L02 路由 | 行为级通过 | 未单独测 |
| 启停 | frontmatter，`/` 手动调用 | 设置页开关 |
| 安装一致性 | MD5 一致 | MD5 一致 |

两端 L01 的路径一样：自然语言输入之后，模型自己选了子技能并加载。差别只在客户端给工具起的名字，以及 WorkBuddy 这边能看到读了哪几张知识卡。DSH 多测了一条 L02，WorkBuddy 的 L02 没有单独测。

## 遗留

- DSH 没有设置页的技能开关，技能级启停只能改 frontmatter，或者改 profile 里的配置行。
