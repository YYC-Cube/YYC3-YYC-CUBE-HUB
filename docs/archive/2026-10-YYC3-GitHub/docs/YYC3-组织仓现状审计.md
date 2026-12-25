---
file: YYC3-组织仓现状审计.md
description: YanYuCloudCube 组织 6 仓现状审计与处置建议 — 值守声明、逐仓体检表、健康债清单、治理路线
author: YanYuCloudCube Team <admin@0379.email>
version: v1.0.0
created: 2026-10-29
updated: 2026-10-29
status: active
tags: [审计],[组织仓],[YanYuCloudCube],[治理],[值守]
category: ops
language: zh-CN
audience: developers,managers
complexity: intermediate
project: yyc3-org-ops
related_docs: docs/YYC3-GitHub自动化运维总计划.md,docs/YYC3-运维日志.md,docs/YYC3-多仓库治理任务规划.md
---

<div align="center">

# YYC³ 组织仓现状审计（YanYuCloudCube）

**值守声明：自 2026-10-29 起，本会话（ZCode 智能体）负责组织 YanYuCloudCube 全部项目的日常分析与审核**

</div>

---

## 一、值守范围

| 项 | 内容 |
|---|---|
| 接管时间 | 2026-10-29 |
| 管辖对象 | 组织 `YanYuCloudCube` 全部 6 仓（及后续新增仓库） |
| 本地工作副本 | `/Users/yanyu/YYC-Cube/org/`（6 克隆，当前全部干净且与远程同步） |
| 执行身份 | YYC-Cube（组织唯一成员，具备完全管理权） |
| 写入纪律 | org 仓一律走 PR；main 直推仅限 `.github` profile 类微改并逐次留痕 |

---

## 二、逐仓体检表（数据截至 2026-10-29）

| 仓库 | 最后推送 | 体积 | main保护 | 工作流 | 近90天提交 | 贡献者 | 体检结论 |
|---|---|---|---|---|---|---|---|
| **YYC3-FAmily-Pai** | 2026-10-09 | ⚠️ **226MB** | ❌ 无 | 5 个（ci/docs/packages-ci/release/renovate） | **30** ✅ | 5 | **唯一活跃旗舰**，守护重点 |
| YYC3-Family-AI | 2026-07-01 | 6.3MB | ✅ 有 | ⚠️ 9 个并存 | 0 | 2 | 停滞 + 健康债（见四.1） |
| YYC3-QATS | 2026-05-22 | 2.4MB | ❌ 无 | ci.yml | 0 | 1 | 停滞 + **无 License** |
| YYC3-AI-PAI | 2026-04-19 | 2.8MB | ❌ 无 | ci.yml | 0 | 1 | 过时镜像（真身=个人仓），建议归档 |
| yyc3-i18n-core | 2026-10-06 | 113KB | ✅ 有 | ci.yml | 1（归档声明） | 1 | ✅ 已官方归档（archived=true） |
| .github | 2026-04-14 | 21KB | ❌ 无 | 无 | 0 | 1 | 组织门面，内容薄弱 |

其他：组织成员仅 `YYC-Cube` 一人；除 Family-AI（5 个开放 Issue，全部为 Dependabot CI 动作升级）与两个镜像仓外，各仓无积压 PR；本地 6 克隆全部同步且无未提交变更。

---

## 三、定位裁定（结合双胞胎裁决）

```
开发层（真身）                     发布/展示层（组织）
personal/YYC3-AI-PAI        ──→    org/YYC3-AI-PAI（过时，建议归档）
personal/YYC3-i18n-Core     ──→    org/yyc3-i18n-core（已归档 ✅）
personal/(开发)              ──→    org/YYC3-FAmily-Pai（⭐ 活跃旗舰，持续演进）
—                                   org/YYC3-Family-AI（独立产品，待复活或归档）
—                                   org/YYC3-QATS（独立产品，停滞）
—                                   org/.github（组织门面）
```

---

## 四、健康债清单（按优先级）

### 🔴 P1 — YYC3-FAmily-Pai：体积与保护双缺口
1. **226MB 体积异常**（同类仓 2~6MB）：疑似媒体/模型/构建产物入库。clone 变慢、历史不可瘦身。→ 建议：盘点大文件（`git rev-list --objects --all` 排序），媒体迁 LFS 或外链 CDN，评估 `git filter-repo` 瘦身的可行性与代价；
2. **main 无分支保护**：唯一活跃仓反而裸奔。→ 建议：立即开启（禁直推 + required review 1 + 要求状态检查）。

### 🟠 P2 — YYC3-Family-AI：复活或归档，二选一
1. **9 个 CI/CD workflow 并存**（basic/enhanced/advanced/complete/intelligent…明显为迭代试验残留）→ 精简为 2~3 个（CI + Pages 部署 + code-scanning）；
2. **5 个 Dependabot PR 积压 + 6 个 dependabot 分支** → 逐个合并（CI 动作升级风险低）后 `git push origin --delete` 清理分支；
3. 若近期无复活计划 → 转"归档"状态并写入 README 指引。

### 🟠 P3 — 保护与规范补齐
1. `YYC3-QATS`、`YYC3-AI-PAI`、`.github` 开启 main 保护；
2. `YYC3-QATS` 补 LICENSE（其余仓均 MIT）；
3. `YYC3-AI-PAI` 组织仓执行归档（archived=true），README 顶部加"过时镜像→个人仓"指引（对齐 i18n-core 先例）。

### 🟡 P4 — 组织门面与治理结构
1. `.github` 仓升级：org profile README、CONTRIBUTING/CODEOWNERS/issue 模板等 community health files；
2. **单成员组织风险**：企业侧实际为单人多组织形态，建议至少明确"组织=发布层"的书面定位（本文档即载体），后续按需吸纳成员；
3. 为 6 仓补 topics 与描述，改善组织页可读性。

---

## 五、值守动作计划（本会话）

| 周期 | 动作 |
|---|---|
| 每次会话 | 先读本审计 + 运维日志最新条目；`org/` 六克隆 `git fetch` 核对同步 |
| 每周建议 | 六仓 pushed_at / open PR / Issue 增量巡检（ops-hub 建成后自动化） |
| 变更纪律 | P1~P4 各项处置**逐项报批后执行**；所有写入走 PR 并在《运维日志》留痕 |
| 升级路径 | ops-hub 落地后，本表转为自动巡检报告的数据源 |

---

## 六、审核结论

组织当前呈"**一活多滞**"形态：YYC3-FAmily-Pai 独扛活跃度（且带体积隐患），其余五仓处于停滞/镜像/门面状态。最优先三项：**FAmily-Pai 开启 main 保护 → 体积盘点 → Family-AI 健康债清理（或归档）**。全部处置动作待批示后分批执行。

---

## 七、处置进展（2026-10-29 · P1/P2 批次）

| 项 | 结果 |
|---|---|
| P1a FAmily-Pai main 保护 | ✅ 已开启：禁 force-push/删除 + 对话须解决；enforce_admins=false 保留所有者绕行 |
| P1b 226MB 盘点 | ✅ 定谳：元凶 `.pnpm-store/v10/files/` 包管理缓存入库且活在历史（Top20 大文件几乎全部来源于此）；`.gitignore` 已有条目无复发风险；**历史重写（filter-repo + force-push）属破坏性操作，待批示** |
| P2a 5 个 Dependabot PR | ⚠️→✅ CI 全红（每 PR 5-6 failures）且 #22 有冲突，无法安全合并 → 已关闭并留言，Dependabot 将基于整合后管线重新出题 |
| P2b 分支清理 | ✅ 5 个 dependabot 分支已删；远程仅剩 `main` + `gh-pages` |
| P2c 工作流整合 | ✅ **PR#35 已合并**（squash `2c9013a`）：10→2（ci.yml + code-scanning.yml） |

**PR#35 顺带修复的 main 四处存量损坏**（此前无人知晓——正是 Dependabot Updates 连续数月失败、PR 全红的根因）：
1. `pnpm-lock.yaml` 段内重复键 `dompurify@3.4.8`（packages/snapshots 各一处）；
2. lockfile 与 package.json 声明漂移（@tailwindcss/vite、@vitest/coverage-v8）；
3. `calendar.tsx` 停留 react-day-picker v8 API（全仓唯一 TS 错误）→ 完整迁移 v10 ClassNames 并移除类型强转；
4. CI Node 20 webcrypto 与 jsdom 测试栈 realm 不兼容（21 用例仅 Node 20 失败、Node 22 全过）→ 运行时升 22。

**合并后 main 状态**：CI 全绿（install → lint → typecheck → test 3378 例 → build）。

---

## 八、处置进展（2026-10-29 · 历史重写 + P3/P4 批次）

| 项 | 结果 |
|---|---|
| FAmily-Pai 历史重写 | ✅ **pack 222.4MB → 126.7MB（-43%）**：45,121 个 `.pnpm-store` 文件从全部历史清除（含旧 main 树内 45,121 个——本地副本检出滞后故此前未显现）；156 提交 / 8 tags 完整保留；安全网 bundle 221MB 存于 `~/YYC-Cube/backups/`；保护短暂解除后已原参数恢复 |
| AI-PAI 组织仓归档 | ✅ npm 溯源证据链：`@yyc3/ai-pai` 与 `@figma/my-make-file` 均 404 未发布；生态实证 `@yyc3/i18n-core` 在 org 归档次日（10-07）经 GitHub Actions OIDC 从**个人仓**发布 → 真源=个人仓；README 归档声明已推送 + `archived=true`。**遗留建议**：真身仓发布时沿用 org 侧规划的包名 `@yyc3/ai-pai` |
| QATS | ✅ MIT License（PR#1 已合并）+ main 保护开启 |
| .github 门面 | ✅ PR#1 合并：仓库矩阵（审计版）、组织级 Issue/PR 模板、CODEOWNERS、.gitignore；main 保护开启 |
| topics/descriptions | ✅ 4 个活跃仓 topics 规范化 + QATS/.github description（归档仓元数据冻结属预期） |
| Family-AI Dependabot | ⏳ 暂无新题；清单刷新后 24h 内预期重新出题——**值守常规：绿灯即合并** |

**组织六仓终态**：4 活跃（FAmily-Pai 🟢 / Family-AI 🟡 / QATS 🟡 / .github 🟢，全部 main 受保护、全部 MIT、全部有 topics）+ 2 规范归档镜像（yyc3-i18n-core / YYC3-AI-PAI）。
