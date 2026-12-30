---
file: development.md
title: YYC³ Cube Hub 开发指南
description: YYC³ Cube Hub 开发指南 — 环境要求、克隆运行、测试覆盖、CI 流程、编码与提交规范、调试排查
author: YYC³ Team <admin@0379.email>
version: v1.0.0
created: 2026-12-25
updated: 2026-12-25
status: active
tags: [development, guide, testing, ci, yyc3]
category: guide
language: zh-CN
audience: developers,contributors
complexity: basic
---

# YYC³ Cube Hub 开发指南

> **_YYC³_**（YanYuCloudCube™ · 注册商标）
> _言启象限 | 语枢未来_
> **_Words Initiate Quadrants, Language Serves as Core for Future_**
> _万象归元于云枢 | 深栈智启新纪元_
> **_All things converge in cloud pivot; Deep stacks ignite a new era of intelligence_**

---

## 1. 环境要求

| 依赖 | 版本 | 说明 |
|---|---|---|
| Python | ≥ 3.9（推荐 3.12，CI 使用 3.12） | 运行清点器与测试，仅需标准库 |
| Git | ≥ 2.34 | 克隆与提交 |
| GitHub CLI（可选） | 最新 | 仅用于本地取 token：`gh auth token` |
| 网络 | 可访问 `api.github.com` | 清点 GitHub 双组织仓库 |

> 无需 `pip install` 任何第三方包；HTML 为单文件，无构建步骤。

## 2. 获取代码

| 远端 | 地址 | 说明 |
|---|---|---|
| 源仓（SSOT） | `http://192.168.3.45:8026/yyc3/YYC-CUBE-HUB.git` | 内网 NAS Gitea 源仓（`origin`） |
| 开源镜像 | `https://github.com/YYC-Cube/YYC3-YYC-CUBE-HUB.git` | GitHub 镜像（`github` remote）；由 NAS 定时任务仅同步 `main`（ff-only） |

```bash
git clone https://github.com/YYC-Cube/YYC3-YYC-CUBE-HUB.git
cd YYC-CUBE-HUB
```

## 3. 快速开始

```bash
# 1) 准备 token（二选一）
export GITHUB_TOKEN=$(gh auth token -u YYC-Cube)   # 或 GH_TOKEN

# 2) 清点并生成（写 data/repos.json + docs/reference/repo-inventory.md）
python3 scripts/inventory.py

# 3) 只比对不写文件（CI 门禁口径，exit 1 = 陈旧）
python3 scripts/inventory.py --check
```

> README.md 为人工维护门面，脚本不会再改写它；自动产物只有 `data/repos.json` 与 `docs/reference/repo-inventory.md`。

## 4. 测试与覆盖率

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile scripts/inventory.py

# 覆盖率（标准库 trace 实测，2026-12-25：scripts/inventory.py 97% / 207 行）
rm -rf /tmp/yyc3-cube-hub-trace
python3 -m trace --count --missing --summary --coverdir=/tmp/yyc3-cube-hub-trace --module unittest discover -s tests 2>&1 | grep inventory
```

当前测试 16 项，覆盖：URL 白名单、Link 分页解析、`diff_repos` 四类差分、`pages_info`、`render_inventory_md` 渲染、`api_get`（mock 成功/404/500）、`list_org_repos`（个人/组织端点分页）、`inventory()` 聚合、`main()` 生成与 `--check` 分支。

## 5. CI 流程

| 工作流 | 触发 | 作用 |
|---|---|---|
| `.github/workflows/ci.yml` | `push: main` / `pull_request` / 手动 | `unittest` 16 项 + `py_compile scripts/inventory.py` |
| `.github/workflows/inventory.yml` | 每周一 03:23 UTC / 手动 | 清点双组织 → 提交 `data/repos.json` + `docs/reference/repo-inventory.md`（有变化时） |

CI 徽章链接见 [README.md](../README.md#徽章体系)。

## 6. 目录约定与修改指引

| 要改什么 | 改哪里 |
|---|---|
| 清点字段 / 端点 / 渲染格式 | `scripts/inventory.py`（同步更新 `tests/test_inventory.py` 与 [data-model.md](data-model.md)） |
| 自动仓库总览样式 | `render_inventory_md()`（不要手改 `docs/reference/repo-inventory.md`） |
| 项目门面 / 徽章 / 架构图 | [README.md](../README.md) |
| 全景门户数据 | `YYC3-APP-HUB.html`（数据块：`GUIDES` / `REPO_SITES` / `REPO_PACKAGES` / `PROJECT_INDUSTRY` 等；改完跑脚本校验语法） |
| 域名总览 | 以 HTML `REPO_SITES` 为准同步 [YYC3-项目域名总览.md](../YYC3-项目域名总览.md) |
| 旧文档 | 移入 `docs/archive/` 并在 [archive/README.md](archive/README.md) 登记 |
| 团队规范 | 只改 SSOT `~/YYC-Cube/docs/`（26 目录，v1.0.5）；本仓仅保留 [指针](standards/README.md) |

## 7. 编码与提交规范

- **Python**：标准库优先；类型标注（`from __future__ import annotations`）；4 空格缩进；函数小粒度；禁止拼接 shell 命令。
- **网络**：`api_get()` 前必须调用 `_assert_safe_url()`（仅 `https://api.github.com`）；分页 Link 与 `fullName` 均视为不可信输入。
- **提交信息**：Conventional Commits（`feat:` / `fix:` / `docs:` / `test:` / `chore:` / `refactor:`）；一次提交一件事。
- **分支**：`main` 受保护；功能 `feat/<主题>`；缺陷 `fix/<主题>`；文档 `docs/<主题>`；变更经 PR 合入（见 [CONTRIBUTING.md](../CONTRIBUTING.md)）。
- **文档**：遵守团队标头/标尾规范（front-matter 13 字段 + 四行署名标尾）；相对链接与锚点必须可解析。

## 8. 调试与故障排查

| 现象 | 原因 / 处理 |
|---|---|
| `error: GITHUB_TOKEN / GH_TOKEN is required` | 未设置环境变量；`export GITHUB_TOKEN=$(gh auth token -u YYC-Cube)` |
| `blocked non-allowlisted URL` | `_assert_safe_url()` 拦截非 `https://api.github.com` 请求（预期安全行为） |
| GitHub API 403 / 限流 | 检查 token 权限（需 `repo` 读权限）；降低调用频率或稍后重试 |
| 清点结果缺少私仓 | `/users/{org}/repos` 仅返回公开仓（`YYC-Cube` 为个人账号）；如需私仓需改走认证端点 `/user/repos?visibility=all` 并同步更新文档 |
| `--check` 返回 1 | 远程仓库有变化，运行 `python3 scripts/inventory.py` 刷新 |
| HTML 改动后白屏 | 用 Node 校验内联脚本语法：`node -e "new Function(script)"`；检查 `GUIDES` / `REPO_SITES` 数据块括号配对 |

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
