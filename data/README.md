# 数据目录说明 / Data Directory

本目录记录中国机构养老政策研究（2014–2026）的原始政策文件、样本清单和文本预处理流程。原始 PDF 归档、主题建模语料和 PMC 评价样本用途不同，分别统计。

This directory documents the source policy files, sample inventories, and text preprocessing workflow for the study of China's institutional elder care policies (2014–2026). The PDF archive, topic-modeling corpus, and Policy Modeling Consistency (PMC) sample serve different purposes and are counted separately.

## 样本范围 / Dataset Scope

| 用途 / Purpose | 统计单位 / Unit | 数量 / Count |
| --- | --- | ---: |
| 原始政策归档 / Source archive | 入库政策 PDF / Archived policy PDFs | 106 |
| 主题建模 / Topic modeling | 纳入政策 / Included policies | 100（中央 / central: 28；地方 / local: 72） |
| 主题建模 / Topic modeling | 文本块 / Text blocks | 3,771 |
| PMC 评价 / PMC evaluation | 有目的选取的政策 / Purposively selected policies | 12 |

原始 PDF 归档不等同于建模样本。核对纳入情况时，请结合政策主清单和研究的样本筛选记录；PMC 样本以入选清单为准。

The PDF archive is not the topic-modeling sample. Use the policy manifest and the study's screening records to verify inclusion decisions. The PMC selection list identifies the policies evaluated with the PMC framework.

## 文件结构 / Directory Structure

| 路径 / Path | 说明 / Description |
| --- | --- |
| `raw/pdfs/` | 原始政策 PDF。文件名统一为稳定编号，文件内容不变。 / Source policy PDFs renamed with stable identifiers; file contents are unchanged. |
| `metadata/policy_manifest.csv` | 原始政策文件主清单。 / Master inventory of archived policy files. |
| `metadata/pmc_selected.csv` | PMC 评价入选政策清单。 / List of policies selected for PMC evaluation. |
| `metadata/build_summary.json` | 归档构建摘要，包括文件数量和校验信息。 / Archive build summary, including file counts and validation information. |

## 文本预处理 / Text Preprocessing

预处理流程生成以下两个工作簿。文件名用于标识处理阶段，并不表示文件已在本仓库发布。

The preprocessing workflow produces the following two workbooks. The filenames identify processing stages and do not imply that the files are available in this repository.

- `01_segmentation_and_top50_terms.xlsx`：分词结果，以及按文本块覆盖数排序的前 50 个词项。 / Segmented text and the 50 terms ranked highest by text-block coverage.
- `02_stopword_removed_text.xlsx`：去除停用词后的分词结果。 / Tokenized text after stopword filtering.

两个工作簿对应同一批 3,771 个文本块。请按 `数据块编码` 对齐，而不是按 Excel 行号。停用词过滤后有 3 条记录未保留词项；这不意味着原文为空，也不能据此判断这些记录是否被排除出主题建模。

Both workbooks correspond to the same 3,771 text blocks. Match records using `数据块编码` (text-block ID), not spreadsheet row numbers. Three records contain no tokens after stopword filtering. This does not mean their source text was empty or that they were excluded from topic modeling.

## 与最终论文 v4 的对应关系 / Relationship to the Final Manuscript (v4)

最终论文报告 **22 个主题**：3,771 个文本块中，2,735 个归入主题，1,036 个保留为离群文本块。引用主题占比时，请注明分母是全部 3,771 个文本块，还是仅 2,735 个已归类文本块。

The final manuscript reports **22 topics**. Of the 3,771 text blocks, 2,735 were assigned to topics and 1,036 were retained as outliers. When reporting topic shares, specify whether the denominator is all 3,771 blocks or only the 2,735 classified blocks.

复现 BERTopic 时，请区分用于生成语义向量的完整文本 `block_text`，以及用于提取主题关键词的分词文本。复现最终结果还需要使用最终运行所用的词典、停用词表、代码、参数配置和随机种子。

To reproduce the BERTopic analysis, distinguish the full text in `block_text`, used for semantic embeddings, from the tokenized text used to extract topic keywords. Reproducing the final results also requires the dictionaries, stopword list, code, model configuration, and random seed used in the final run.

新增或重新生成衍生数据时，请勿覆盖 `raw/pdfs/` 中的原始文件。

Do not overwrite the source files in `raw/pdfs/` when adding or regenerating derived data.
