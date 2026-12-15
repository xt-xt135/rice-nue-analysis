# Rice NUE research kit: skill + paper reproduction

An integrated, open resource for rice nitrogen-use efficiency (NUE) research: a reusable data-analysis **skill** plus a worked **case study** that analyzes, reproduces, and validates a 2026 *Science Advances* paper.

中文版本见下方。

---

## What is in this repo

```
.
├── skill/                       # The reusable WorkBuddy skill: rice-nue-analysis
│   ├── SKILL.md                 # 5-stage NUE workflow decision tree
│   ├── references/              # Verified software docs, protocols, literature (with DOI/PMID)
│   └── scripts/nue_metrics.py   # Compute AE/PE/RE/PFP/NUEg/NUEb/NPE from phenotype tables
│
└── case-study/                  # Applied analysis of one paper
    ├── README.md
    ├── reports/
    │   ├── 01_文献分析报告.md      # Paper analysis using the skill's 5-stage framework
    │   └── 02_可复现性评估.md      # Reproducibility assessment (score 6/10)
    ├── reproduction/            # Layered reproduction package + runnable scripts
    └── verification/
        └── 可靠性验证方案.md       # V1-V7 reliability validation designs
```

## Part 1 - The skill (`skill/`)

`rice-nue-analysis` turns "which software / which literature / how to chain them" into a reusable answer. It splits NUE analysis into five composable stages:

1. **A - Phenotypes & NUE metrics** (AE/PE/RE/PFP/NUEg/NUEb/NPE, BLUP across environments)
2. **B - Genotype QC & population structure** (PLINK, SNP-Seek / 3K RGP)
3. **C - Genetic mapping** (GWAS: TASSEL/GAPIT/rMVP/GEMMA/mrMLM; QTL: IciMapping/R-qtl; BSA-seq)
4. **D - Multi-omics networks** (fastp → HISAT2 → DESeq2/edgeR → WGCNA → Cytoscape)
5. **E - Functional validation** (15N tracing, root phenotyping, non-invasive ion flux)

**Important fact (to avoid fabrication):** there is currently **no** dedicated Protocol titled "rice NUE data-analysis workflow" in *Nature Protocols* / *Current Protocols* / *STAR Protocols*. Verified protocols are experimental: Bio-protocol e1897, e875 and STAR Protocols 103707 (see `skill/references/protocols-and-literature.md`).

### Install the skill

Copy the `skill/` directory into your WorkBuddy user skills folder:

```
~/.workbuddy/skills/rice-nue-analysis/
```

Then the skill triggers automatically on questions about rice NUE, NUE workflows, 15N tracing, etc.

## Part 2 - The case study (`case-study/`)

**Paper:** Qin Y, Mo Z, Ji Z, et al. *Enhancing rice nitrogen-use efficiency through OsMADS2-mediated hormonal cross-talk*. **Science Advances** 12(49): eaeh1492 (2026). DOI: [10.1126/sciadv.aeh1492](https://doi.org/10.1126/sciadv.aeh1492)

**Core finding:** The OsMADS2-OsMADS16 heterodimer directly activates nitrate-transport/assimilation genes and auxin-biosynthesis genes; DELLA protein SLR1 disrupts the heterodimer and GA counteracts this; an indica promoter 3896-bp SV raises OsMADS2 expression, and introgressing the indica haplotype into japonica improves NUE and yield.

**Key reproducibility fact:** the paper states **"This study does not report original code."** Omics data are public (PRJNA1375655 RNA-seq, PRJNA1376258 CUT&Tag, PXD071875 proteomics), but raw phenotype tables are not released and key materials must be requested from the corresponding author. The project therefore uses a **layered reproduction + orthogonal validation** strategy (score 6/10).

### Runnable scripts

```bash
cd case-study/reproduction
python scripts/n15_uptake.py --demo                          # verify the 15N formula
python scripts/n15_uptake.py data/n15_example.csv -o results/n15_out.csv
python scripts/nue_metrics.py --help                         # skill's NUE metric script
```

Omics scripts (R/shell) require downloading the public datasets first; see `case-study/reproduction/README.md` and `参数记录.md`.

### Reliability validation

`case-study/verification/可靠性验证方案.md` defines seven validations (V1-V7): no-code recomputation, trend consistency, multiple-testing (FDR), multi-year/multi-site, precise SV editing for causality, orthogonal reagent replacement, and geographic-correlation robustness. P0 items (V1/V3/V7) can be run immediately with public data.

---

## 中文简介

本仓库把两部分整合在一起：

- **`skill/`**：`rice-nue-analysis` 技能，把水稻 NUE 数据分析拆成五个可拼装环节（表型指标、基因型 QC、遗传定位、多组学网络、功能验证），附已核实的软件文档、Protocol 与文献（含 DOI/PMID），以及 NUE 指标计算脚本。
- **`case-study/`**：用该技能分析一篇 2026 年 *Science Advances* 论文（OsMADS2 介导 GA-生长素交叉对话提升 NUE），产出文献分析报告、可复现性评估、分层复现脚本与 V1-V7 可靠性验证方案。

论文未提供原始代码，故采用"分层复现 + 正交验证"策略，可复现性评分 6/10。

## License

MIT for skill code; CC BY-NC 4.0 for case-study analyses derived from the source paper.
