# 28 阶局部搜索记录

目标为 23 颗。本轮未找到满足全部条件的摆法。near.html 展示 candidate23.json 中的试摆，金色圆环标出仍可放置的 7 个位置。坐标从 0 开始。这组 23 颗试摆由 26 阶种子平移并添加一颗得到。extend.py 只对空位数不超过 30 的平移结果尝试添加至多两颗。

按编号 28x+y 记录点。Near.java 在这组试摆中分别保留任意 19 和 18 颗，允许添加新点到总数不超过 23。Pivot.java 对一个未覆盖位置枚举选中它、选一个新点与旧点连线覆盖它、选两个新点连线覆盖它三种分支。最终 33,649 个保留 18 颗的子集均未成功，故若有同样点数的解，至少要更换这组试摆的 6 个点。该结论只针对这一组局部搜索。

在此目录用 JDK 21 和 Python 3 标准库复跑。audit.py 对照试摆、输入与日志，未重放每个搜索节点。Walk.java 是启发式试验。模式 0 不限制对称性，1 使用对角线反射，2 使用半转。本目录只使用下列参数。

```text
javac Grid.java Pivot.java Near.java Walk.java Center.java
python -B extend.py
java -Xmx160m Walk 23 1 1328 1200
java -Xmx160m Walk 23 0 2823 1500
java -Xmx192m Center 175 23
java -Xmx160m Center 148 24
java -Xmx160m Near 19
java -Xmx160m Near 18
python -B audit.py
```

Center.java 使用 26 阶两组固定点 C、D。数组中保存旧编号 26x+y。平移到 28 阶后，wider.log 中的 62 种代表仅覆盖初始可放位置数不超过 175 的情况。match24.log 对不超过 148 个空位的情况测试 24 颗。均未找到解。没有对所有棋盘布局作穷举。

