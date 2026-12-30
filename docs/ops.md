---
file: ops.md
title: YYC³ Cube Hub 运维与自动化
description: YYC³ Cube Hub 运维手册 — 每周清点、CI 工作流、Gitea 源仓至 GitHub 镜像、徽章与故障排查
author: YYC³ Team <admin@0379.email>
version: v1.0.0
created: 2026-12-25
updated: 2026-12-25
status: active
tags: [ops, automation, ci-cd, mirror, yyc3]
category: ops
language: zh-CN
audience: operations,developers
complexity: intermediate
---

# YYC³ Cube Hub 运维与自动化

> **_YYC³_**（YanYuCloudCube™ · 注册商标）
> _言启象限 | 语枢未来_
> **_Words Initiate Quadrants, Language Serves as Core for Future_**
> _万象归元于云枢 | 深栈智启新纪元_
> **_All things converge in cloud pivot; Deep stacks ignite a new era of intelligence_**

---

## 1. 仓库拓扑（2026-12-25 起）

| 角色 | 地址 | 说明 |
|---|---|---|
| **源仓（SSOT）** | `http://192.168.3.45:8026/yyc3/YYC-CUBE-HUB.git`（NAS Gitea，private） | 本机 `origin`；所有提交先进此仓 |
| **开源镜像** | `https://github.com/YYC-Cube/YYC3-YYC-CUBE-HUB` | 本机 `github` remote；由 NAS 定时任务同步 `main` |
| 备份 | NAS 共享 `/Volume3/YYC3-YYC-Cube-Gitea-Sync` | 含 `.git` 的全量文件级备份 |

- **镜像策略**：NAS cron `/home/YYC3/yyc3-github-mirror/mirror-main`（每 10 分钟）只对 `main` 做 **ff-only** 推送（不 force、不删分支、不推 tag）；分叉/落后只记日志不覆盖。
- **禁止使用 Gitea 内置 push mirror**：其底层为 `git push --force --mirror`（force + prune），会删除 GitHub 上的 dependabot/gh-pages 分支并覆盖分叉主线。

## 2. 定时与触发任务

| 任务 | 位置 | 频率 | 动作 |
|---|---|---|---|
| 仓库清点（只读校验） | `.github/workflows/inventory.yml` | 仅 `workflow_dispatch` | `scripts/inventory.py --check` 只读比对；**不在 GitHub 侧提交**。数据刷新：本地 `GITHUB_TOKEN=$(gh auth token) python3 scripts/inventory.py` → Gitea 分支 + PR |
| 质量门禁 | `.github/workflows/ci.yml` | `push: main` / `pull_request` / 手动 | `python3 -m unittest discover -s tests -v` + `py_compile` |
| GitHub 镜像 | NAS cron `/home/YYC3/yyc3-github-mirror/mirror-main` | 每 10 分钟 | Gitea `main` → GitHub `main`（ff-only） |
| NAS 备份 | `~/.yyc3/scripts/sync-cube-nas.sh`（本机） | 手动/按需 | GNU rsync → NAS 共享（`--delete` 需先 dry-run） |

## 3. 徽章体系

| 分组 | 徽章 | 链接目标 |
|---|---|---|
| 状态与质量 | CI、repo-inventory、Version、License、Coverage（97%）、Docs | Actions 工作流、LICENSE、`docs/` |
| 技术栈 | Python 3.12、GitHub REST API、GitHub Actions、JSON、Single-file HTML | 本文档 / README |
| 社区与治理 | Contributing、Code of Conduct、Security、PRs Welcome、Conventional Commits | `CONTRIBUTING.md` / `CODE_OF_CONDUCT.md` / `SECURITY.md` |

> 徽章统一使用 `img.shields.io`；GitHub 镜像未同步前徽章可能读取镜像侧元数据（CI 状态以 GitHub Actions 为准）。若内网环境无法访问 shields.io，徽章显示为占位图，不影响文本信息。

## 4. 运维检查清单

- [ ] `python3 scripts/inventory.py --check` 是否 `up-to-date`
- [ ] `python3 -m unittest discover -s tests -v` 是否 16 项全过
- [ ] Gitea `main` 与 GitHub `main` 是否同步（`git rev-parse main` vs `github/main`）
- [ ] 修改 `YYC3-APP-HUB.html` 后：Node 语法校验通过、`REPO_SITES` 与 `YYC3-项目域名总览.md` 一致
- [ ] 本机 `git remote -v`：`origin`=Gitea、`github`=GitHub

## 5. 故障排查

| 现象 | 排查 |
|---|---|
| 定时清点未产生提交 | 检查 Actions 是否启用、`GITHUB_TOKEN` 权限（`contents: write`）、远程仓库是否无变化 |
| CI 徽章灰/失败 | 打开 GitHub Actions → `ci` 工作流查看单测/编译日志；本地复现 `unittest` |
| GitHub 镜像落后 | 看 NAS `mirror.log`：`FAIL(非ff)` 说明 GitHub main 有新提交/分叉，需人工先追平（不要把 Gitea 强推） |
| HTML 打开空白 | 用浏览器控制台看报错；用 Node 校验两段 `<script>` 语法；检查数据块括号 |
| 域名总览与 HTML 不一致 | 以 `REPO_SITES` 为准重导 `YYC3-项目域名总览.md`（条数 / 唯一域名 / 主域分布） |

## 6. 安全边界

- 脚本只访问 `https://api.github.com`（`_assert_safe_url` 白名单）；URL 不接受外部输入。
- 不提交任何 token / 密钥；本地 token 仅在环境变量中使用。
- 漏洞报告请走 [SECURITY.md](../SECURITY.md)（勿公开 Issue）。

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
