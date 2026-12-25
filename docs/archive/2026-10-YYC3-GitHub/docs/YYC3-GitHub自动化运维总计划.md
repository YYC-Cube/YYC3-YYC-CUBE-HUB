---
file: YYC3-GitHub自动化运维总计划.md
description: YYC³ GitHub 三源（个人/组织/NAS GitBucket）自动化运维总计划 — 拓扑、里程碑、缓办、ops-hub 下一阶段与执行模式
author: YanYuCloudCube Team <admin@0379.email>
version: v1.0.0
created: 2026-10-29
updated: 2026-10-29
status: active
tags: [规划],[GitHub],[自动化运维],[ops-hub],[GitBucket]
category: project
language: zh-CN
audience: developers,managers
complexity: intermediate
project: yyc3-github-ops
related_docs: docs/YYC3-多仓库治理任务规划.md,docs/YYC3-项目全景分析-指导文档.md,docs/YYC3-运维日志.md
---

<div align="center">

# YYC³ GitHub 自动化运维总计划

**三源一机 · 分区治理 · 自动化巡检**

</div>

---

## 0. 文档定位

本文是《YYC3-多仓库治理任务规划》（战略层，90+ 仓治理总纲）之下的**执行层总计划**，承接 2026-10-24 环境审计与 2026-10-29 本地治理成果，统领后续 ops-hub 自动化建设。执行明细见《YYC3-运维日志》。

---

## 1. 资产拓扑（三源一机）

| 源 | 标识 | 规模 | 接入方式 |
|---|---|---|---|
| GitHub 个人 | **YYC-Cube** | ~104 仓（真身开发区） | `git@github.com:YYC-Cube/<repo>.git`（id_ed25519） |
| GitHub 组织 | **YanYuCloudCube** | 6 仓（YYC3-Family-AI、yyc3-i18n-core、.github、YYC3-AI-PAI、YYC3-FAmily-Pai、YYC3-QATS） | `git@github.com:YanYuCloudCube/<repo>.git`（YYC-Cube 成员身份可推） |
| NAS GitBucket | **yyc3-45**（主机名 YanYuCloudCube） | root 账号下 3+ 仓（本地存储端） | `ssh://gitbucket-yyc3/root/<repo>.git`（29418 直连，已验证） |
| 本机 | MacBook M4 Max + ZCode | 运维执行中枢 | gh CLI v2.103.0（YYC-Cube 激活 / YanYuCloud 备用） |

**NAS GitBucket 要点**：Docker 容器运行（8080 HTTP / 29418 SSH，Apache SSHD 2.17.1）；SSH 已于 2026-10-29 经管理接口启用（同时补齐 baseUrl=http://192.168.3.45:8080）；29418 在 LAN 与 Tailscale 双路径直连可达，**无防火墙限制**；SSH URL 必须带前导斜杠（`ssh://` 形式），scp 写法不可用。

---

## 2. 本地分区规范（/Users/yanyu/YYC-Cube）

| 区 | 定义 | 规模 |
|---|---|---|
| `personal/` | 个人账号克隆（**真身开发区**） | 100 仓 |
| `org/` | 组织克隆（.github → dot-github） | 6 仓 |
| `nas/` | NAS GitBucket 克隆 | 3 仓 |
| `upstream/` | 第三方上游参考（只读，tools/ 等） | — |
| `projects/` | 未纳入 git 的本地项目（待补版本管理） | 7 项 |
| `_misc/` | patch、资产目录、非 git 归档 | 11 项 |

配套：`scripts/reclassify-repos.zsh`（按 origin 分区迁移）、`scripts/repo-inventory.sh`（重新生成根目录 `REPOS-INVENTORY.md` 底册）。

**同名双胞胎裁决（2026-10-29）**：YYC3-AI-PAI、YYC3-i18n-Core 两对仓 **个人仓为发布源/真身**，组织仓为过时镜像（org/yyc3-i18n-core 最后提交即归档声明）。

**另一资产点**：`/Users/yanyu/YANYUCLOUDCUBE/YYC3-GitHub/` 为多仓库治理工具与文档中枢（三个 HUB 操作中心 + scripts/ + docs/），本文档体系即驻留于此。

---

## 3. 里程碑时间线

| 日期 | 里程碑 | 状态 |
|---|---|---|
| 2026-09-24 | 《多仓库治理任务规划》v1.2 发布 | ✅ |
| 2026-10-24 | 环境审计：gh 双账号、112 仓全量清点、混淆点识别 | ✅ |
| 2026-10-29 | 三源四区迁移（0 冲突）+ 组织 6 仓克隆 + 双胞胎裁决 + 清单固化 | ✅ |
| 2026-10-29 | YYC3-AI-PAI 主仓审核：2 文档推送（714daa2，变基于 Dependabot #1-#4 之上） | ✅ |
| 2026-10-29 | GitBucket SSH 启用 + 公钥登记 + 3 仓切换 SSH（全绿） | ✅ |
| 2026-10-29 | 29418 直连优化（去 ProxyJump 跳板）+ 本文档体系建立 | ✅ |

---

## 4. 待裁决与缓办

| 优先级 | 事项 | 状态 |
|---|---|---|
| 🔴 待裁决 | personal/YYC3-AI-PAI 工作区 README 误输入污染（未入库）——待用户批示"还原/保留" | ⏸ |
| 🟡 缓办(批示) | `projects/` 7 个项目 git init + 建远程 + 首推 | ⏸ |
| 🟡 缓办(批示) | personal/YYC3-MiniMax 补建远程 | ⏸ |
| 🟢 建议 | `_misc/YYC3-APP-HUB.html` 与 YYC3-GitHub/ 原件 MD5 相同，可删除副本 | ⏸ |
| 🟢 建议 | 核实 gh 第二账号 YanYuCloud 用途 | ⏸ |

---

## 5. 下一阶段：ops-hub 建设（待启动）

1. 组织下创建 **YanYuCloudCube/ops-hub** 仓库，clone 至 ZCode 工作区；
2. 初始化结构：`.github/workflows/`、`scripts/ops/`、`docs/runbook.md`、`reports/`、`AGENTS.md`（约定：org 仓只走 PR、main 分支保护、报告入 reports/、禁改清单）；
3. 首个工作流 `daily-inspect.yml`：cron `0 1 * * *`（UTC，= 北京 09:00），巡检报告自动提交回仓库；secrets 只经 `gh secret set`；
4. `repo-inventory.sh` 纳入定时刷新，底册永不过期；
5. 内网节点（yyc3-* 系列）巡检走 **ZCode 本地定时自动化**（云端 runner 不可达内网）。

---

## 6. 执行模式（A-E）

| 模式 | 机制 | 适用 |
|---|---|---|
| A 本地直连 | ZCode clone→变更→push/PR | 日常开发、脚本与工作流拟定 |
| B Actions 托管 | ZCode 拟定 workflow，云端 cron 执行 | 无人值守巡检/备份/仓库卫生 |
| C 本地定时 | ZCode Automations 定时会话 | 内网节点运维（yyc3-*） |
| D Issue 驱动 | Issue 打标→扫描→执行→回写 | 团队工单化协作（进阶） |
| E Webhook | 事件触发 headless 执行 | 秒级响应场景（远期） |

**推荐组合：A + B + C**。

---

## 7. 安全基线

1. org 仓 main 分支保护（禁直推、required review）；CODEOWNERS 管 `.github/`；
2. fine-grained PAT 最小权限 + org SSO 授权；
3. 密钥只进 Actions Secrets / 本地 keyring，`.gitignore` 兜底；文档与代码**永不记录密码**；
4. 每次远程操作先报告 host/账号/仓库，意图不符即停；
5. GitBucket 管理口令建议定期轮换（本次会话中曾在聊天中出现，建议近期更换）。

---

## 8. 工具资产图

```
YanYuCloudCube/YYC3-GitHub/            ← 治理中枢
├── docs/                              ← 文档日志体系（本文档所在）
│   ├── README.md                      # 索引与规范
│   ├── YYC3-GitHub自动化运维总计划.md  # 本文
│   ├── YYC3-运维日志.md               # 执行日志（追加式）
│   ├── YYC3-多仓库治理任务规划.md      # 战略层 v1.2
│   └── YYC3-项目全景分析-指导文档.md   # 93 项目评估底册
├── scripts/                           # ledger/ gh-batch/ ai-prompts/ sync-yyc-cube-hub.js 等
├── YYC-CUBE-HUB.html                  # 仓库矩阵操作中心
├── YYC3-APP-HUB.html                  # 项目全景分析中心（i18n 模块化）
└── YYC3-PORTFOLIO-HUB-OFFLINE.html    # 单文件操作中心

~/YYC-Cube/                            ← 仓库四区 + scripts + REPOS-INVENTORY.md
```

**HUB 定位**：CUBE-HUB 面向"仓库矩阵操作"（联动 sync-yyc-cube-hub.js）；APP-HUB 面向"项目全景分析"（标准/模板/CI-CD/部署/运维/规划六模块，i18n）；PORTFOLIO 为离线版项目卡片中心。

---

## 9. 关键接入参数（速查）

```ssh-config
# ~/.ssh/config（均已验证）
Host gitbucket-yyc3        # NAS GitBucket SSH（直连；外出改 HostName=100.65.172.88）
  HostName 192.168.3.45
  Port 29418
  User root
  IdentityFile ~/.ssh/id_ed25519_yyc3
Host yyc3-45               # NAS 管理 SSH（Tailscale, uid=0）
  HostName 100.65.172.88
  Port 9557
  User YYC3
Host github.com            # GitHub（个人 YYC-Cube；组织仓同钥可用）
  IdentityFile ~/.ssh/id_ed25519
```

- 底册刷新：`zsh ~/YYC-Cube/scripts/repo-inventory.sh`
- 底册位置：`~/YYC-Cube/REPOS-INVENTORY.md`
