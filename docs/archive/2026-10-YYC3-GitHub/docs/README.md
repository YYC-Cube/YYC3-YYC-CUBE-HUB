---
file: README.md
description: YYC³ GitHub 治理文档中枢索引与文档日志体系规范 — 文档地图、命名版本规则、日志纪律
author: YanYuCloudCube Team <admin@0379.email>
version: v1.0.0
created: 2026-10-29
updated: 2026-10-29
status: active
tags: [文档],[规范],[索引],[治理]
category: docs
language: zh-CN
audience: developers
complexity: basic
project: yyc3-github-ops
related_docs: docs/YYC3-GitHub自动化运维总计划.md,docs/YYC3-运维日志.md,docs/YYC3-多仓库治理任务规划.md,docs/YYC3-项目全景分析-指导文档.md
---

<div align="center">

# YYC³ GitHub 治理文档中枢

**本目录是多仓库治理与自动化运维的文档日志体系唯一权威来源**

</div>

---

## 一、文档地图

| 文档 | 层级 | 定位 | 版本 |
|---|---|---|---|
| [YYC3-多仓库治理任务规划.md](YYC3-多仓库治理任务规划.md) | 战略层 | 90+ 仓关联性分析与 8 周治理总纲 | v1.2 (09-24) |
| [YYC3-项目全景分析-指导文档.md](YYC3-项目全景分析-指导文档.md) | 评估层 | 93 项目技术栈/活跃度/价值五维评估 | v1.0 (08-20) |
| [YYC3-GitHub自动化运维总计划.md](YYC3-GitHub自动化运维总计划.md) | **执行层** | 三源拓扑、里程碑、缓办、ops-hub 下一阶段 | v1.0 (10-29) |
| [YYC3-运维日志.md](YYC3-运维日志.md) | **日志层** | 全部执行动作留痕（追加式，最新在上） | v1.0 (10-29) |
| [YYC3-组织仓现状审计.md](YYC3-组织仓现状审计.md) | **审计层** | 组织 YanYuCloudCube 6 仓体检、健康债与值守计划 | v1.0 (10-29) |

> **值守声明（2026-10-29）**：本会话（ZCode 智能体）负责组织 **YanYuCloudCube 全部项目**的分析-了解-审核与日常运维；org 仓写入一律走 PR 并在《运维日志》留痕。

配套操作中心（本目录上一级）：

| 文件 | 用途 |
|---|---|
| `YYC-CUBE-HUB.html` | 仓库矩阵操作中心（联动 `scripts/sync-yyc-cube-hub.js`） |
| `YYC3-APP-HUB.html` | 项目全景分析中心（六模块 i18n 应用） |
| `YYC3-PORTFOLIO-HUB-OFFLINE.html` | 离线版项目卡片中心（配合全景分析文档） |

配套仓库侧资产（`/Users/yanyu/YYC-Cube/`）：`REPOS-INVENTORY.md`（仓库底册，`scripts/repo-inventory.sh` 重新生成）、`scripts/reclassify-repos.zsh`（分区迁移器）。

---

## 二、文档规范

1. **front-matter 必填**：`file / description / author / version / created / updated / status / tags / category / language / audience / complexity / related_docs`（参照本目录既有文档）；
2. **命名**：正文文档 `YYC3-<主题>.md`；代码与命令一律放 `scripts/`，不混入 docs；
3. **版本**：结构级修订升 minor（v1.1），推倒重来升 major；每次改动同步 `updated` 字段并在《运维日志》留痕；
4. **关联**：用 `related_docs` 声明上下游，战略→评估→执行→日志单向依赖，避免循环引用。

## 三、日志纪律

1. **每动必记**：任何远程写操作、分区迁移、配置变更、裁决，当天在《YYC3-运维日志》追加条目；
2. 条目三段式：**变更 / 影响 / 遗留**；状态标记 ✅ ⚠️ ⏸ 🔴 📌；
3. 只追加不改史；废案以新条目声明作废；
4. 密码、令牌、私钥**永不入文档**。

## 四、维护流程（含 ZCode 协作约定）

- 人工/ZCode 执行运维后 → 追加日志 → 若涉及拓扑/计划变更则同步更新《总计划》对应章节；
- ZCode 会话开始处理本体系任务时，**先读本 README 与《运维日志》最新条目**，再动手；
- 底册刷新命令：`zsh /Users/yanyu/YYC-Cube/scripts/repo-inventory.sh`（结果落 `~/YYC-Cube/REPOS-INVENTORY.md`，如纳入 ops-hub 后由定时工作流自动刷新）。
