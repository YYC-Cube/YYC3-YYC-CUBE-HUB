---
file: architecture.md
title: YYC³ Cube Hub 系统架构
description: YYC³ Cube Hub 系统架构说明 — 数据源、模块边界、自动化流水线、交互时序与设计原则
author: YYC³ Team <admin@0379.email>
version: v1.0.0
created: 2026-12-25
updated: 2026-12-25
status: active
tags: [architecture, design, data-flow, automation, yyc3]
category: architecture
language: zh-CN
audience: developers,architects,operations
complexity: intermediate
---

# YYC³ Cube Hub 系统架构

> **_YYC³_**（YanYuCloudCube™ · 注册商标）
> _言启象限 | 语枢未来_
> **_Words Initiate Quadrants, Language Serves as Core for Future_**
> _万象归元于云枢 | 深栈智启新纪元_
> **_All things converge in cloud pivot; Deep stacks ignite a new era of intelligence_**

---

## 1. 定位

YYC³ Cube Hub 是双组织（[YYC-Cube](https://github.com/YYC-Cube) / [YanYuCloudCube](https://github.com/YanYuCloudCube)）仓库矩阵的 **数据底座 + 全景门户**：

- **数据底座**：每周通过 GitHub REST API 清点全部仓库（stars / forks / 语言 / 最近推送 / Pages / 归档），输出 `data/repos.json` 与自动仓库总览；
- **全景门户**：提供单文件自包含的 `YYC3-APP-HUB.html`（项目档案 / 五维评分 / 域名映射 / 自动化蓝图）与 `YYC3-项目域名总览.md`；
- **零依赖**：脚本仅使用 Python 标准库，HTML 无外部 CDN/字体/脚本依赖。

## 2. 架构图

```mermaid
flowchart TB
  subgraph SRC["🌐 数据源"]
    GH["GitHub REST API<br/>YYC-Cube (个人) + YanYuCloudCube (组织)"]
    ARCH["📚 项目档案 / 域名映射<br/>YYC3-APP-HUB.html · REPO_SITES 154 条"]
  end
  subgraph AUTO["⚙️ 自动化层"]
    CI["GitHub Actions<br/>ci.yml · inventory.yml"]
    INV["🐍 scripts/inventory.py<br/>urllib + 白名单校验"]
    TST["🧪 tests/test_inventory.py<br/>unittest · 覆盖率 97%"]
  end
  subgraph DATA["💾 数据资产"]
    JSON["📊 data/repos.json"]
    REF["📋 docs/reference/repo-inventory.md<br/>自动仓库总览"]
  end
  subgraph VIEW["🧭 展现与治理"]
    README["🏠 README.md<br/>手写门面"]
    HTML["🗺️ YYC3-APP-HUB.html<br/>单文件全景中心"]
    DOM["🌐 YYC3-项目域名总览.md"]
    DOCS["📚 docs/*<br/>架构 · 开发 · 数据 · 运维"]
  end
  ARCH --> HTML
  ARCH --> DOM
  GH --> INV
  TST --> CI
  CI --> INV
  INV --> JSON
  JSON --> REF
  REF --> README
  DOCS --> README
  README --> HTML
  README --> DOM
```

## 3. 模块图

```mermaid
flowchart LR
  subgraph inventory["scripts/inventory.py"]
    U["_assert_safe_url<br/>SSRF 白名单"]
    G["api_get<br/>GitHub API + Link 分页"]
    L["_parse_link"]
    O["list_org_repos<br/>users / orgs 双端点"]
    P["pages_info"]
    I["inventory<br/>清点聚合"]
    D["diff_repos<br/>新增/移除/归档/取消归档"]
    R["render_inventory_md<br/>Markdown 渲染"]
    M["main<br/>CLI: 生成 / --check"]
  end
  U --> G
  L --> G
  G --> O
  G --> P
  O --> I
  P --> I
  I --> D
  I --> R
  D --> R
  M --> I
  M --> D
  M --> R
```

| 模块 / 文件 | 职责 |
|---|---|
| `scripts/inventory.py` | 清点、差分、渲染与 CLI 入口（仅标准库；`GITHUB_TOKEN` / `GH_TOKEN` 认证） |
| `tests/test_inventory.py` | `unittest` 单元测试（URL 白名单、分页解析、差分、渲染、网络 mock、main 流程） |
| `data/repos.json` | 机器可读清点结果（顶层元信息 + `repos[]` 明细） |
| `docs/reference/repo-inventory.md` | 自动生成的仓库总览（含变更摘要、统计表、复现命令） |
| `YYC3-APP-HUB.html` | 单文件交互式项目全景分析中心（178 档案 / 149 评分 / 154 域名映射） |
| `YYC3-项目域名总览.md` | 由 HTML `REPO_SITES` 导出的域名清单（154 条 / 146 唯一域名 / 4 主域） |
| `.github/workflows/ci.yml` | push / PR 触发：`unittest` + `py_compile` |
| `.github/workflows/inventory.yml` | 仅 `workflow_dispatch`：`inventory.py --check` 只读校验（不提交；数据刷新走本地 → Gitea PR） |
| `docs/` | 架构 / 开发 / 数据 / 运维 / 参考 / 归档 / 日志 / 规范指针 |

## 4. 交互时序

```mermaid
sequenceDiagram
  autonumber
  participant Cron as ⏰ Actions cron<br/>(周一 03:23 UTC)
  participant Job as ⚙️ inventory job
  participant Py as 🐍 scripts/inventory.py
  participant API as 🌐 api.github.com
  participant Repo as 💾 仓库文件
  participant GH as 🐙 GitHub main

  Cron->>Job: 触发 repo-inventory workflow
  Job->>Py: GITHUB_TOKEN=... python3 scripts/inventory.py
  Py->>API: GET /users/YYC-Cube + /orgs/YanYuCloudCube（分页）
  API-->>Py: 仓库清单（stars / pushed_at / has_pages …）
  Py->>API: GET /repos/{full_name}/pages（有 Pages 时）
  API-->>Py: Pages 状态 / cname / url
  Py->>Repo: 写 data/repos.json + docs/reference/repo-inventory.md
  Job->>GH: git commit && git push（有变化时）
  GH-->>Job: 触发 ci.yml（push: main）跑单测
```

## 5. 数据流

1. **采集**：`list_org_repos()` 先探测账号类型（`/users/{org}` 返回 `type`），再走 `users/{org}/repos` 或 `orgs/{org}/repos`，按 `Link: rel="next"` 翻页；
2. **补全**：对 `has_pages` 为真的仓库调用 `/repos/{full_name}/pages`，记录 `enabled / status / url / cname`；
3. **归一**：字段统一为 `org / name / fullName / description / url / stars / forks / language / archived / private / createdAt / pushedAt / updatedAt / defaultBranch / pages`；
4. **差分**：`diff_repos()` 与上次 `data/repos.json` 比对，得出新增 / 移除 / 归档 / 取消归档；
5. **落盘**：写 `data/repos.json`（含 `generatedAt`、`previousGeneratedAt`、`byOrg`）并渲染 `docs/reference/repo-inventory.md`；
6. **门禁**：`--check` 只清点比对、不写文件，返回 `0`（一致）/ `1`（陈旧）/ `2`（缺 token）。

## 6. 目录结构

```text
YYC-CUBE-HUB/
├── 🏠 README.md                    # 项目门面（顶图 / 徽章 / 架构 / 导航）
├── 📜 LICENSE · CONTRIBUTING.md · SECURITY.md · CODE_OF_CONDUCT.md
├── 🗺️ YYC3-APP-HUB.html            # 单文件全景分析中心
├── 🌐 YYC3-项目域名总览.md
├── 📊 data/repos.json              # 清点明细（自动）
├── ⚙️ scripts/inventory.py         # 清点器（标准库）
├── 🧪 tests/test_inventory.py      # 单元测试
├── 🎨 public/yyc3-family.png · public/yyc3-icons/
├── 🧭 docs/
│   ├── README.md · architecture.md · development.md · data-model.md · ops.md · CHANGELOG.md
│   ├── reference/repo-inventory.md # 自动仓库总览
│   ├── standards/README.md         # 团队规范 SSOT 指针
│   ├── archive/                    # 2026-10 / 2026-11 旧文档归档
│   └── logs/                       # 会话日志
└── 🤖 .github/workflows/ci.yml · inventory.yml
```

## 7. 设计原则

| 原则 | 落地 |
|---|---|
| 零依赖 | `scripts/inventory.py` 仅用 Python 标准库；HTML 自包含无外链资源 |
| 安全边界 | `_assert_safe_url()` 仅允许 `https://api.github.com`（防 SSRF / 分页响应注入） |
| 关注点分离 | 自动生成物（`data/repos.json`、`docs/reference/repo-inventory.md`）与手写文档（`README.md`、`docs/*.md`）分离 |
| 可验证 | 单测 16 项 + `py_compile` + `--check` 门禁；覆盖率 97%（Python `trace` 实测） |
| 单一事实源 | 仓库清单以 `data/repos.json` 为准；域名映射以 `YYC3-APP-HUB.html` 的 `REPO_SITES` 为准，`YYC3-项目域名总览.md` 派生同步 |
| 留痕归档 | 旧文档不删除，统一移入 `docs/archive/` 并登记索引 |

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
