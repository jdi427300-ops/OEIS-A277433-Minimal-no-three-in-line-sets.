# OEIS A277433 · 饱和无三点共线集的最小规模

[English](README.md) · [OEIS A277433](https://oeis.org/A277433) · [统一核验程序](verify_boards.py) · [26 阶首版数据](https://doi.org/10.5281/zenodo.25689978)

在 **n × n** 个格点上，最少放多少颗棋子，可以同时满足没有三颗共线、再放入任意一个空位都会产生三颗共线？记这个最小数为 **a(n)**。所有斜率都算，也包括竖直线。以左下角为原点，两坐标均从 0 到 n − 1。

![13、26 和 27 阶已核验的摆法](boards/overview.svg)

## 按棋盘查阅

下表列出本仓库有证据支持的结果。找到一组摆法即可证明上界，还要排除所有更小的摆法才能确定精确值。

| 棋盘 | 本仓库的结论 | 证据 |
| --- | --- | --- |
| [13 × 13](boards/13/) | **a(13) = 12** | [中文论文](boards/13/output/pdf/Grid13-zh.pdf) · [英文论文](boards/13/output/pdf/Grid13-en.pdf) · [1,366 组复算记录](boards/13/comparison.csv) |
| [14 × 14](boards/14/) | **a(14) = 12** | [12 颗构造](research/bounds-v2/14/construction.md) · [计算证明](research/bounds-v2/README.md) · [780 组搜索](research/bounds-v2/roots.csv) |
| [17 × 17](boards/17/) | 11 ≤ a(17) ≤ 15 | [15 颗构造](boards/17/solutions.json) · [下界证明](research/bounds-v2/README.md) · [证书核验表](research/bounds-v2/17/checks.csv) |
| [23 × 23](boards/23/) | 12 ≤ a(23) ≤ 20 | [同一组底子的八种补法](boards/23/solutions.json) · [下界证明](research/bounds-v2/README.md) · [证书核验表](research/bounds-v2/23/checks.csv) |
| [25 × 25](earlier/grid25-22/) | a(25) ≤ 22 | [固定 16 颗后的 32 种补法](earlier/grid25-22/solutions.json) |
| [26 × 26](boards/26/) | 13 ≤ a(26) ≤ 22 | [12 类不等价构造](catalog.json) · [下界证明](research/round13/README.md) |
| [27 × 27](boards/27/README.zh-CN.md) | **13 ≤ a(27) ≤ 23** | [23 颗构造](boards/27/grid27.svg) · [Lean 4 证明](boards/27/Grid27.lean) · [706 个空位证据](boards/27/witnesses.csv) · [下界 13](research/bounds-v2/README.md) |

**14 阶的计算证明** · 整数权重排除至多 8 颗，全局搜索排除 9、10、11 颗。11 颗的 780 组共计 84,199,387,016 次递归调用，尚未用另一套程序独立复算或在 Lean 中形式化。[中文证明](research/bounds-v2/README.md) · [English](research/bounds-v2/EN.md) · [184 个空位的共线证据](research/bounds-v2/14/witnesses.csv)

**探索中** · [28 阶的 23 颗试摆](boards/28/)还剩 7 个位置可以落子，不能据此断言 a(28) ≤ 23。

[Aichholzer、Eppstein 与 Hainzl 的表 1、表 2](https://arxiv.org/pdf/2203.13170#page=8) 给出截至 12 阶的精确值，列出 13 阶上界 12、27 阶上界 24。本仓库给出 13 阶的计算机辅助排除证明。两套程序使用相同的数学剪枝，各任务各层计数相符。Lean 已验证构造和带前提的算术估计，尚未形式化整个枚举。27 阶的 23 颗构造将表中的上界降低一颗，22 颗是否可行仍待研究。

## 一次核验多种棋盘

**复核 14、17、23、27 阶的新结果**　使用 Python 3.10+ 和 JDK 21，在仓库根目录运行以下命令。它会核验构造、权重和日志覆盖。完整重跑搜索请见[复现说明](research/bounds-v2/README.md)。

```sh
python -B research/bounds-v2/verify.py
```

### 原有跨棋盘核验

在仓库根目录使用 Python 3.10 或以上版本运行，无需第三方库。

```sh
python -B verify_boards.py
```

程序检查 7 种棋盘的 56 份完整摆法、整数证书、部分搜索记录及 13 阶两次计算的逐层计数，不重新穷举。完整复算与 Lean 命令见 [13 阶](boards/13/README.md)、[26 阶](boards/26/README.md) 和 [27 阶](boards/27/README.zh-CN.md)。交互棋盘请下载 HTML 文件后在本地打开。原有 26 阶文件沿用原路径，方便旧链接继续使用。

Lin Chen · 生成式 AI 参与搜索、编程、检验和写作。研究稿尚未经过同行评审，不主张优先权。

---

## 26 阶研究导览

[English](README.md) · [12 类布局坐标](catalog.json) · [Zenodo 首版数据](https://doi.org/10.5281/zenodo.25689978) · [OEIS A277433](https://oeis.org/A277433)

在横纵坐标都为 0 到 25 的点阵上摆棋子，任何直线都不能穿过三颗棋子。若在任意空位再放一颗都会出现三点共线，就称布局已经**饱和**。问题是最少需要多少颗棋子。这里考虑所有斜率。

**本项目证明了 13 ≤ a(26) ≤ 22。** 目前收集到至少 **12 类互不等价的 22 颗饱和布局**，旋转或翻转能相互重合的算同一类。能否用 21 颗或更少封满仍待解决。

![12 类 22 颗饱和布局](catalog.svg)

青色标出搜索时固定的棋子，第 01 至 07 类固定 14 颗，第 08 至 12 类固定 16 颗。橙色标出其余棋子。左下角为原点。坐标表按图中编号排列，example_index 为对应轮次 examples.json 中从 0 起算的序号。

## 亲手试最后两步

[下载第七轮交互棋盘](https://raw.githubusercontent.com/jdi427300-ops/grid26-no-three-in-line/main/research/round7/board.html)，保存为 HTML 后用浏览器打开。初始的 20 颗只留下四个可放位置。

    (2,19)    (4,17)    (17,4)    (19,2)

四点都在直线 x+y=21 上，原有棋子都不在这条线上。任选一个位置放下第一颗，其余三点仍可放。再任选一个放下第二颗，最后两个位置就都被挡住。六种选法按棋盘对称归并为四类。[Lean 证明](research/round7/FourSlots.lean) · [逐点共线证据](research/round7/witnesses.csv)

## 第十一至十五轮 · 26 阶

[中文论文](research/Grid26-ZH.pdf) · [English paper](research/Grid26-EN.pdf) · [交互棋盘](research/round13/board.html)

[第十一轮](research/round11/)证明 12 颗若能封盘，最外两圈至少有两颗。[第十二轮](research/round12/)排除部分点对后，[第十三轮](research/round13/)用 2,353 步排除了这两圈的全部 18,336 个点对，从而把全局下界提高到 13。

两篇论文覆盖至[第十四轮](research/round14/)。后续的[第十五轮](research/round15/)证明 13 颗若能封盘，最外三圈至少一颗，最外四圈至少三颗。任一条件不满足时，最少需要 14 至 22 颗。全盘最小值仍未确定。这些下界是计算机辅助证明，尚未用 Lean 形式化。

在仓库根目录运行以下命令。第一条复核全局界，其余命令复核位置限制，需要 JDK 17 或更高版本。

    python research/round13/check_all.py
    java research/round14/Check13.java research/round14/steps.txt
    java research/round15/Check15.java research/round15/proof.txt
    java research/round15/CheckInner.java research/round15/inner.txt
    python research/round15/check_witness.py

## 第八至十轮进展（历史结果）

**若 12 颗全在中央 20 × 20 内，却能封住整个 26 × 26 棋盘，则水平、竖直和两种 45° 方向合计至少有 22 条连线。** 这里的 22 是连线数。全盘最少颗数仍未确定。

[下载 35 步交互棋盘](https://raw.githubusercontent.com/jdi427300-ops/grid26-no-three-in-line/main/research/round10/board.html) 后在本地打开，查看如何从 400 个候选位置逐步排除 200 个，再排除整个分支。详见[第十轮证明](research/round10/README.md)。

在仓库根目录用 Python 3.10 或更高版本复核。第八轮的脚本需要在本轮目录运行。

    cd research/round8
    python verify.py
    cd ../..
    python research/round9/verify.py
    python research/round10/verify.py
    python research/round10/compare.py

## 快速验证

在仓库根目录使用 Python 3.10 或更高版本，无需第三方依赖。请保留断言检查。

    python verify_catalog.py
    python upper/verify22.py
    python lower/lower.py

第一条命令对 12 类布局逐一检查点数、边界、三点共线、全部空位及八种棋盘变换下的等价性。后两条命令分别检查[首版构造](upper/README.md)和[下界证书](lower/LOWER-ZH.md)。

以下四个文件用 Lean 4.12.0 标准库验证具体构造。建议逐个运行，并预留数 GB 内存。

    lean -s65536 upper/Grid26.lean
    lean -s65536 research/round5/Corner26.lean
    lean -s65536 research/round6/Third26.lean
    lean -s65536 research/round7/FourSlots.lean
    lean -s65536 research/round8/SixFree.lean

下界和大规模排除结论由单独的证书或程序穷举支持。各轮说明列出了假设、剪枝依据和复现命令。Java 程序使用 JDK 21，需在各自目录分别编译。

## 研究导览

| 材料 | 主要结果 |
|---|---|
| [首版证明 PDF](upper/Proof22.pdf) 与 [坐标](upper/points.json) | 22 颗足够，首个构造具有半转对称性 |
| [早期对称性分析](analysis/NOTES.md) | 若至少有四种棋盘变换保持布局不变，计入恒等变换，最少恰需 24 颗 |
| [第四轮](research/round4/README.md) | 含特定对称的 18 点或 20 点子集时，限制其余棋子的补法 |
| [第五轮](research/round5/README.md) | 单角点构造，以及 12 颗解若存在则无非恒等对称 |
| [第六轮](research/round6/README.md) | 固定 14 颗后的七类解，以及剩余可放位置更少却需要更多棋子才能饱和的例子 |
| [第七轮](research/round7/README.md) | 新增五类解，其中两类无非恒等对称。另检查 14,633 类满足限定条件的 16 点子集 |
| [第八轮](research/round8/README.md) | 偏心对称子集的分类、六处可放位置的三种结局和 [Lean 证明](research/round8/SixFree.lean) |
| [第九轮](research/round9/README.md) | 若棋子全部在中央 18 × 18 内，封满全盘至少需要 13 颗 |
| [第十轮](research/round10/README.md) | 中央 20 × 20 的连线数限制、外圈分布和 89 份整数证书 |
| [早期实验](earlier/README.md) | [25 × 25 的 22 颗构造](earlier/grid25-22/README.md) 和 [26 × 26 的 23 颗证明](earlier/grid26/中文证明.md) |

## 早期排除结果的复核

1. 若正方形的八种对称变换中有至少四种保持点集不变（包括恒等变换），则最小值恰好为 **24**。所以任何使用 22 颗或更少的解，至多保留一种非恒等对称。
2. 若存在 12 颗解，过两个选中点的横线、竖线及斜率 ±1 的直线合计至少有 **12 条**，其中横竖线至少有 **4 条**。这是必要条件，第十三轮已排除全部 12 颗布局。
3. 若存在至多 21 颗的解，它与第 01 类的指定 22 颗构造最多重合 **15 颗**。另外，21 颗解不能包含绕棋盘中心成对的 10 对棋子。

    python analysis/verify24.py
    python analysis/verify_sum.py
    python analysis/verify_cuts.py

具体复核范围见[早期计算说明](analysis/NOTES.md)。各项局部最优性结论都依赖相应的限制条件。

Lin Chen · AI 辅助搜索、编程与写作。成果尚未经同行评审，未确认历史首创性。Zenodo 链接对应首版成果，后续研究收录于此仓库。
