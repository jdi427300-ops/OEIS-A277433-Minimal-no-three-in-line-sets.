# 27 × 27 棋盘上的 23 点饱和无三点共线构造

**13 ≤ a(27) ≤ 23**。[下界证明](../../research/bounds-v2/README.md)用 [801 组证书](../../research/bounds-v2/27/checks.csv)排除了 12 颗，下方构造给出上界。这里 a(n) 指 [OEIS A277433](https://oeis.org/A277433)，允许任意斜率。与 [Geometric Dominating Sets 表 2](https://arxiv.org/pdf/2203.13170#page=8) 的 24 相比，少用一颗。未证明 23 最优，也未确认全球优先权。

[English](README.md) · [坐标](points.json) · [逐空位证据](witnesses.csv) · [Lean 证明](Grid27.lean)

![27 阶 23 颗构造](grid27.svg)

运行 python -B certificate.py 可直接核对表格和 Lean 文件内的坐标，不会改写任何文件。另有[早期下界 12 的证书和剩两处空位的试摆](ideas/README.md)及[另一组剩七处空位的局部试验](next22/README.md)。两组试摆都没有实现 22 颗饱和。

## 如何查看和复核

打开 board.html，点任一空位即可查看使它无法落子的全部点对。左下角为 (0,0)，两个坐标各取 0 到 26。points.json 给出 23 颗棋子。witnesses.csv 每行给出一个空位 (x,y) 及一对已选点 (ax,ay)、(bx,by)，三者共线。

全部 1,771 个三元组均不共线，706 个空位均被两点直线覆盖。英文论证见 proof.md。只验证构造时无需运行搜索。在本目录运行以下命令，Python 仅需标准库，Lean 4.12.0 仅需 Std。verify.py 会重建 witnesses.csv。

```text
python verify.py
lean -s65536 Grid27.lean
python -B audit.py
```

Lean 的 upperBound 证明存在一个长度为 23、无重复、都在盘内、无三点共线且无法再添加点的列表。lean.log 记录所用公理。audit.py 对照发现日志检查坐标，并独立核对下述两组固定点的平移范围。Java 搜索过程无需作为上界证明的前提。

## 如何找到这组解

沿用 [26 阶项目](https://doi.org/10.5281/zenodo.25689978) 中的布局结构。在 search 子目录运行以下命令，使用 JDK 21，单线程。该目录自带自己的 Grid 类。

```text
javac Grid.java Pivot.java Center.java Corner.java Move.java
java -Xmx192m Center 160 23
```

Center.java 中 C 为 14 个固定点，D 为 16 个固定点，数组元素使用旧编号 26x+y。把 C 向右、向上各平移 1 格，剩余 129 个可放位置，补 9 颗得到这组解。center.log 最后一行使用新编号 27x+y。Pivot.java 选择一个未覆盖格点 r。任一完成方案必然选 r，或选一个能与已有点连线经过 r 的新点，或选两个连线经过 r 的新点。程序枚举这些分支，每次去掉已覆盖的位置。

## 22 颗的有限排查

```text
java -Xmx192m Center 256 22
java -Xmx192m Corner
```

C 允许 324 种平移，D 允许 4 种。两组原点集都在交换坐标及绕 (12.5,12.5) 半转后保持不变。平移量 (i,j) 可化为 (j,i) 或 (1−i,1−j)，故保留 i ≥ j 且 i+j ≥ 1 的 92 种代表。all22.log 记录了其中 91 种。余下 C 平移 (9,9) 时有 260 个可放位置，超出 Pivot 的 256 位容量，由 Corner.java 先分支再调用 Pivot，记录见 corner.log。两组固定点的这些平移均未找到总数至多 22 的完成方案。**其他结构仍可能有解。** 这部分计算未作 Lean 形式化。

## 早期试验

search 中的 seeds26.json 是本轮使用的 26 阶种子副本。prepare.py 生成 shifts.txt，Move.java 分别保留首个种子的任意 18 或 17 颗，再尝试补至最多 23 颗。这一局部搜索未找到解。复跑命令如下。

```text
python prepare.py
java -Xmx192m Move 18 256 1
java -Xmx192m Move 17 256 1
```

本研究由 Lin Chen 在生成式 AI 辅助下完成，AI 参与搜索、代码、验证和文字整理。成果尚未同行评审。
