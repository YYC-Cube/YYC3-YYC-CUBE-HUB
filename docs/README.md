---
file: README.md
title: YYC³ Cube Hub 文档导航
description: YYC³ Cube Hub 文档中心索引 — 架构、开发、数据模型、运维、参考、归档、日志与团队规范指针
author: YYC³ Team <admin@0379.email>
version: v1.0.0
created: 2026-12-25
updated: 2026-12-25
status: active
tags: [docs, index, navigation, yyc3, cube-hub]
category: reference
language: zh-CN
audience: developers,managers,operations
complexity: basic
---

# YYC³ Cube Hub 文档导航

> **_YYC³_**（YanYuCloudCube™ · 注册商标）
> _言启象限 | 语枢未来_
> **_Words Initiate Quadrants, Language Serves as Core for Future_**
> _万象归元于云枢 | 深栈智启新纪元_
> **_All things converge in cloud pivot; Deep stacks ignite a new era of intelligence_**

---

本目录是 **YYC³ Cube Hub（仓库矩阵数据底座）** 的文档中心。仓库门面见 [README](../README.md)，规范 SSOT 见 [standards/README.md](standards/README.md)。

## 🧭 文档地图

```mermaid
flowchart LR
  R["🏠 README.md<br/>项目门面"] --> D["📚 docs/README.md<br/>文档导航"]
  D --> A["🏗️ architecture.md<br/>系统架构"]
  D --> V["🧑‍💻 development.md<br/>开发指南"]
  D --> M["🗃️ data-model.md<br/>数据字典"]
  D --> O["🚀 ops.md<br/>运维与自动化"]
  D --> C["📝 CHANGELOG.md<br/>变更日志"]
  D --> F["📊 reference/repo-inventory.md<br/>仓库总览（自动）"]
  D --> S["📏 standards/README.md<br/>团队规范指针"]
  D --> X["🗄️ archive/README.md<br/>旧文档归档"]
  D --> L["🧾 logs/<br/>会话日志"]
```

## 📚 核心文档

| 文档 | 说明 |
|---|---|
| [架构说明](architecture.md) | 系统边界、模块职责、Mermaid 架构/模块/交互图与设计原则 |
| [开发指南](development.md) | 环境要求、克隆运行、测试覆盖、CI、编码与提交规范、调试排查 |
| [数据字典](data-model.md) | `data/repos.json` 字段、变更检测规则、渲染与 `--check` 口径 |
| [运维与自动化](ops.md) | 每周清点、CI 工作流、Gitea 源仓 → GitHub 镜像、徽章体系说明 |
| [变更日志](CHANGELOG.md) | 版本与文档架构变更记录 |
| [文档写作规范](#文档写作与校验) | 标头/标尾、相对链接、锚点与链接校验 |

## 🗂️ 数据与可视化参考

| 资产 | 说明 |
|---|---|
| [仓库总览（自动生成）](reference/repo-inventory.md) | 双组织全量仓库清单（stars / 语言 / 最近推送 / Pages / 归档），由 `scripts/inventory.py` 生成（本地运行 → Gitea PR；`inventory.yml` 仅手动只读 `--check`） |
| [YYC3-APP-HUB.html](../YYC3-APP-HUB.html) | 单文件交互式「项目全景分析中心」：178 份项目档案、149 项五维评分、154 条域名映射 |
| [YYC3-项目域名总览.md](../YYC3-项目域名总览.md) | 由 `YYC3-APP-HUB.html` 的 `REPO_SITES` 导出的域名总览（154 条映射 / 146 唯一域名 / 4 主域） |
| [data/repos.json](../data/repos.json) | 机器可读的仓库清点明细（JSON） |

## 🗄️ 治理与归档

| 文档 | 说明 |
|---|---|
| [团队标准规范指针](standards/README.md) | 指向 `~/YYC-Cube/docs/`（SSOT 26 目录 / v1.0.5；Gitea `yyc3/YYC3-Team-Docs`）；**本仓不自备规范副本** |
| [归档索引](archive/README.md) | 2026-10 / 2026-11 历史文档与脚本归档说明 |
| [会话日志](logs/2026-12-25-文档架构与README升级-会话日志.md) | 2026-12-25 文档架构与 README 升级的完整变更与验证记录 |
| [贡献指南](../CONTRIBUTING.md) · [行为准则](../CODE_OF_CONDUCT.md) · [安全政策](../SECURITY.md) · [许可证](../LICENSE) | 社区健康文件 |

## 🎨 资源

| 资源 | 说明 |
|---|---|
| `public/yyc3-family.png` | README 顶图原图（1800×450，原尺寸展示） |
| `public/yyc3-icons/` | 家族多端图标资源（web / macOS / iOS / Android / watchOS / tvOS / Windows / favicon） |
| `YYC3-APP-HUB.html` 内置 data-URI favicon | 单文件自包含，无外部 CDN/字体依赖 |

## 文档写作与校验

- 文档统一采用团队标头（front-matter 固定 13 字段）与四行署名标尾，规范见 [团队标准规范指针](standards/README.md)（SSOT：`~/YYC-Cube/docs/YYC3-团队通用-标规文档/YYC3-团队通用-标头标尾.md`）。
- 相对链接必须指向仓库内真实存在的文件；锚点必须与目标标题一致。
- 每次文档/代码变更在 [CHANGELOG.md](CHANGELOG.md) 记录一行；跨会话任务在 `docs/logs/` 留档。

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
