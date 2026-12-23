# 养老机构政策文本数据集

本仓库用于保存政策文本分析研究的初始PDF资料、PMC分析入选清单和可复核的文件元数据。

## 数据概况

- `data/raw/pdfs/`：政策PDF原始文件的仓库副本，统一使用稳定编号命名。
- `data/metadata/policy_manifest.csv`：全部政策文件的清单、标题、层级、页数、文件大小和SHA-256校验值。
- `data/metadata/pmc_selected.csv`：最终进入PMC分析的政策文件清单。
- `docs/data_dictionary.md`：清单字段定义。
- `docs/data_quality_report.md`：构建时自动生成的数据质量检查结果。
- `scripts/build_repository_dataset.py`：从原始目录重建仓库数据结构的脚本。
- `scripts/verify_repository.py`：复核PDF数量、路径、大小和SHA-256校验值。

## 关键处理规则

1. 总政策库是唯一的PDF正文来源。
2. PMC最终入选状态以“进行PMC的政策原始文本”目录中的文件内容为准，通过SHA-256校验值匹配。
3. 原文件名中的“是PMC/否PMC”已从仓库副本及元数据标题中移除，不作为最终分类依据。
4. PMC入选PDF不重复保存，而是在清单中通过 `pmc_selected=true` 标识。
5. macOS生成的 `._*` 和 `.DS_Store` 文件不进入仓库。
6. 原始目录不会被修改，仓库保存的是整理后的副本。

## 文件命名

PDF统一命名为：

```text
POLICY_0001.pdf
POLICY_0002.pdf
...
```

原始政策标题和清理后的来源文件名保存在 `policy_manifest.csv`，避免超长中文文件名、文件名截断和跨平台兼容问题。

## 使用建议

- 将 `data/raw/pdfs/` 视为只读原始层，不直接覆盖文件。
- 后续提取文本时写入新的 `data/processed/` 目录，并保留处理脚本。
- 新增政策时重新运行构建脚本或同步更新清单与校验值。
- 提交前先执行 `git status`，确认没有临时文件、密钥或个人敏感信息。

## GitHub上传

当前PDF集合适合通过 GitHub Desktop 或 Git 命令上传，不建议用网页逐个拖拽。仓库应设置为 **Private**。

上传前可执行完整性复核：

```bash
python3 scripts/verify_repository.py
```

首次上传前需要配置Git提交身份并建立首个提交：

```bash
git config user.name "你的姓名"
git config user.email "你的GitHub邮箱或noreply邮箱"
git add .
git diff --cached --stat
git commit -m "Initial import of policy text dataset"
```

```bash
git remote add origin https://github.com/你的用户名/你的私有仓库名.git
git push -u origin main
```

完整操作见：

- `docs/web_upload_steps.md`：网页版分批上传（推荐给不使用Git客户端的情况）。
- `docs/github_upload_steps.md`：GitHub Desktop与命令行上传。

本仓库未为第三方政策PDF授予再许可。公开、共享或再发布前，应核对原发布机关、来源网站条款及研究机构要求。
