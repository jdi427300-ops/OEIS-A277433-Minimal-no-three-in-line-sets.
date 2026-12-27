# 26 × 26 点阵上的最小饱和无三共线集

在 {0,…,25}² 上选取若干点，要求任意直线至多通过两个选中点，且每个未选点都与两个选中点共线。记最少点数为 a(26)。这是 [OEIS A277433](https://oeis.org/A277433) 的全斜率版本。

**无约束问题仍为 12 ≤ a(26) ≤ 22。** 本项目得到一个对称性子问题的精确解，以及 12 颗和 21 颗候选的必要条件。AI 辅助研究稿，未经同行评审，未确认首创性。

- [22 颗构造与证明](upper/Proof22.pdf) · [交互棋盘](upper/board.html) · [逐点证据](upper/witnesses.csv)
- [全局下界 12 的证明](lower/LOWER-ZH.md)
- [本轮证明和复核方法](analysis/NOTES.md)

## 本轮结论

1. 若正方形的八种对称变换中有至少四种保持点集不变（包括恒等变换），则最小值恰好为 **24**。所以任何使用 22 颗或更少的解，至多保留一种非恒等对称。
2. 若存在 12 颗解，过两个选中点的横线、竖线及斜率 ±1 的直线合计至少有 **12 条**，其中横竖线至少有 **4 条**。这是必要条件，尚未排除 12 颗。
3. 若存在至多 21 颗的解，它与本包 22 颗构造最多重合 **15 颗**。另外，21 颗解不能包含绕棋盘中心成对的 10 对棋子。

## 快速复核

解压后在本目录运行。以下命令只用 Python 3 标准库。

    python upper/verify22.py

### 用 Lean 复核上界

[Grid26.lean](upper/Grid26.lean) 只依赖 Lean 4.12.0 标准库。请预留数 GB 内存。

    lean -s65536 upper/Grid26.lean

主定理 `Grid26.upperBound` 给出 22 个互异且在界内的点，证明任意三点不共线，并证明加入任意空位都会破坏这一性质。Lean 内核直接用坐标检查行列式，无需读取 CSV 或运行 Python。公理检查只列出 `propext`、`Classical.choice` 和 `Quot.sound`。本形式化证明仅涵盖上界。
    python lower/lower.py
    python analysis/verify24.py
    python analysis/verify_sum.py
    python analysis/verify_cuts.py

其中 verify24.py 检查 24 颗构造。要复核排除更小对称布局的穷举以及 16 颗重合限制，请按 [本轮说明](analysis/NOTES.md) 运行 Java 程序。
