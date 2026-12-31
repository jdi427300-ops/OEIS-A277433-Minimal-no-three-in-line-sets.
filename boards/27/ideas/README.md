# 27 阶 · 13 ≤ a(27) ≤ 23

[801 组权重证书](../../../research/bounds-v2/27/checks.csv)排除恰好 12 颗。针对下方 22 颗试摆，[后续局部搜索](../../../research/bounds-v2/27/local/)排除了至多换 5 颗的方案，仍不能排除其他 22 颗构造。

[中文证明](../../../research/bounds-v2/README.md) · [English](../../../research/bounds-v2/EN.md) · [A277433](https://oeis.org/A277433)

在仓库根目录运行 `python -B research/bounds-v2/verify.py` 核验构造、证书与日志覆盖。下方保留早期构造和分阶段下界资料。

## 构造

solutions.json 是完整解的列表。candidate.json 和 board.svg 仅展示 22 颗试摆，橙点仍能落子，左下为 (0,0)。平移搜索中得到的 22 颗试摆只剩 (3,26) 和 (26,3)。两点连线 x+y=29 上没有已选点，故只补一颗不能同时封住另一处。23 颗完整解取自上一级 points.json。

本目录运行 python -B check.py 即可用标准库验证上界、早期下界和缺口，勿使用 -O。程序用整数行列式检查所有三元组和每个空位。result.log 为运行输出。

Walk、Wheel、FloatCore 用于启发式构造。Repair 从 candidate.json 的试摆删去任意 3 颗，再用 Pivot 重新补至多 3 颗。对一个缺口，完整解必须选中该点，或用一新一旧、两个新点连线封住它。repair.log 记录这次局部搜索未找到解，不能推断全盘无解。复现时在当前目录编译 javac Grid.java Pivot.java Repair.java，然后运行 java Repair 22 3 后接按顺序用空格分开的各点编号 27x+y。

## 早期下界证书

bound.json 的 points 按正方形对称轨道记录代表坐标、非负整数权重 w 和整数势 u。prices 按约分后方向的绝对值排序给出非负价格，同一类中不同方向单独计费。缺省价格为零。solve.py 通过 SciPy 的 [HiGHS](https://github.com/ERGO-Code/HiGHS) 生成权重，在本目录运行 python -B solve.py 27 可重新求解，输出到 bound-new.json。核验不需要求解器。

假设有 j 颗的饱和摆法。对每一有向点对 p,q 计分为整条直线上的权重和减去方向价格，再加 u(p)−u(q)。所有势差求和为零。每个方向至多有 floor(j/2) 对无向点对，因为平行线不交且每条线至多两颗。

在每个选中点 p 另扣 2(j−2)w(p)。每个空位至少被一条点对直线覆盖，每颗棋子恰在 j−1 条这样的直线上。每条线按两个方向计分，所以扣分后总分再加 2 floor(j/2) 倍的全部方向价格之和，至少是全盘总权重的两倍。

反过来，从任意 p 出发的 j−1 条线互异。在各线上取最大可能得分，再取最高的 j−1 条求和并扣分。全盘取最大的 j 个这样的点分数之和，再加同样的价格补偿，就得到上限。check.py 对 j 从 2 到 11 逐一验证上限严格小于全盘总权重两倍，矛盾。零颗和一颗显然可继续落子。

