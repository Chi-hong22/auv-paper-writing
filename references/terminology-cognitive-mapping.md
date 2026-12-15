# 空间认知建图、长期记忆与仿生导航术语表

本文件聚焦与 AUV / 海洋机器人空间表示、长期记忆、不确定度估计及仿生认知导航强相关的跨学科术语、易混辨析、原创学术仿写句式（G1–G5）与空泛词校准表（H）。引用此类概念时必须落实到具体物理或数据结构对应，严禁空泛堆砌“认知、智能、记忆”等抽象词。

---

## 一、记忆、学习与自我改进能力辨析

| 能力 | 改变什么 | 典型实现 | 易混边界 |
| :--- | :--- | :--- | :--- |
| 记忆（Memory） | 系统保留、检索和利用的历史信息 | 历史地图、经验数据库、记忆网络 | 维护外部历史地图 ≠ 更新网络权重 |
| 在线学习（Online Learning） | 模型内部参数或可学习状态 | 增量训练、在线参数更新 | 在线位姿图优化属状态估计，非参数学习 |
| 持续学习（Continual Learning） | 跨任务积累能力并尽量保持已有能力 | 经验回放、参数隔离 | 须明确跨任务设置及抗遗忘机制 |
| 自我改进（Self-Improvement） | 根据反馈持续改善未来任务表现 | 经验总结、策略/模型更新 | 须指明反馈信号与更新回路 |
| 递归自我改进（RSI） | 改进系统用于产生后续改进的机制本身 | 自我优化评估或规则沉淀流程 | 改进对象是“改进机制”，非单次调参 |

---

## 二、空间表示、建图维护与评价核心术语（AUV 强相关）

| 英文术语 | 推荐中文 | 准确含义与边界 |
| :--- | :--- | :--- |
| Spatial / Environment Representation | 空间表示 / 环境表示 | 编码位置、几何、拓扑或状态的抽象模型 |
| Map Structure vs. Map Encoding | 地图结构 vs 地图编码 | 前者指栅格/图/几何组织形式，后者指单元内存储的属性或特征向量 |
| Metric / Topological / Topometric Map | 度量 / 拓扑 / 拓扑—度量地图 | 精确坐标几何、地点连通关系、以及全局拓扑与局部度量结合三类结构 |
| Hybrid / Hierarchical Map | 混合地图 / 层级地图 | 混合强调多结构组合，层级强调多粒度抽象分层 |
| Multi-Scale / Spatial Granularity | 多尺度表示 / 空间粒度 | 按任务采用不同分辨率；地图单元对应的物理空间尺度 |
| Allocentric / Egocentric Frame | 环境中心 / 自我中心参考系 | 分别以世界固定系或航行器当前载体坐标系表达空间关系 |
| Occupancy Grid / Point Cloud / Voxel | 占据栅格 / 点云 / 体素 | 三类主流离散几何表示 |
| Landmark / Node / Edge | 地标 / 节点 / 边 | 稳定定位参照元素；图节点与边所指对象须按算法显式定义 |
| Online / Offline / Incremental Mapping | 在线 / 离线 / 增量建图 | 任务期同步构图、事后统一构图、随新数据渐进扩展不从零重建 |
| Persistent Representation / Map Memory | 持续表示 / 地图记忆 | 跨时序持续维护并可查询更新的历史空间结构（非不可修改，非生物记忆） |
| Data Association / Feature Aggregation / Accumulation | 数据关联 / 特征聚合 / 信息累积 | 先判定物理对应关系，再融合已匹配条目；错误关联不可靠平均修复 |
| Spatial / Geometric Consistency | 空间一致性 / 几何一致性 | 位置、距离、角度与高程在全局或局部约束下保持协调 |
| Uncertainty Propagation / Epistemic Uncertainty | 不确定性传播 / 认知不确定性 | 噪声与协方差向估计量传递；模型/观测缺失所致不确定性（别于随机噪声） |
| Confidence Calibration | 置信度校准 | 预测置信度分数与实际正确概率相匹配 |
| Intrinsic / Extrinsic Evaluation | 内在评价 / 外在评价 | 分别评价地图自身质量（精度/完整性/一致性）与下游任务表现 |
| Information Gain / Mutual Information | 信息增益 / 互信息 | 预期观测带来的不确定性下降量，主动规划核心效用度量 |
| Frontier-Based Exploration / Global & Local Planner | 前沿探索 / 全局与局部规划器 | 朝已知—未知边界推进；长程目标决策与短程运动跟踪分工 |
| Long-Horizon Task | 长时序 / 长时程任务 | 多步骤感知—记忆—行动任务（勿机械译为偏续航的“长航时”） |
| Lifelong Learning / Catastrophic Forgetting | 终身学习 / 灾难性遗忘 | 长期持续更新知识，同时防止新数据破坏已有能力 |

---

## 三、11 组最易误用概念辨析（F）

| 易混概念对 | 核心区分 | 典型反例 / 提醒 |
| :--- | :--- | :--- |
| Semantic Mapping vs. Semantic SLAM | 前者侧重语义环境表示，后者须同时解决位姿估计与几何一致性 | 给定真值位姿构图未必解决 SLAM |
| Semantic Map vs. Semantic Segmentation | 前者要求空间组织与跨时序可查询，后者可仅作用于单帧 | 单张彩色分割图不是长期可查询地图 |
| Map Structure vs. Map Encoding | 前者决定网格/图/几何组织，后者决定存储标签还是特征向量 | 拓扑图同样可存储隐式特征向量 |
| Topological Node vs. Physical Region | 节点可以是地点、视点、子地图或区域，必须显式定义 | 一片局部海域可能对应多个子地图节点 |
| Data Association vs. Feature Aggregation | 先判定是否对应同一物理位置，再决定如何融合特征 | 错误对应不能靠均值聚合修复 |
| Hierarchical Map vs. Hybrid Map | 层级强调抽象粒度分层，混合强调多种地图结构组合 | “有两层”不等于采用了两种地图结构 |
| Implicit Feature vs. Neural Implicit Field | 前者指学习向量不可逐维解释，后者指连续神经网络空间函数 | 存特征向量的栅格地图不是神经隐式场 |
| Open-Vocabulary vs. Unrestricted Recognition | 放宽查询词表不保证任意陌生或遮挡目标零错误检测 | 小目标与分布外场景仍会失效 |
| Intrinsic vs. Extrinsic Evaluation | 分别评价地图质量与下游任务表现 | 任务成功率提高可能源于更优规划器 |
| Map Consistency vs. Localization Accuracy | 地图内部相对几何协调 ≠ 全局绝对坐标精确 | 整体刚体平移大时相对结构仍可一致 |
| Place Recognition vs. Physical Identity Verification | 地点识别仅出候选对应，确认物理身份还须几何校验与抗歧义 | 地形相似的两处区域未必是同一地点 |

---

## 四、原创学术仿写句式（G1–G5）

> 以下为原创仿写结构示例，使用前须核对本篇真实证据，切忌脱离事实直接粘贴。

### G1. 研究动机（工程事实 → 需求 → 缺口）
- `Long-horizon tasks require the vehicle to retrieve information acquired from earlier survey passes.`（长时序任务要求航行器检索此前扫测阶段获得的历史信息。）
- `A major limitation of this representation is the loss of fine-grained spatial relations.`（该表示的主要局限在于细粒度空间关系的丢失。）
- `This discrepancy becomes critical when the vehicle operates under imperfect localization.`（当航行器在存在定位漂移的条件下运行时，这一差异尤为关键。）
- `Despite progress in task performance, the quality of the underlying map remains insufficiently assessed.`（尽管任务性能有所提升，底层地图质量仍缺少充分评价。）

### G2. 方法机制（输入 → 关系 → 更新）
- `The method projects local measurements into a shared allocentric coordinate frame.`（该方法将局部测量投影至统一的世界参考系。）
- `Candidate correspondences are established by comparing current inputs with historical map entries.`（通过比对当前输入与历史地图条目建立候选对应关系。）
- `Matched entries are aggregated to update the corresponding map element.`（对已匹配条目进行聚合，以更新相应地图单元。）
- `The representation combines high-level connectivity with locally detailed geometry.`（该表示结合了高层连通关系与局部精细几何。）

### G3. 比较与权衡（能力 → 代价 → 条件）
- `Compared with dense grids, topological maps offer a more compact representation at the cost of geometric detail.`（与稠密栅格相比，拓扑地图以部分几何细节为代价换取更紧凑的表示。）
- `The benefit depends on the spatial resolution and the type of information stored at each location.`（该收益取决于空间分辨率及各位置存储的信息类型。）
- `The additional map layer improves representational flexibility but introduces cross-layer maintenance costs.`（增加地图层级提高了表示灵活性，但也引入了跨层维护开销。）

### G4. 实验评价（指标对应待证结论）
- `Task success alone does not isolate the contribution of map quality.`（仅凭任务成功率无法独立剥离地图质量的贡献。）
- `We evaluate map consistency separately from downstream navigation performance.`（我们分别评价建图一致性与下游导航性能。）
- `We further examine how performance changes under pose perturbations and partial overlap.`（进一步考察位姿扰动与部分重叠条件下的性能变化。）

### G5. 综述判断（不把趋势当结论）
- `This direction remains under-explored in underwater mapping systems.`（这一方向在水下建图系统中仍缺少充分研究。）
- `A unified evaluation protocol is needed to compare heterogeneous representations.`（有必要建立统一评价协议以公平比较异构地图表示。）
- `The findings suggest a design trade-off rather than a universally optimal solution.`（这些发现反映的是设计权衡，而非普遍最优方案。）

---

## 五、中文论文空泛词校准表（H）

| 空泛表述 | 推荐替换方向 | 专业原因 |
| :--- | :--- | :--- |
| “实现高质量认知建图” | “建立局部地形/对象信息与空间位置的关联，并维护跨时序一致性” | 指明操作对象与维护目标 |
| “融合多层语义，实现智能决策” | “利用上层拓扑关系生成子目标，并基于局部度量地图求解可执行路径” | 明确层级职责分工 |
| “提升模型的鲁棒性” | “评估位姿漂移、低重叠及外点干扰下定位误差与建图一致性的变化” | 指明扰动类型与可观测指标 |
| “神经网络使地图更智能” | “借助特征编码使地图支持跨区域相似性检索与增量更新” | 用具体能力替代价值空词 |
| “解决长期地图问题” | “区分持久结构与瞬态变化，更新过时条目并控制历史存储增长” | 拆解可验证的长期维护机制 |
| “采用多尺度机制，因此更高效” | “全局层使用稀疏关系索引，局部层按需调用高分辨率几何，降低常态检索开销” | 说明效率来源，不预设结论 |

---

## 六、类脑机制与仿生认知导航术语（去重精简版）

### 6.1 生物导航与空间认知

| 英文术语 | 推荐中文 | 准确含义与易混边界 |
| :--- | :--- | :--- |
| Brain-inspired / Bio-inspired Cognitive Navigation | 类脑启发 / 仿生认知导航 | 借鉴生物导航原理组织感知、空间表示、记忆与规划；不限于 SNN |
| Cognitive Architecture / Cognitive Navigation | 认知架构 / 认知导航 | 感知—记忆—规划—执行计算组织框架；不应仅靠模块命名界定 |
| Cognitive Map | 认知地图 | 组织空间及关联知识以支持推理与预测的内部表示；≠ 纯栅格或拓扑图 |
| Predictive Map / Successor Representation (SR) | 预测性地图 / 后继表示 | 编码未来状态预期访问关系；不是完整地形高程预测器 |
| Allothetic / Idiothetic Cues | 外部环境线索 / 自身运动线索 | 外部地标/地形线索 vs 自身运动输入（算法正文宜用 DR/里程计） |
| Path Integration | 路径积分 | 依自身运动递推相对位姿；无外部校正时必然累积漂移 |
| Place / Grid / Head Direction / Speed Cells | 位置 / 网格 / 头朝向 / 速度细胞 | 生物空间编码神经族群；不可把位置细胞简化为“单细胞 = 精确坐标” |
| Pose Cells (RatSLAM) | 位姿细胞（RatSLAM） | 连续吸引子网络中编码位姿信念的单元，须配合外部视图线索消漂 |
| Hippocampal–Entorhinal System | 海马体—内嗅皮层系统 | 协同支持空间度量、位置编码与记忆的脑系统；不等同于单网络模块 |

### 6.2 记忆、推断、规划与艇载计算

| 英文术语 | 推荐中文 | 准确含义与易混边界 |
| :--- | :--- | :--- |
| Episodic / Semantic / Working Memory | 情景 / 语义 / 工作记忆 | 带时空经历上下文、经抽象概括的规律、当前任务临时操作信息；均≠普通缓存 |
| Memory Consolidation / Selective Consolidation | 记忆巩固 / 选择性巩固 | 经历整合为长期稳定知识；优先保留高价值/意外/重复结构，非单一误差阈值 |
| Memory Replay / Retrieval / Reconstruction | 记忆重放 / 检索 / 重构 | 内部重现辅助学习规划、按线索调用、结合情境重组（Constructive Memory） |
| Schema / Surprise (Prediction Error) | 知识图式 / 预测误差 | 结构化经验网络（≠数据库 schema）；大误差可能是外点噪声而非有效新知 |
| Associative / Hebbian / Three-Factor Learning | 关联 / 赫布 / 三因子学习 | 共现连接强化与引入调质/奖励信号的可塑性调控；不必然学得因果 |
| Predictive Coding / World Model | 预测编码 / 世界模型 | 以预测残差更新内部信念；学习动作驱动下的环境状态演化规律 |
| Active Inference / Free Energy Principle | 主动推断 / 自由能原理 | 在生成模型与贝叶斯信念下统一感知、偏好与行动；不等同单纯最大化信息增益 |
| Variational / Expected Free Energy | 变分 / 预期自由能 | 分别度量信念—模型一致性与未来策略（偏好、风险、认识性价值） |
| Exploration–Exploitation Trade-off / Hierarchical Planning | 探索—利用权衡 / 层次化规划 | 获取新信息与利用已有策略权衡；跨时空尺度分层决策 |
| Domain Shift / OOD Generalization | 领域偏移 / 分布外泛化 | 部署与训练分布不一致导致的性能风险及跨分布保持能力 |
| CANN / Ring Attractor / Attractor Dynamics | 连续吸引子网络 / 环形吸引子 | 连续位置/航向编码动力学；不能独立消除路径积分漂移 |
| SNN / Neuromorphic & Event-Driven Computing | 脉冲神经网络 / 神经形态与事件驱动计算 | 离散脉冲与事件触发计算；低功耗须结合硬件与活动率实测验证 |
| On-Board Deployment / Distributed Belief Fusion | 艇载部署 / 分布式信念融合 | 载体实时性/功耗/算力硬约束运行；通信受限下多机状态信念合并 |
| Observability / FIM / Belief-Space Planning | 可观测性 / 费舍尔信息矩阵 / 信念空间规划 | 状态自由度约束性质、局部参数信息量分析、不确定性分布上的主动规划 |
