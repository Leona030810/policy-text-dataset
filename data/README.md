# 数据目录说明

## raw/pdfs

保存从总政策PDF目录复制而来的只读原始文件。文件内容不做修改，只将文件名统一替换为稳定编号。

## metadata

- `policy_manifest.csv`：全部政策文件的主清单。
- `pmc_selected.csv`：最终PMC入选文件的子集清单。
- `build_summary.json`：构建数量、体积和校验结果。

后续如生成OCR文本、分词结果或模型输入数据，应新建 `processed/` 目录，不要覆盖 `raw/pdfs/`。
