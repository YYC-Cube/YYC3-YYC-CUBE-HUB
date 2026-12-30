---
file: CHANGELOG.md
title: YYC³ Cube Hub 变更日志
description: YYC³ Cube Hub 版本与文档架构变更日志 — 代码、数据、文档、HTML 门户与域名总览的变更记录
author: YYC³ Team <admin@0379.email>
version: v1.3.1
created: 2026-12-25
updated: 2026-12-30
status: active
tags: [changelog, release, history, yyc3]
category: reference
language: zh-CN
audience: developers,managers
complexity: basic
---

# YYC³ Cube Hub 变更日志

> **_YYC³_**（YanYuCloudCube™ · 注册商标）
> _言启象限 | 语枢未来_
> **_Words Initiate Quadrants, Language Serves as Core for Future_**
> _万象归元于云枢 | 深栈智启新纪元_
> **_All things converge in cloud pivot; Deep stacks ignite a new era of intelligence_**

---

## [1.3.1] · 2026-12-30 · 导航全页对齐三方实况（188 / 181 / 178 / 163）

- `YYC3-APP-HUB.html` 同步 `docs/` 权威副本：导航全部页面（总览 / 分类 / 标准化 / 模板 / CI-CD / 部署 / 计划 / Ops / 标签 / 六域资产）按 2026-12-30 三方实况刷新：
  - 本地 188 仓 + 138 深嵌套；Gitea 181 仓（178 活跃 + 3 归档）；GitHub 178 仓（166 活跃 + 12 归档）；`repo-map.tsv` 163 条映射（巡检 0 失败）；分支保护 178/178；CI 覆盖 166/175 档案；
  - `STD_TEMPLATES` 对齐实际 6 个模板/共享仓（NextJS / Electron / Package / Blueprints / Music-Player-APP + YanYuCloudCube/.github）；`PROJECT_TAGS` CI 列按本地扫描刷新（166 有 CI / 9 待补或历史）；`STD_PLAN` 六阶段按 12-30 基线重写；六域资产对齐 188 仓 + 138 深嵌套；
  - 修正 `README.md` 中 Gitea 源仓名（`YYC3-YYC-CUBE-HUB`）。
- `YYC3-项目域名总览.md` 同步 v1.0.5（154 条映射 / 146 唯一域复核无增删）；版本徽章 v1.3.1。

## [1.3.0] · 2026-12-30 · 门户对齐实况（175 档案 / 146 评分）

- `YYC3-APP-HUB.html` 移除 3 个已删仓（`YanYuCloud` / `YanYuCloudCube` / `YYC3-Claude-Code`）历史 GUIDE 档案及其 `PROJECT_TAGS` / `PROJECT_INDUSTRY` / `REPO_PATH` 条目：
  - `GUIDES` 178 → **175**；有评分档案 149 → **146**；`PROJECT_TAGS` 175；`PROJECT_INDUSTRY` 178 键；`REPO_PATH` 173 键；
  - 全部「家族排名 第 N / 149 名」→ 按移除后的顺序重算为「第 N / 146 名」（146 处）；
  - 面板/i18n 统计文案 178→175、149→146（含 `STD_PLAN.baseline`、`ecKpiHasCI`、tags/plan 描述等）。
- `YYC3-项目域名总览.md` v1.0.4（更新记录：HUB 移除 3 个已删仓档案；域名映射复核仍 154/146）；README/architecture/docs-README 同步 175/146；版本徽章 v1.3.0。
- 同日补：`YYC3-AI-Family-API-Matrix` 清空后 `REPO_PATH` 条目已删（PR #4）。

## [1.2.0] · 2026-12-30 · 清点工作流改只读（协同仓对齐续）

- `.github/workflows/inventory.yml` 改为 `repo-inventory-check`：移除每周 cron 与 GitHub 侧自动 commit/push（原会在 GitHub main 直推造成与 Gitea 分叉，12-28 已发生一次非 ff）；保留 `workflow_dispatch`，只跑 `inventory.py --check` 只读校验。
- 数据刷新口径改为：本地 `GITHUB_TOKEN=$(gh auth token) python3 scripts/inventory.py` → Gitea 分支 + PR（README / docs/ops.md / development.md / architecture.md / data-model.md / docs/README.md 同步）。
- 备注（同日 12-30 待裁执行）：GitHub-only legacy 3 仓（`YYC3-HaiLan-Pro` / `YYC3-Intelligent-Education-Platform` / `YYC3-Team-Standards`）已归档；Gitea 仓名大小写对齐 3 仓（`YYC3-LeisureManage` / `YYC3-Family-AI-Agents` / `YYC3-Skills-Standard`）。

## [1.1.0] · 2026-12-30 · 协同仓对齐与文档同步（Gitea 源 / 文档权威改指）

### 文档与数据
- `YYC3-APP-HUB.html` 与 `YYC3-项目域名总览.md` 随 docs/ 权威副本同步：修正 4 处旧 `personal/` 路径、5 处 GitHub 归档仓路径（→ `_archive/cold/`）与 1 处旧 API-Console 嵌套路径；`REPO_PATH` 缺路径补正（Open-Repository-APP / apps/comic / _archive 等）；域名总览 v1.0.2（154 条 / 146 唯一域，`yyc3.fun` 47）。
- `docs/standards/README.md` 指针更新：SSOT → `~/YYC-Cube/docs/`（26 目录，v1.0.5；Gitea `yyc3/YYC3-Team-Docs`，不入 GitHub 镜像）；旧 v2.0.0 / GitHub `YYC3-Team-Standards` 口径作废。
- 数字口径：153→154 条映射 / 145→146 唯一域（`yyc3.fun` 46→47）；仓库快照对齐 2026-12-28 清点（177）。

### 命名与远程
- GitHub 仓已更名 `YYC-Cube/YYC3-YYC-CUBE-HUB`：README 徽章/链接与 docs 全部对齐新名；NAS `repo-map.tsv` 目标同步新名。
- 仓库对齐：GitHub 已删/归档仓不建 Gitea（10 个冗余 Gitea 仓已备份后移除）；GitHub 归档仓本地副本移 `_archive/cold/`（6 仓）。

## [1.0.0] · 2026-12-25 · 文档架构与 README 升级

### 文档架构
- 重写 `README.md`：顶图 `public/yyc3-family.png` 原尺寸展示、分组徽章体系（状态与质量 / 技术栈 / 社区与治理）、项目介绍、快速开始、架构可视化（目录树 + Mermaid 架构/模块/交互图）、文档导航表、徽章分组说明、贡献/许可/安全入口、标签关键词。
- 新增文档中心：`docs/README.md`、`docs/architecture.md`、`docs/development.md`、`docs/data-model.md`、`docs/ops.md`、`docs/CHANGELOG.md`、`docs/logs/`。
- 新增 `docs/standards/README.md` 规范 SSOT 指针；移除仓内规范副本（归档至工作区 `_misc/archived-YYC-CUBE-HUB-docs-20261225/`）。
- 归档旧文档：`docs/archive/2026-10-YYC3-GitHub/`、`docs/archive/2026-11/`（含归档索引 `docs/archive/README.md`）。

### 数据与脚本
- `scripts/inventory.py`：改为生成 `docs/reference/repo-inventory.md`（含标准标头/标尾的自动仓库总览），不再覆盖手写 `README.md`；`main()` 输出路径提示。
- 新增 `tests/test_inventory.py`：16 项 `unittest`（mock 网络；覆盖率 97% / 207 行，`trace --missing` 实测）。
- 新增 `.github/workflows/ci.yml`（push/PR：unittest + py_compile）；`inventory.yml` 提交路径改为 `data/repos.json` + `docs/reference/repo-inventory.md`。
- 刷新 `data/repos.json` 与 `docs/reference/repo-inventory.md`（双组织最新清点）。

### HTML 门户与域名总览对齐
- `YYC3-APP-HUB.html` 内容审核修复：
  - 域名统计口径修正：153 条映射 / 145 唯一域名 / 主域 top 69 · fun 46 · vip 37 · cn 1（原文案残留 147 / 71）；
  - 源仓口径更新：170 本地仓 → 内网 Gitea 源仓（169 目标仓，全 private，refs 一致），GitHub 为 `github` remote 开源镜像；
  - `REPO_PACKAGES` 补充更名映射：`YYC3-AI-Call→YYC3-AI-Intelligent-Calling`、`YYC3-Dong-Music→YYC3-Dong-MusAI`、`YYC3-PAI→YYC3-PAI-AI`；
  - 清理 `PROJECT_INDUSTRY` 3 条孤儿键（p29 / p53 / p80）；`/Users/yanyu/YYC-Cube` 绝对路径统一改为 `~/YYC-Cube`（473 处）；
  - 补充 `<meta name="description">` 与 `theme-color`。
- `YYC3-项目域名总览.md` 按 HTML `REPO_SITES` 重新对齐：155 → 153 条、唯一域名 147 → 145、主域分布更新；修正 front-matter 文件名与数据源为相对路径。

### 已知遗留（不在本次范围）
- HTML `GUIDES` 178 条中 4 组 `titleEn` 重复（p18/p167、p74/p121、p101/p179、p111/p171），对应同一项目的新旧两代档案；
- 8 条 Guide 的远端名与当前 GitHub 仓名不一致（非本仓范围，部分为历史项目/非 git 目录）；
- HTML 历史叙事段落仍含 2026-11/12 早期快照统计（如 109/116 仓、373 workflows 等），未全量重算。

## 历史（归档）

- 2026-11-05 · APP-HUB 域名接入与全量实测总结（归档 `docs/archive/2026-11/`）
- 2026-11-11 · YYC³ 家族集成包统计（归档 `docs/archive/2026-11/`）
- 2026-10-24 ~ 10-29 · YYC3-GitHub 治理文档与脚本（归档 `docs/archive/2026-10-YYC3-GitHub/`）
- 2026-11-09 起 · 每周一 `chore: weekly repo inventory` 自动清点提交

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
