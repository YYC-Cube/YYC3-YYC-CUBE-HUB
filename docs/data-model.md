---
file: data-model.md
title: YYC³ Cube Hub 数据字典
description: YYC³ Cube Hub 数据模型与字段字典 — data/repos.json 结构、变更检测规则、渲染与 --check 口径
author: YYC³ Team <admin@0379.email>
version: v1.0.0
created: 2026-12-25
updated: 2026-12-25
status: active
tags: [data-model, schema, json, inventory, yyc3]
category: reference
language: zh-CN
audience: developers,analysts
complexity: intermediate
---

# YYC³ Cube Hub 数据字典

> **_YYC³_**（YanYuCloudCube™ · 注册商标）
> _言启象限 | 语枢未来_
> **_Words Initiate Quadrants, Language Serves as Core for Future_**
> _万象归元于云枢 | 深栈智启新纪元_
> **_All things converge in cloud pivot; Deep stacks ignite a new era of intelligence_**

---

## 1. 顶层结构（`data/repos.json`）

```json
{
  "generatedAt": "2026-12-25T03:23:00Z",
  "previousGeneratedAt": "2026-12-18T03:23:00Z",
  "orgs": ["YYC-Cube", "YanYuCloudCube"],
  "total": 2,
  "byOrg": { "YYC-Cube": 1, "YanYuCloudCube": 1 },
  "repos": []
}
```

| 字段 | 类型 | 说明 |
|---|---|---|
| `generatedAt` | string（ISO-8601 UTC） | 本次清点时间 |
| `previousGeneratedAt` | string | 上次清点时间（首次为空） |
| `orgs` | string[] | 固定双组织：`YYC-Cube`（个人账号）、`YanYuCloudCube`（组织） |
| `total` | number | 仓库总数 |
| `byOrg` | object | 按组织分组成员数 |
| `repos` | array | 仓库明细（见 §2），按 `name` 小写升序 |

## 2. 仓库条目（`repos[]`）

| 字段 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `org` | string | 清点上下文 | `YYC-Cube` / `YanYuCloudCube` |
| `name` | string | GitHub API | 仓库名 |
| `fullName` | string | GitHub API | `owner/name`，作为差分主键 |
| `description` | string | GitHub API | 描述（`null` 归一为空串，`strip()`） |
| `url` | string | `html_url` | GitHub 网页地址 |
| `stars` | number | `stargazers_count` | Stars 数 |
| `forks` | number | `forks_count` | Forks 数 |
| `language` | string | `language` | 主语言（空为 `""`） |
| `archived` | boolean | `archived` | 是否归档 |
| `private` | boolean | `private` | 是否私有 |
| `createdAt` | string | `created_at` | 创建时间 |
| `pushedAt` | string | `pushed_at` | 最近推送时间 |
| `updatedAt` | string | `updated_at` | 最近更新时间 |
| `defaultBranch` | string | `default_branch` | 默认分支 |
| `pages` | object | `/repos/{full_name}/pages` | 见 §3 |

## 3. Pages 子结构（`pages`）

| 字段 | 类型 | 说明 |
|---|---|---|
| `enabled` | boolean | `has_pages=true` 且 API 返回配置对象时为 `true` |
| `status` | string | Pages 状态（如 `built` / `building`） |
| `url` | string | Pages 访问地址 |
| `cname` | string | 自定义域名（空为 `""`） |

未启用 Pages（`has_pages=false` 或 API 404）时仅返回 `{ "enabled": false }`。

## 4. 变更检测规则（`diff_repos`）

| 变更类型 | 判定 |
|---|---|
| `added`（新增） | `fullName` 出现在本次而不在上次 |
| `removed`（移除） | `fullName` 出现在上次而不在本次 |
| `archived`（新归档） | 两次均存在，本次 `archived=true` 且上次为 `false` |
| `unarchived`（取消归档） | 两次均存在，上次 `archived=true` 且本次为 `false` |

## 5. 渲染与门禁

- **自动总览**：[`reference/repo-inventory.md`](reference/repo-inventory.md) 由 `render_inventory_md()` 生成，含标头/front-matter、清点时间、总数与分组织计数、变更摘要、仓库表格与复现命令；**请勿手改**。
- **README**：[`../README.md`](../README.md) 为人工门面，不再被脚本覆盖。
- **`--check`**：仅取本次 `repos` 与磁盘 `data/repos.json` 的 `repos` 做深比较；一致返回 `0`，陈旧返回 `1`，缺 token 返回 `2`。
- **运行环境**：`GITHUB_TOKEN` 或 `GH_TOKEN`（CI 注入 `secrets.GITHUB_TOKEN`）；所有请求经 `_assert_safe_url()` 白名单（仅 `https://api.github.com`）。

## 6. 关联数据资产

| 文件 | 主键 / 口径 | 维护方式 |
|---|---|---|
| `YYC3-APP-HUB.html` → `REPO_SITES` | `titleEn` → 域名（154 条 / 146 唯一域名） | 人工维护，改后校验脚本语法 |
| `YYC3-项目域名总览.md` | 同 `REPO_SITES` 派生 | 按 HTML 同步导出（2026-12-25 对齐为 154 条） |
| `data/repos.json` | `fullName` | 每周脚本自动刷新 |

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
