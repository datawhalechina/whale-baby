# 更新日志（Changelog）

鲸宝的发布说明。格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循[语义化版本](https://semver.org/lang/zh-CN/)。

> 发布前检查单见 [docs/release-checklist.md](docs/release-checklist.md)。本文件由 P04 维护，Release 页面与此处内容保持一致；实际打 tag 与发 Release 由仓库维护执行。

<!--
发布说明定稿前，以下占位必须补齐：
1. 双端（DSH / WorkBuddy）20 条黄金问题全量回归结果 → 填入「质量指标」
2. 各 Skill 验收状态 → 与 docs/evaluations/ 记录一致
3. 三方审核签收（业务负责人 → Skill 维护人 → 项目协调）
-->

## [Unreleased]

### 首个版本规划内容（以实际发布为准）

#### 新增

- **总控入口 `whale-baby`**：Datawhale 泛问介绍、意图澄清与跨 Skill 分流。
- **学习导航 `whale-baby-learning`（L01）**：学习方向、路线设计、课程推荐、进度调整与本地学习计划工具。
- **社区活动 `whale-baby-activities`（L02）**：活动类型介绍、当期可报名场次核对、报名与入群指引、场次匹配。
- **Skill 库 / 首页 / 对话界面**：三个界面的实现与联调（P02 交付）。
- **使用指南**：安装、提问示例、能力边界与兜底说明（[docs/guide.md](docs/guide.md)）。

#### 质量指标（双端全量回归后填写）

> 口径见[评测模板](templates/evaluation-record.md)；记录归档于 [docs/evaluations/](docs/evaluations/)。发布前提：DSH 与 WorkBuddy 双端 20 条黄金问题全量回归完成。

| 指标 | 通过线 | DSH 实测 | WorkBuddy 实测 |
| --- | --- | --- | --- |
| 触发准确率 | ≥ 90% | <!-- 待填 --> | <!-- 待填 --> |
| 关键事实正确率 | 100% | <!-- 待填 --> | <!-- 待填 --> |
| 下一步可执行率 | 100% | <!-- 待填 --> | <!-- 待填 --> |
| 拒答准确率 | 100% | <!-- 待填 --> | <!-- 待填 --> |
| 跨 Skill 误触发率 | ≤ 5% | <!-- 待填 --> | <!-- 待填 --> |
| 平均追问轮数 | ≤ 2 | <!-- 待填 --> | <!-- 待填 --> |

#### Skill 状态与已知限制

| Skill | 版本 | 验收状态 | 已知限制 |
| --- | --- | --- | --- |
| `whale-baby` | <!-- 待填 --> | <!-- 待填：通过 / 部分 / 脚手架 --> | <!-- 待填 --> |
| `whale-baby-learning` | <!-- 待填 --> | <!-- 待填 --> | <!-- 待填 --> |
| `whale-baby-activities` | <!-- 待填 --> | <!-- 待填 --> | <!-- 待填 --> |
| `whale-baby-contribution` | <!-- 待填 --> | <!-- 待填 --> | L03 尚未完成，如随版本发布将如实标注状态 |

#### 安装与反馈

- 安装步骤见[使用指南](docs/guide.md#安装)，以 P03 双端安装验证的实测结果为准。
- 问题反馈：[GitHub Issues](https://github.com/datawhalechina/whale-baby/issues)。
