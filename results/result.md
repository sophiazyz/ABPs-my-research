# Simulation Outlook

## my environment
Python 3.10.22
HOOMD-blue 2.9.7
gsd 4.0.0


## 1. Initialize Part

- 初始粒子位置如何生成？
- 不同组分如何分配？
- 粒子朝向如何初始化？
- 是否存在预先构造好的 MIPS cluster？
- 初始构型如何写入 HOOMD snapshot？

**Two ways to initialize**
- 随机气相初始化：从随机位置和随机朝向开始。
- 预构造相分离结构初始化：直接生成具有 bulk 和 interface 的结构。

## 2. Dynamic Part

|物理过程|需要追踪的内容|
|---|---|
|Self-propulsion	|自推进速度、方向|
|Translational dynamics	|平动运动|
|Rotational dynamics	|朝向变化|
|Particle interaction	|粒子间相互作用|
|Boundary conditions	|周期性边界条件|
|Integration	|时间积分
|Trajectory output	|GSD 数据保存|

## 3. Post-processing Part

|分析方向	|研究内容|
|---|---|
|Density	|数密度、径向密度分布|
|Velocity	|粒子速度、局部平均速度|
|Orientation	|粒子朝向、极化程度|
|Cluster	|团簇识别、界面结构|
|Pressure	|压力及其空间分布|
|Stress	|应力张量、应力分量|
|Interface	|界面位置、界面宽度|

## 4. Data Analysis Part

1. 读取多个模拟结果。
2. 根据物理参数分类。
3. 选择稳态时间区间。
4. 对时间和空间进行平均。
5. 比较不同参数下的物理量。
6. 绘制最终的理论与模拟对比图。