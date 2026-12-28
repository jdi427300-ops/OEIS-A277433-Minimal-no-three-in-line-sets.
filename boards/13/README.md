# 13 × 13 格点上的最小饱和无三点共线集

Lin Chen · [OEIS A277433](https://oeis.org/A277433) · 计算研究稿 · v5

**a(13) = 12。** 任意斜率都允许，坐标从 0 至 12。一般位置集没有三点共线，饱和意味着再加任何一个格点都会出现共线三点。12 颗上界见 [Aichholzer、Eppstein 与 Hainzl，表 2](https://arxiv.org/pdf/2203.13170#page=8)。本文给出可手算的构造及排除更小规模的计算机辅助证明。

[中文论文](output/pdf/Grid13-zh.pdf) · [English paper](output/pdf/Grid13-en.pdf) · [中文 Markdown](output/Grid13-zh.md) · [English Markdown](output/Grid13-en.md) · [交互棋盘](board.html) · [原始搜索图](map.html)

## 证据与适用范围

- 构造载于 points.json。witnesses.csv 为每一空位列出一对共线的已选点。220 个三元组均不共线，157 个空位全被覆盖。hand.py 单独核对文中的方向和 28 项点对表。
- 第一次搜索的 634 组任务排除至多 10 颗，另 732 组排除 11 颗。对应 9,825,948,956 和 112,029,537,861 个递归节点。合计 121,855,486,817 次调用，包含重复棋局，未加上复算。第二阶段使用 Quick 时依赖第一阶段已排除较小规模。没有假设棋局本身具备任何对称性。
- 在 logs/ 可查第一次搜索的日志。tasks.csv 指向各组源文件。第二套实现复算全部 1,366 组。comparison.csv 记录任务号、两次日志位置和各层访问数，所有组均相符。核对每层的计数不能保证逐个节点完全一致。两套程序使用同一数学论证，可能共享理论性错误。
- Grid13.lean 证明构造，SearchBound.lean 在显式前提下证明三个剪枝估计的算术部分。搜索空间划分、代码实现及整个下界没有在 Lean 中形式化。见论文第 3、4 节的推导和第 5 节的计算说明。
- 生成式 AI 参与算法、程序、检验和写作。本稿未经同行评审，不主张优先权。本目录保留 v5 论文和运行记录，已更新仓库版说明。

## 快速检查

解压后在本文件所在目录执行。需要 Python 3.10 或更高版本的标准库。先查文件摘要，再做数学和日志检查。摘要针对包内文件的一致性，不能单独证明来源。以下命令不重走搜索树。

```text
python -B integrity.py
python -B hand.py
python -B audit.py
```

audit.py 用两种方式重建首对表，核对原始日志、任务清单和第二次计算的首对、长度及逐深度计数。加 --csv 会重写 comparison.csv。旧的 check.py 仍保留最初的 307 组样本测试，其数字仅指 logs/cross*.log。新一轮完整复算由 audit.py 检查。verify.py 可重建 witnesses.csv。重建文件前建议另存副本，以免平台换行差异影响摘要。

## 从头复算

另需 JDK 21，java 和 javac 均在 PATH 中。线程数可调。前两条适合试运行，后两条各自从头重算一遍，可能需要数小时。区间从 0 开始，含左端不含右端。单跑第二阶段时，必须结合第一阶段的排除结果。

```text
python -B check.py --range 10 632 634
python -B rerun.py --range 11 730 732
python -B check.py --all --threads 4
python -B rerun.py --threads 4
```

- 第一套用 Grid、Ten、Cap、Quick。点号为 13x+y，点对代码为 169p+q，p < q。规范首对按长度递减、同长按代码递增。visits[d] 统计深度 d 的递归调用，根深度 2，末点直接测试。
- 第二套用 Replay 及其缓存版本 ReplayFast。前者逐层重算所有直线的并集。后者保存上层候选点能覆盖的未覆盖点，再合入最新一条线并取交集。两者都以行列式构建直线，不依赖 Grid。10 颗的全部任务在 replay10.log。11 颗的 0 至 215 号在 replay11a.log，用缓存版本，216 至 731 号在 replay11b.log，用普通版本。ms=0 是占位符。复算按完成顺序记行。主任务曾中断，Resume.java 在同一实现下跳过已有完整记录，audit.py 统一核对。Recompute.java 按已知计算量排序，节点数只用于调度。rerun.py 在临时目录编译程序并逐组核对，不改动存档日志。
- 如需完全不用缓存的复算，运行 python -B check.py --all --independent --threads 4。此命令更慢。
- python -B positive.py 用 125 个已知可行构造与三种干扰条件在临时目录测试。每种程序模式 375 次，共 3,375 次，结果见 positive.log。测试仅限制初始候选表，仍要求覆盖全部 169 个格点。不要用 -O 关闭断言。
- 可用 Lean 4.12.0 自带标准库复查两份形式化文件，不需要 Mathlib。运行结果见 lean-check.log。

```text
lean -s65536 Grid13.lean
lean -s65536 SearchBound.lean
```

## English reproduction guide

**The minimum is 12 by a computer-assisted proof.** Read the English manuscript for the argument. The known upper bound appears in [Table 2 of Aichholzer, Eppstein and Hainzl](https://arxiv.org/pdf/2203.13170#page=8). The explicit set, row-by-row witnesses and hand certificate can be checked independently of the lower bound. Neither phase assumes a symmetric solution.

Run the first three Python commands above in the extracted folder with Python 3.10+ to check file hashes, the hand tables and the archived records. The fast audit rebuilds the canonical root lists. It compares the two executions by root, length and recursion depth. It does not run the searches. The 307 cases mentioned by check.py are the earlier sample only. The full comparison in audit.py covers 634 roots for sizes up to ten and 732 for size eleven. The original counts are 9,825,948,956 and 112,029,537,861 recursive calls respectively. Counts need not represent distinct configurations.

With JDK 21, the two --range commands are short tests using zero-based half-open intervals. For complete reproduction use the next two commands. The original search uses Grid plus Ten, Cap and Quick. The alternative uses integer determinants and separate ranking logic. ReplayFast caches intersections for size 11 roots 0 through 215, with the remaining roots using Replay. Resume.java continued interrupted work using complete records. The comparison ignores row order and timing. Use python -B check.py --all --independent --threads 4 for a slower, entirely uncached alternative. Run the size-ten exclusion before inferring the lower bound from any exact-size task. Full runs can take hours.

The two implementations share the mathematical reduction. Agreement of counters is a cross-check, not a proof of program correctness. Run python -B positive.py for 375 planted cases in each of nine program/mode combinations. The last two commands above use Lean 4.12.0 with the standard library. Lean checks the witness and the arithmetic of the conditional pruning inequalities. The lower bound depends on executable code and its execution. There is no end-to-end formal proof. This research manuscript has not been peer reviewed. Generative AI assisted with design, programming, verification and writing. No priority claim is made.

## 排版 / Typesetting

paper-zh.txt and paper-en.txt contain the manuscript text. Run python -B papers.py with ReportLab and the Windows fonts Georgia, Arial, Consolas, DengXian and Segoe UI Symbol to regenerate the PDFs and Markdown. This is optional and rewrites the rendered files. The computational checks do not require those fonts or ReportLab.

