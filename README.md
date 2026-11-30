# Datawhale 鲸宝 · Whale Baby

Agent Skills for AI learning and community engagement.

鲸宝将 Datawhale 的开源学习资源、社区活动与贡献机会封装为 AI 客户端可调用的 Skills，提供有出处、有下一步的学习与社区参与指引。

采用 [Agent Skills](https://agentskills.io/specification) 标准，第一期面向 DSH 与 WorkBuddy。

## 核心能力

| 编号 | Skill                                              | 核心能力                               |
| ---- | -------------------------------------------------- | -------------------------------------- |
| L01  | [学习导航](.agents/skills/learning-navigation/)    | 学习方向、课程推荐、学习路线与行动建议 |
| L02  | [社区活动](.agents/skills/community-activities/)   | 社区介绍、活动推荐与参与指引           |
| L03  | [社区贡献](.agents/skills/community-contribution/) | 贡献机会、能力匹配与贡献指引           |

## 仓库结构

```text
whale-baby/
├── .agents/skills/
│   ├── learning-navigation/
│   │   ├── SKILL.md
│   │   └── references/
│   ├── community-activities/
│   │   ├── SKILL.md
│   │   └── references/
│   └── community-contribution/
│       ├── SKILL.md
│       └── references/
├── templates/
│   ├── SKILL.md
│   ├── knowledge-card.md
│   └── evaluation-record.md
├── docs/
└── README.md
```

`.agents/skills/` 为 Skill 源码目录，各 Skill 独立组织；`templates/` 提供开发参考，不参与安装与打包；`docs/` 存放项目文档与评测资料。

## 开发指南

| 环节       | 开发参考                                               | 内容                                                  |
| ---------- | ------------------------------------------------------ | ----------------------------------------------------- |
| 知识整理   | [knowledge-card.md](templates/knowledge-card.md)       | 在对应 `references/` 中按主题整理知识，记录出处与时效 |
| Skill 编写 | [SKILL.md](templates/SKILL.md)                         | 完善业务指令、判断流程、知识引用、输出与边界          |
| 测试评估   | [evaluation-record.md](templates/evaluation-record.md) | 使用真实问题自测，记录结果并迭代                      |

### 知识与指令

`SKILL.md` 定义 Skill 如何工作，`references/` 提供业务知识。一个知识文件可包含多张相关知识卡，按实际业务组织。

知识引用示例（假设存在 `references/topic.md`）：

```markdown
## 知识引用

- [主题知识](references/topic.md)：处理相关问题时读取。
```

现有 Skill 可直接在对应目录开发，新增 Skill 参考通用模板。业务流程与知识组织按需扩展，通用输出与能力边界见模板。

## 测试与验收

黄金问题集来源于真实用户提问：L01（8 条）、L02（6 条）、L03（6 条），共 20 条。

在 DSH 与 WorkBuddy 中分别运行同一套问题集，记录触发、事实、出处、下一步及拒答情况，修复问题后重测，发布前完成双端全量回归。

| 指标              | 目标  |
| ----------------- | ----- |
| 触发准确率        | ≥ 90% |
| 关键事实正确率    | 100%  |
| 下一步可执行率    | 100%  |
| 拒答准确率        | 100%  |
| 跨 Skill 误触发率 | ≤ 5%  |
| 平均追问轮数      | ≤ 2   |

评测口径与记录格式见 [评测模板](templates/evaluation-record.md)。未完成的 Skill 为开发脚手架，安装与发布以实际验证结果为准。

## 开发进度

### 基础建设

- [x] P01 · SKILL.md 模板、目录结构与仓库脚手架

### L01 · 学习导航

- [ ] L01-01 · 课程清单、路线与常见顾虑知识整理
- [ ] L01-02 · 学习导航 Skill 编写与自测
- [ ] L01-03 · 黄金问题集（8 条）

### L02 · 社区活动

- [ ] L02-01 · 社区介绍、活动日历与参与方式知识整理
- [ ] L02-02 · 社区活动 Skill 编写与自测
- [ ] L02-03 · 黄金问题集（6 条）

### L03 · 社区贡献

- [ ] L03-01 · 贡献机会、门槛与流程知识整理
- [ ] L03-02 · 社区贡献 Skill 编写与自测
- [ ] L03-03 · 黄金问题集（6 条）

### 联调与发布

- [ ] P02 · 界面实现与联调（首页 / 对话 / Skill 库）
- [ ] P03 · DSH 与 WorkBuddy 安装验证
- [ ] P04 · 发布说明与使用引导

## 关于 Datawhale

<div align='center'>
    <img src="./docs/images/datawhale.png" alt="Datawhale" width="30%">
    <p>扫描二维码关注 Datawhale 公众号，获取更多优质开源内容</p>
</div>
