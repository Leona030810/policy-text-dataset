# GitHub私有仓库上传步骤

## 推荐：使用GitHub Desktop

1. 打开GitHub Desktop并登录GitHub账户。
2. 选择 `File` → `Add Local Repository`。
3. 选择本仓库目录 `policy-text-dataset-github`，不要选择它的上一级“科研助理”目录。
4. 在Changes页面确认待提交内容包括README、数据清单、106份PDF、文档和脚本。
5. 提交说明填写 `Initial import of policy text dataset`。
6. 点击 `Commit to main`。
7. 点击 `Publish repository`。
8. 仓库名称可填写 `policy-text-dataset`。
9. 务必勾选 `Keep this code private`。
10. 点击 `Publish Repository`。
11. 打开GitHub网页，确认仓库名称旁显示 `Private`。

## 上传后复核

- `data/raw/pdfs/` 应有106份PDF。
- `data/metadata/pmc_selected.csv` 应有12条数据记录，不含表头。
- `docs/data_quality_report.md` 应显示106份PDF全部可解析、12份PMC文件全部匹配。
- 仓库不应出现以 `._` 开头的macOS伴生文件。
- 数据清单和PDF文件名不应出现旧的“是PMC/否PMC”标签。

## 命令行方式

在本仓库目录中执行：

```bash
git config user.name "你的姓名"
git config user.email "你的GitHub邮箱或noreply邮箱"
python3 scripts/verify_repository.py
git add .
git diff --cached --stat
git commit -m "Initial import of policy text dataset"
gh auth login
gh repo create policy-text-dataset --private --source=. --remote=origin --push
```

当前最大单文件约19.95 MiB，普通Git可以上传，不需要Git LFS。如果今后加入超过100 MiB的单个文件，应在添加文件之前配置Git LFS。
