# 贡献指南 · CONTRIBUTING

感谢关注 YYC³ Cube Hub！贡献前请先阅读 [团队标准规范 SSOT 指针](docs/standards/README.md)（统一事实源：`~/YYC-Cube/YYC3-团队通用-标准规范/`）。

## 分支规范

| 分支 | 用途 |
|---|---|
| `main` | 稳定线（受保护，PR 进入） |
| `feat/<主题>` | 功能开发 |
| `fix/<主题>` | 缺陷修复 |
| `docs/<主题>` | 文档 |
| `dependabot/*` | 依赖机器人（自动） |

## 提交规范（Conventional Commits）

```text
feat: 新功能        fix: 缺陷修复       docs: 文档
style: 格式         refactor: 重构      perf: 性能
test: 测试          build: 构建         chore: 杂务
```

示例：`docs(readme): 统一 README 门面与徽章体系`

## 贡献流程

1. 建分支（`feat/` / `fix/` / `docs/`）
2. 开发 + 自测：
   ```bash
   python3 -m unittest discover -s tests -v
   python3 -m py_compile scripts/inventory.py
   ```
   涉及清点逻辑时加跑 `GITHUB_TOKEN=$(gh auth token) python3 scripts/inventory.py --check`
3. 提交（遵循上述规范，一次提交一件事；同步更新 `docs/CHANGELOG.md`）
4. Push 并发起 PR（关联 Issue，说明验证方式；基线分支 `main`）
5. 通过 CI（`ci.yml`）与维护者审查后合并

> 文档类修改请同时检查相对链接与锚点；HTML 修改请用 Node 校验内联脚本语法，并保持 `REPO_SITES` 与 `YYC3-项目域名总览.md` 一致。

## 许可

贡献即同意以 [MIT](LICENSE) 许可授权贡献内容。

---

> ***YanYuCloudCube™（YYC³）***
> *言启象限 | 语枢未来 · Words Initiate Quadrants, Language Serves as Core for Future*
> *万象归元于云枢 | 深栈智启新纪元 · All things converge in cloud pivot; Deep stacks ignite a new era of intelligence*
> *© 2026 YanYuCloudCube™（YYC³） · YYC³ Team <admin@0379.email>*
