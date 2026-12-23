# 数据字典

## policy_manifest.csv

| 字段 | 类型 | 含义 |
|---|---|---|
| `policy_id` | 文本 | 仓库内唯一编号，如 `POLICY_0001` |
| `repository_path` | 文本 | PDF在仓库内的相对路径 |
| `source_filename_cleaned` | 文本 | 去除“是PMC/否PMC”标签后的来源文件名 |
| `title` | 文本 | 去除层级前缀、PMC标签和扩展名后的政策标题 |
| `scope` | 分类 | `中央`、`地方`或`未识别` |
| `pmc_selected` | 布尔值 | 是否存在于最终PMC原始文本目录；这是最终入选判定字段 |
| `pmc_selection_filename_cleaned` | 文本 | PMC目录中对应的清理后文件名；未入选则为空 |
| `page_count` | 整数 | `pdfinfo`读取的PDF页数；无法读取时为空 |
| `size_bytes` | 整数 | PDF文件字节数 |
| `sha256` | 文本 | 文件内容的SHA-256校验值 |
| `pdf_valid` | 布尔值 | `pdfinfo`是否能够成功解析该文件 |

## pmc_selected.csv

这是 `policy_manifest.csv` 中 `pmc_selected=true` 的子集，字段含义相同。

## 判定原则

PMC入选状态通过文件内容校验值匹配，不依赖旧文件名中的“是PMC/否PMC”。旧标签不会写入仓库数据清单。
