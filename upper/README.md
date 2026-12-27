# 26 × 26 点阵的 22 颗反例 / 22 points suffice

[中文证明](Proof22.pdf) · [交互棋盘](board.html) · [坐标](points.json) · [逐格证据](witnesses.csv)

**a(26) ≤ 22**，推翻了“23 颗最少”的猜想。22 的最优性和发现优先权均未确认。AI 辅助研究稿，尚未经过同行评审。问题见 [OEIS A277433](https://oeis.org/A277433)。

取以下 11 点，再将每个点 (x,y) 绕中心旋转 180° 得到 (25−x,25−y)。坐标从 0 到 25。

    (4,9) (5,5) (8,7) (8,14) (9,4) (10,13) (10,14) (11,15) (11,17) (12,13) (12,15)

起始的 20 颗关于两条对角线对称。补入 (8,7) 和 (17,18) 后只保留中心对称。可放位置数依次为 20、8、0。用 Python 3 运行 `python verify22.py`，无需额外依赖。Java 搜索可用 JDK 21 在本目录执行 `javac Grid.java Freedom.java` 及 `java Freedom`，点编号为 26x+y。

## Finite proof

Take the 11 points listed above and their images under (x,y) → (25−x,25−y). For each cell R count unordered pairs P,Q of distinct selected points, excluding R, with determinant det(Q−P,R−P)=0. Direct integer enumeration gives zero for all 22 selected points. Thus no three are collinear. For counts 1 through 7 the frequencies among vacant cells are respectively 184, 224, 134, 68, 28, 14 and 2. They sum to 654, so every vacant cell is blocked. This proves a(26) ≤ 22. Run verify22.py to check all 1,540 triples and every witness in witnesses.csv.
