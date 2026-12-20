# 术语权威协议、学习流程与项目 `CONTEXT.md` 模板

## 一、三级术语权威优先级

1. **项目根目录 `CONTEXT.md`**（单篇最高权威：专属方法名、对象、符号、坐标系、主链与 `_Avoid_`；多模块仓同读 `CONTEXT-MAP.md`）。
2. **强相关领域原文文献**（目标期刊与代表论文通行中英文表达）。
3. **Skill 内置通用术语表**（[terminology-auv-slam.md](terminology-auv-slam.md)、[terminology-cognitive-mapping.md](terminology-cognitive-mapping.md)）。

**启动与冲突**：写作/修订前先查根目录 `CONTEXT.md`；有则严守、不换近义词；无则暂按“原文文献 + 内置词表”推进，概念定型后按第三节模板初始化。若拟写表述与既有 `CONTEXT.md` 冲突，须显式提示确认，不得静默覆盖。

## 二、查证流程、四问自检与 7 字段模板

**先查原文、禁自造词**：动笔前查 `CONTEXT.md` 与强相关论文原文；内部过渡标签（如“XX单元/兜底/桥梁”）不进正文；禁跨领域串味（测深 SLAM 不用视觉“单图”或地质“地貌”）；本文新定义计算对象须首次明确定义并入 `CONTEXT.md`。

**四问自检**：① 对象清楚吗（子地图/节点/区域/特征/测量）？② 条件清楚吗（已知或估计位姿、有无 DVL、仿真/回放/海试、静/动态）？③ 机制清楚吗（输入如何更新状态，依赖何种关联/校验）？④ 证据清楚吗（指标检验定位、建图一致性、配准还是任务）？

**7 字段录入模板**：`英文术语 → 推荐中文 → 定义对象 → 数学/数据结构对应 → 成立条件 → 论文用例 → 不应混用`

| 英文术语 | 推荐中文 | 定义对象 | 数学/数据结构 | 成立条件 | 论文用例 | 不应混用 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Bathymetric submap | 测深子地图 | 沿航迹累积的可匹配局部点云与度量单元 | $P_m$ 与 $T_m \in SE(2)/SE(3)$ | 多波束连续扫测、短程 DR 一致 | 位姿图节点与跨测线匹配 | 单帧 ping、全局拼接图、视觉“单图” |
| Navigable region | 可导航区 | 地形起伏丰富、具强区分度的局部海域 | 高程梯度或熵超阈值子区域 | 主动测深 SLAM 规划语境 | 不确定度增大时规划消漂 | 避障“可通行区” |

## 三、单项目 `CONTEXT.md` 初始化模板

放于论文项目根目录；**单篇私有术语、数值、符号与禁词只留本项目，禁写回公开 Skill。**

````markdown
# <论文简称> 术语与符号合同

## Language
**<MethodName>**: <一句话定义输入、核心机制与目标，不夸大边界>。
_Avoid_: 旧内部代号、拔高前缀、未验证系统大词。

**bathymetric submap**: 沿航迹由无帧间重叠序贯剖面累积的可匹配局部点云与度量单元。
_Avoid_: 单图、原始单帧观测、跨测线全局拼接图。

**<CoreUnit>**: <数据构成、更新时机、物理范围与突破的维度限制；首现必定义>。
_Avoid_: 内部过渡标签、经典算法专名混用、尺度词撞车。

**回环三阶段**：`loop closure candidate`（初筛候选）→ `candidate relative-pose measurement`（配准待校验）→ `loop closure constraint`（校验后纳入位姿图的约束）；禁跨阶段混称。
**口径红线**：`观测`仅指当前实时传感输入，历史称`历史测深数据/历史子地图`；`跨时序`归科学层，`跨测线/同测线`归工程与方法层；写明`仿真/离线回放/真实海试`与真值基准。

## Symbols
一符一义；推导用符号，数值入实验表。世界系 $W$，子地图局部系 $K_i$，位姿 $T_i = T_{W \leftarrow K_i} \in SE(2)$（或 $SE(3)$），相对位姿（$i \to j$）$z_{ij} = T_i^{-1} T_j$（禁混用 $T_j^{-1} T_i$）。

| 对象 | 符号 | 说明 |
| :--- | :--- | :--- |
| 子地图 / 点云 | $m \in \mathcal{M}$，$P_m$ | 局部度量单元与点集 |
| 里程计 / 回环约束 | $u_{ij} \in \mathcal{O}$，$z_{ij} \in \mathcal{L}$ | 推位约束与已校验回环约束 |
| 协方差 | $\Sigma_{ij}$，$\Lambda_{ij}$ | 里程计与回环协方差 |

## Relationships
```text
submap & DR prior → retrieval → local reference & registration → candidate measurement
  → consistency verification → loop closure constraint → pose graph optimization & map update
```
````

## 四、术语同步维护规则

1. **即时写回**：作者纠正单篇术语后，立刻更新本项目 `CONTEXT.md` 定义与 `_Avoid_`。
2. **只改活跃文档**：仅统一本次涉及的活跃文档（手稿、大纲、图表），**不顺手改历史归档、旧快照或实验日志**。
3. **公私分流**：私有内容留项目 `CONTEXT.md`；通用术语经脱敏按 [evolution-log.md](evolution-log.md) 写入内置词表。
4. **中英分流显式锁定**：当中英文行业惯用词存在语感不对称时，不强行逐字死译，而在项目 `CONTEXT.md` 中明文锁定双向固定映射，并确保单语正文内不混切变体。
