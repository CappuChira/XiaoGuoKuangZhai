# 🍒 XiaoGuoKuangZhai（小果狂摘）

> **当前版本**：`v0.2.1 (公开试用版)` ｜ **依据规范**：`《小果狂摘》v2.0（双轴评价体系）` ｜ **知识基准日**：`2026-12-01`  
> **适配平台**：Antigravity (`agy`) · OpenAI Codex (`codex`) · Claude Code (`claudecode`) · DeepSeek Harness (`dsh`)

**XiaoGuoKuangZhai（小果狂摘）** 是一套面向数学研究与相关工程协作的跨平台 **Agent Skill**，用于在成果供给快速增长的环境中，做日常**趣味化初评、成果分流、相对排序与复核决策**。

为了避免 AI 在日常讨论中输出不负责任的“学术权威宣言”，本 Skill 采用**「硬核双轴内核 + 趣味果园外衣」**的设计：底层严格执行《小果狂摘》v2.0 的双轴锚定与多维证据审计，对外用轻松的果园分档 + **AI 结合项目特征即兴定制的单品果名**（如 `🍎 苹果档 · 阶跃函数削皮苹果`）来呈现。

---

## 1. 尺度简介（满级 20 级）

- **L 轴（纯数学原创增量，0–20，满级 20 级）**：有序锚定尺度而非百分制，只评相比当前公开最佳结果新增了什么数学内容（不看论文长短、代码量、算力或作者名气）。从 `L1 大白饭级` 一路递增至 `L20 地球爆炸级`。
- **B 轴（社会文化加值，+0 至 +4，满级 +4）**：按问题既有公共认知 $F$ 与本次完成度 $E$ 取较小值 $B=\min(F,E)$，仅用于综合影响展示 $L^*=L+B$，**不改变 L**。
- **C 轴（项目实际贡献，0–10，满级 C10）**：分 `C-R`（研究路线）与 `C-O`（公共能力）取较高项，强制分开写**已实现**与**潜力**，**与 L 独立不相加**。
- **V 轴（多维证据与核验状态，V0–V7 + 结论状态）**：如实登记标签、覆盖范围、来源与未核实风险；未达独立 V5 一律标为“树上挂果（潜力）”。
- **P 轴（行动优先级，P0–P3）**：基于验证成本、依赖杠杆与时效决定下一步动作。

### 果篮大档一览（单品果名由 AI 按项目现场定制）

| 大档果类 | L 区间 | 定位简介 | AI 动态起名示例 |
| :--- | :---: | :--- | :--- |
| 🌱 **空篮子** | `L0` | 无原创数学增量（复现/整理/纯工具，C 轴仍可很高） | *修渠工具空篮子* |
| 🍚 **大白饭级** | `L1` | 最小可辨数学增量，朴实管饱 | *电饭煲保底大白饭* |
| 🍒 **小果档** | `L2–L3` | 小型 / 微型原创研究 | *局部引理酸甜小樱桃* |
| 🍓 **草莓档** | `L4–L6` | 入门 → 较小 → 主流专业成果 | *线性筛奶油草莓* |
| 🍊 **橘子档** | `L7–L8` | 优质 / 优秀专业成果 | *182点球面砂糖橘* |
| 🍎 **苹果档** | `L9–L11` | 强专业 → 国际一流强成果 | *阶跃函数削皮苹果* |
| 🍉 **西瓜档** | `L12–L14` | 国际顶级 → 重要方法 / 终局进展 | *全范围1+2冰镇大西瓜* |
| 🎃 **南瓜档** | `L15–L17` | 分支里程碑 → 重大理论突破 | *大值估计铁皮贝贝南瓜* |
| 🍈 **榴莲档** | `L18–L19` | 广泛理论 → 跨学科历史级突破 | *跨分支重装金枕榴莲* |
| 💥 **地球爆炸级** | `L20` | 基础范式变革（满级 20 级） | *公理重写地球爆炸果* |

> **说明**：本果园分档仅基于数学原创增量的内部锚定尺度，**与任何学术期刊的排名、分区或录用标准都没有关系**。

---

## 2. 一键安装（支持四大 Agent Harness）

克隆仓库后运行纯 Python 标准库安装脚本（无需任何第三方依赖，兼容 Windows / macOS / Linux）：

```bash
git clone https://github.com/CappuChira/XiaoGuoKuangZhai.git
cd XiaoGuoKuangZhai

# 默认同时安装到全部 4 个平台（复制模式，Windows 无需管理员权限）
python scripts/install.py --target all

# 按需指定单个或多个平台
python scripts/install.py --target agy,codex,claude,dsh

# 开发者本地联动模式（使用软链接，需系统允许 symlink）
python scripts/install.py --target all --mode symlink

# 安装到指定项目的工作区（而非用户全局目录）
python scripts/install.py --target agy,claude --workspace /path/to/your/project
```

### 各平台安装路径一览

| 平台 | 全局默认路径 | 工作区路径（`--workspace`） |
| :--- | :--- | :--- |
| **Antigravity (`agy`)** | `~/.gemini/config/skills/xiaoguo-kuangzhai` | `<workspace>/.agents/skills/xiaoguo-kuangzhai` |
| **Claude Code (`claude`)** | `~/.claude/skills/xiaoguo-kuangzhai` | `<workspace>/.claude/skills/xiaoguo-kuangzhai` |
| **OpenAI Codex (`codex`)** | `~/.codex/skills/xiaoguo-kuangzhai` | `<workspace>/.agents/skills/xiaoguo-kuangzhai` |
| **DeepSeek Harness (`dsh`)** | `~/.agents/skills/xiaoguo-kuangzhai` | `<workspace>/.agents/skills/xiaoguo-kuangzhai` |

---

## 3. 使用方法与合规自检

安装完成后，在任意支持的 Agent 对话中直接输入：
- `把 <项目/论文/仓库> 小果狂摘一下`
- `/xiaoguo <项目/论文/仓库>`
- `摘果子：帮我看看这个 PR 算什么果`
- `/xiaoguo-kuangzhai`

如需校验一份生成的评审 Markdown 是否漏掉版本号、满级说明、免责声明或误触发禁用词：

```bash
python scripts/lint_review.py path/to/review.md
```

---

## 4. 免责声明

1. **仅供参考，非学术裁判**：本 Skill 由 AI 辅助生成初评草稿，不能替代人类同行评审或独立形式化审计，不构成任何学术机构或专家的正式评价。
2. **与期刊无关**：果园分档与底层 L 区间仅用于内部日常分流与趣味交流，**与任何期刊排名、分区或录用标准无关**。
3. **禁止滥用**：严禁将本工具输出用于个人绩效考核、成员排名、经费分配或学术署名裁决。
4. **开源协议**：本项目基于 [MIT License](./LICENSE) 开源。
