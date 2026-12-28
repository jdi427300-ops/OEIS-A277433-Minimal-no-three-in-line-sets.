# 27 阶局部搜索记录

目标为 22 颗。本轮未找到满足全部条件的摆法。near.html 展示 candidate22.json 中的试摆，金色圆环标出仍可放置的 7 个位置。坐标从 0 开始。上一级目录的 23 颗上界保持不变。这一组 22 颗试摆来自对角线反射对称搜索。

按编号 27x+y 记录点。Near.java 在这组试摆中分别保留任意 18 和 17 颗，允许添加新点到总数不超过 22。Pivot.java 对一个未覆盖位置枚举选中它、选一个新点与旧点连线覆盖它、选两个新点连线覆盖它三种分支。最终 26,334 个保留 17 颗的子集均未成功，故若有同样点数的解，至少要更换这组试摆的 6 个点。该结论只针对这一组局部搜索。

在此目录用 JDK 21 和 Python 3 标准库复跑。audit.py 对照试摆、输入与日志，未重放每个搜索节点。Walk.java 是启发式试验。模式 0 不限制对称性，1 使用对角线反射，2 使用半转。本目录只使用下列参数。

```text
javac Grid.java Pivot.java Near.java Walk.java
java -Xmx160m Walk 22 2 2722 3000
java -Xmx160m Walk 22 1 2723 3000
java -Xmx160m Near 18
java -Xmx160m Near 17
python -B audit.py
```

