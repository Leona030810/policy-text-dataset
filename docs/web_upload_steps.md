# GitHub网页版上传步骤

本数据集已拆分为三个网页上传批次。这样可以避开GitHub网页端单次最多100个文件的限制。

## 一、创建私有仓库

1. 登录GitHub。
2. 点击页面右上角的 `+`。
3. 选择 `New repository`。
4. `Repository name` 填写 `policy-text-dataset`。
5. `Description` 可填写“养老机构政策文本及PMC分析初始数据”。
6. 可见性选择 `Private`。
7. 不要勾选添加README、`.gitignore`或许可证，因为上传包中已经包含这些文件。
8. 点击 `Create repository`。

## 二、上传第一批

1. 在新仓库页面点击 `uploading an existing file`；如果没有该链接，点击 `Add file` → `Upload files`。
2. 在Finder中打开 `policy-text-web-upload-batches/batch-01`。
3. 按 `Command + Shift + .` 显示隐藏文件，确保 `.gitignore` 和 `.gitattributes` 可见。
4. 按 `Command + A` 选择batch-01里面的全部内容。
5. 把所选内容拖入GitHub的上传区域。
6. 注意：拖动的是batch-01里面的内容，不要把batch-01文件夹本身拖进去。
7. 等待全部文件显示上传完成。
8. Commit message填写 `Upload repository metadata and PDF batch 1`。
9. 选择直接提交到 `main`，点击 `Commit changes`。

## 三、上传第二批和第三批

回到仓库的 `Code` 页面，依次操作：

1. `Add file` → `Upload files`。
2. 打开 `batch-02`，选择其内部全部内容并拖入。
3. 提交说明填写 `Upload PDF batch 2`，提交到 `main`。
4. 再次选择 `Add file` → `Upload files`。
5. 打开 `batch-03`，选择其内部全部内容并拖入。
6. 提交说明填写 `Upload PDF batch 3`，提交到 `main`。

GitHub会把三个批次中相同的 `data/raw/pdfs/` 路径合并，不会建立三个数据目录。

## 四、上传后核对

1. 仓库名称旁必须显示 `Private`。
2. `data/raw/pdfs/` 中应有106份PDF。
3. PDF名称应从 `POLICY_0001.pdf` 连续到 `POLICY_0106.pdf`。
4. `data/metadata/policy_manifest.csv` 应存在。
5. `data/metadata/pmc_selected.csv` 应存在并包含12条PMC记录。
6. 仓库中不应出现 `batch-01`、`batch-02` 或 `batch-03` 顶层目录；如果出现，说明拖拽层级错误。

## 网页上传限制

当前数据最大单文件约19.95 MiB，低于GitHub网页端25 MiB的单文件限制。三个上传批次均少于100个文件。
