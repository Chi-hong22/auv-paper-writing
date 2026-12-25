# AUV 与测深 SLAM 专业术语表

优先级：`项目根目录 CONTEXT.md` > `强相关领域原文文献` > `本文件`。

---

## 一、核心边界规范

### 1.1 “观测（observation）”严格限定

- **观测（observation）**：仅指**当前时刻**传感器（MBES、IMU、DVL 等）的实时输入。
- **已存历史数据**：按实际对象统称**历史测深数据（historical bathymetric data）**、**历史子地图（historical submap）**、**已扫测地形（surveyed terrain）**或**历史地形信息（historical terrain information）**；探测动作称**扫测 / 连续扫测 / 重复扫测**。
- **禁止泛化**：禁用“历史观测 / 历史测深观测 / 观测组织 / 观测复用 / 跨测线观测”；允许保留固定物理/控制术语`局部地形可观测性（observability，仅用于严格对应状态空间能观性或 Fisher 信息矩阵语义处；一般梯度结构判别宜用“局部地形几何约束评估”）`、`声呐观测尺度`、`物理观测结构`。

### 1.2 抽象层级分工与物理对象辨析

| 术语 | 所属层级 | 适用语境 | 推荐英文 | 禁止混用 |
| :--- | :--- | :--- | :--- | :--- |
| **跨时序** | 科学问题层 | 序贯探测中不同时刻同一局部海底数据的持续关联 | `over time` / `long-term` / `persistent` / `across sequential survey passes` | 不直译 `cross-temporal`；不混入航迹词 |
| **跨测线** | 工程与方法层 | 梳状扫测工程问题与跨条带回环关联 | `cross-track`（`cross-track swath overlap` / `loop closure`） | 不替代科学问题层持续关联表述 |
| **同测线** | 方法实现层 | 单条航迹内短程连续扫测与邻接子地图拼接 | `along-track` / `same-strip` / `consecutive along-track submaps` | 不与跨测线关联混淆 |

- **回环三阶段（禁跨阶段混称）**：`loop closure candidate`（检索初筛候选对）→ `candidate relative pose measurement`（配准输出、待校验相对位姿）→ `loop closure constraint`（通过残差/一致性校验并纳入位姿图的有效约束）。
- **地形 vs 地貌**：MBES 仅测海底高程与三维几何起伏，正文统一用**海底地形 / 局部地形起伏 / 地形特征**，避免偏地质学分类的“地貌”。
- **领域惯用词、“局部”克制与去 CS 串味**：严控“局部”仅用于真正指代小范围几何属性之处（如局部高程梯度、局部地形起伏），子地图禁擅加“局部”前缀；避用跨界词、杂糅词与代码类型词（`表征`、`相容性`、无拓扑对照时硬扯的`度量`、`召回 / 提名`、`归并`、`最优场景`、`标量匹配分`、`独立保存`），普通统计特征与极值区间不拔高称“编码”，空间网格统一用“栅格”（不混用“格网”）。

---

## 二、测深 SLAM 与水下导航核心术语

### 2.1 系统与任务

| 英文术语 | 建议中文 | 含义与用法 |
| :--- | :--- | :--- |
| Bathymetric SLAM (BSLAM) | 测深 SLAM | 以多波束测深数据同步定位与建图的统称 |
| Graph SLAM framework | 图 SLAM 框架 | 前端构建位姿图约束、后端全局优化的两段式架构 |
| Front-end odometry | 前端里程计 | 帧间估计相对运动、提取重叠特征并输出局部位姿 |
| Back-end optimization | 后端优化 | 融合里程计与回环约束，经滤波或图优化修正轨迹 |
| Loop closure detection | 回环检测 | 判断当前数据是否对应历史区域，生成候选回环 |
| Terrain-aided navigation (TAN) | 地形辅助导航 | 依赖先验地形基准图的水下导航，与未知海域 BSLAM 相对 |
| Prior map | 先验地图 | TAN 依赖的事先测区图；未知环境 BSLAM 不依赖 |
| Active SLAM (Active BSLAM) | 主动 SLAM | 依据信息增益/互信息规划航迹以主动获取可靠回环 |
| Cooperative BSLAM | 协同测深 SLAM | 多 AUV 在水声通信受限下共享压缩数据联合建图 |
| Coverage path planning | 覆盖路径规划 | 面向海底测深扫测的条带全覆盖航迹规划 |
| Lawnmower survey pattern | 梳状路径扫测（简称梳状扫测） | 多波束往复平行测线标准作业布局 |

### 2.2 前端：数据关联与地形配准

| 英文术语 | 建议中文 | 含义与用法 |
| :--- | :--- | :--- |
| Multibeam echosounder (MBES) | 多波束测深仪 | 生成条带式海底测深点云的核心声学传感器 |
| Swath / Cross-track swath overlap | 条带（测幅）/ 跨测线重叠覆盖 | 单次/沿航迹扫测覆盖带及相邻往复测线的平面交集 |
| Ping | 声脉冲 | 计数单位：单次发射产生一条横向波束测深剖面 |
| 2.5D / 3D bathymetry | 2.5D / 3D 测深 | 下视多波束得高程面（2.5D）；机械扫描或侧向得真三维点云 |
| Bathymetric point cloud | 测深点云 | 配准与检索的几何表示，含测量噪声与非重叠区 |
| Survey line | 测线 | 规划航迹线，子地图切分与同测线拼接依据 |
| Bathymetric submap / Local map representation | 测深子地图 / 局部地图表示 | 沿航迹将无帧间重叠的序贯剖面累积成的可匹配局部点云；正文称**子地图**，禁改称“局部子地图”或自造“条带子地图” |
| Source / Target submap & point cloud | 源/目标子地图、源/目标点云 | 测深配准标准称谓（亦可按检索语境称候选历史子地图与同测线邻接子地图）；避用非领域惯用的“锚点 / 参考子地图 / 参考点云” |
| Current submap / New submap | 当前子地图 / 新生成子地图 | 测深 SLAM 在线递推与回环匹配通行称谓（配准角色用 `source / target submap`）；避用视觉检索迁移且在测深领域零命中的 `query submap` |
| Submap registration / Pairwise submap matching | 子地图配准 / 单对子地图匹配 | 估计两子地图间相对位姿（亦称 `point cloud registration`，避用零命中的 `terrain registration` 与带连字符的 `point-cloud registration`），低重叠时易退化 |
| Keyframe | 关键帧 | 位姿图离散位姿节点，由里程计与配准约束连接 |
| Data association | 数据关联 | 建立当前与历史子地图/地点的对应关系，回环的前提 |
| Terrain matching | 地形匹配 | 基于海底高程几何的匹配，BSLAM 回环主要来源 |
| Matching suitability | 匹配适宜性 | 局部地形可区分度，决定配准可信度 |
| Overlap ratio / Inlier ratio | 重叠率 / 内点率 | 共视覆盖比例与正确对应点占比；过低致匹配失效；低/局部跨测线重叠英文宜用 `partial cross-track overlap` / `limited overlap` / `low overlap`（避用文献零命中的 `edge overlap`） |
| Steep terrain / Flat terrain & Terrain transition | 陡坡地形 / 平坦地形与地形过渡区 | 测深 SLAM 文献通行对仗描述（平坦区亦见 `flat seabed`）；中文避用地质/岩土工程词“海床”“坡脚”，英文避用零命中的 `flat seafloor` / `slope toe` |
| Coarse / Fine matching (or registration) | 粗匹配 / 精匹配（或粗配准 / 精配准） | 先估大范围初值，再执行局部精对齐；若全篇按测深 SLAM 习惯统一用“匹配”则保持一致，“粗匹配”为方法层主词，“规则水深栅格互相关”等为具体实现方案 |
| Candidate retrieval | 候选检索 / 检索候选 | 依据地形特征相似度检索跨测线候选历史子地图；避用信息检索/计算机词“召回 / 提名” |
| Point-to-point / Point-to-plane ICP | 点到点 / 点到面 ICP | 经典点云配准；点到面法通常更抗测深噪声 |
| Probabilistic registration / GMM | 概率配准 / 高斯混合模型 | 以概率分布建模点云并量化配准不确定度 |
| Difference of Normals (DoN) | 法向量差分 | 按多尺度法向差切分子地图或提取地形显著性 |
| Terrain gradient feature / Descriptor | 地形梯度特征 / 描述子 | 面向测深高程的局部几何特征与检索编码 |
| Global descriptor vs. Local terrain descriptor | 全局描述符 / 局部地形描述符 | 区分用于子地图级地点识别与回环检索的全局统计/索引描述符（`global descriptor`）与关键点/局部梯度描述符；无文献固定复合词时不用名+名硬串 |
| Absolute depth / Depth range | 绝对水深 / 水深范围 | 原始测深提供的无漂移垂向水深上下界信息（与去均值后的相对高程互补）；避用易与采样/等深间距混淆的 `depth interval` / `absolute depth interval` |
| 2D occupancy grid | 二维占据栅格 | 子地图平面覆盖与重叠评估通行载体（`occupancy grid`）；避用文献零命中的 `occupied grid` / `occupied-grid` |
| Across track / Accumulated DR drift | 横向剖面 / 累积航位推算漂移 | 区分多波束横向波束方向（`narrow strip across the track` / `across track`）与跨测线关联（`cross-track`）；避用易与横向航迹误差（XTE）撞词的 `cross-track drift` |
| Bag of Words / Shape BoW (S-BoW) | 词袋 / 形状词袋 | 基于地形特征聚类、可跨测区复用的检索词典 |
| Zero mean / De-mean | 去均值 | 减去/剔除子地图平均水深以消除深度基准偏置（避用中文“扣除”）；英文正文与图签宜用 `zero mean` 或 `subtracting the mean depth`，避用日常含贬义的 `demeaned` |
| Unstructured / Featureless seafloor | 非结构化 / 特征稀疏海底地形 | 自然海底连续高程面的领域通行描述，区别于人工结构物或可分割离散目标；禁自造“离散目标边界” |
| Elevation / Euclidean distance | 高程 / 欧氏距离 | 海底高程量及向量/坐标空间度量 |
| Place recognition | 地点识别 | 判断当前局部地形是否对应历史区域，输出候选对应 |
| Navigable region | 可导航区 | **特指地形起伏丰富、具强几何区分度的回环目标区**（非“可通行区”） |
| RANSAC / TEASER++ | 随机采样一致性 / TEASER++ | 剔除错误对应并估计初始/全局鲁棒变换的求解器 |
| Downsampling / Voxel | 降采样 / 体素 | 以体素网格降密度，降算力并抑制局部极小 |
| Mechanical Scanning MBES (MS-MBES) | 机械摆扫多波束测深仪 | 经 1-DoF 俯仰摆扫获取相邻重叠真 3D 点云，区别于静态下视 2.5D MBES |
| P2D / D2D registration | 点到分布 / 分布到分布配准 | GMM 两步概率配准：D2D 吸引域大、P2D 精对齐，解析 Hessian 逆阵直接给 6-DoF 配准协方差 |
| Terrain Standard Deviation (TSD) | 地形标准差图 | 滑窗多尺度高程标准差特征图，用于非结构化测深关键点提取与局部可观测性代理 |
| Appearance-based vs. Odometry-based LCD | 基于外观 vs. 基于里程计的回环检测 | 前者仅凭地形/声呐外观抗大漂移（无特征区易漏检）；后者依赖 DR 半径或粒子采样（大漂移时算力激增） |
| Elevation loss / Speckle noise / Acoustic shadow | 仰角丢失 / 斑点噪声 / 声影 | 2D 前视成像声呐三维向二维投影（$\phi=0$）畸变、乘性散斑噪声，以及 SSS/静态 MBES 遮挡断层 |
| Multi-session SLAM / Semantic scene graph | 多航次 SLAM / 语义场景图 | 关联当前与先验历史航次（须明示先验位姿是否固定）；以语义目标节点与因子压缩水声通信载荷 |

### 2.3 回环判别与鲁棒后端

| 英文术语 | 建议中文 | 含义与用法 |
| :--- | :--- | :--- |
| Place revisiting / Revisit detection | 历史地点重访检测 | 判断 AUV 是否重新进入历史已扫测区域 |
| Invalid / False loop closure | 无效 / 虚假回环 | 平坦或重复地形下的错误关联，可致 BSLAM 崩溃 |
| Perceptual aliasing | 感知歧义 / 感知混淆 | 不同位置地形相似引发的回环误关联 |
| Outlier / Inlier | 外点 / 内点 | 测量或对应中的错误项与正确项 |
| Robust back-end / Robust optimizer | 鲁棒后端 / 鲁棒优化器 | 优化中识别、降权或剔除错误回环的求解器 |
| Pose graph optimization / Factor graph | 位姿图优化 / 因子图 | 将里程计、回环、深度等异构约束联合求解的图模型 |
| Map consistency | 建图一致性 / 地图一致性 | 多次扫测重叠区高程与几何结构的吻合程度 |
| Residual-based identification | 基于残差的回环判别 | 依据优化残差区分有效与无效回环 |
| Gini impurity (Random Forest) | 基尼不纯度（随机森林） | 训练回环真伪分类器的分裂准则 |
| Particle filter (PF) / RBPF / PF-Backend | 粒子滤波 / 粒子滤波后端 | 以粒子承载多假设轨迹或历史回环信念，结合图优化更新 |
| Loop closure solidification | 回环固化 | 合并已确认回环以控制粒子数与存储开销 |
| Weight voting | 权重投票 | 多条候选回环几何互印证后联合修正轨迹 |
| Switchable constraints / DCS / GNC-TLS | 可切换约束 / 动态协方差缩放 / 渐进非凸截断最小二乘 | 后端抑制外点回环的三类经典鲁棒机制（常规鲁棒核仅依残差大小降权、无方向性，大漂移真回环下易误降权，不替代前端质量把关） |
| Fréchet / Mahalanobis distance | 弗雷歇距离 / 马氏距离 | 分别度量轨迹顺序相似性与计入协方差的归一化残差 |
| Chi-square test / Information matrix | 卡方检验 / 信息矩阵 | 残差置信椭球外点门限检验及协方差逆权重矩阵 |
| Re-localization / Persistent spatial representation | 重定位 / 持续空间表示 | 失锁后恢复位姿；跨时序持续维护并同步更新的空间表示 |
| Degeneracy-aware ICP & Solution remapping | 退化感知 ICP / 解重映射 | 对 $A^\top A$ 做特征分解，仅沿良约束方向更新增量，防止无纹理/平坦区配准跑偏 |
| Partial loop closure factor & Double-counting / Over-counting | 部分约束回环因子 / 重复计数 | 以良约束特征向量投影残差与协方差；须防前端先验重复计数（double-counting）及同一重叠地形跨帧/跨层级重复连边引发的观测似然重复连乘（over-counting） |
| Gauge freedom / Gauge fixation | 规范自由度 / 规范固定 | 仅指固定单一起始位姿以消除全局刚体漂移自由度；严禁偷换为整段历史测线硬锁定 |
| State freezing / Hard anchoring | 状态冻结 / 硬锚定 | 优化中强制固定选定历史节点位姿不更新（区别于仅消全局刚体自由度的规范固定） |
| Unary prior / Soft anchoring | 一元软先验 / 软锚定 | 向历史节点施加一元先验信息矩阵（$\Lambda_i$）或协方差约束以限制其在后续优化中被拉偏；不用弹簧“刚度梯度”等教学比喻充当正式变量 |
| Marginalization / Schur complement prior | 边缘化 / 舒尔补先验 | 经舒尔补消元将历史状态压缩为保留边界变量的先验因子，维持概率条件化一致性 |
| Local condition number / Eigenvalue threshold ($\lambda_t$) | 局部条件数 / 特征值阈值 | 以 $\lambda_{\max}/\lambda_{\min}$ 动态判别退化方向并剔除极端退化回环（阈值具场景敏感性） |
| Terrain Fisher Information / Geometric constraint assessment | 地形 Fisher 信息矩阵 / 局部地形几何约束评估 | 水平高程梯度结构矩阵在等方差测深噪声下与水平位置地形 Fisher 信息矩阵成比例；高层叙事统一用“局部地形几何约束评估”，不以“几何退化检测”等质检分支词充当主概念 |
| Pairwise Consistency Maximization (PCM) & Maximum clique | 成对一致性最大化 / 最大团 | 不依赖里程计骨干链，在一致性图中求最大成对内部一致集筛选跨图内点（注意：成对一致 ≠ 联合一致） |
| Odometry backbone / Anchor node | 里程计骨干链 / 锚节点 | 单机鲁棒后端依赖的可信里程计链；多机/多航次合图中编码局部系至全局系变换的节点 |
| Quality-aware information matrix | 质量感知信息矩阵 | 按单边内点率、重叠区 MSE 与有效点数动态赋权，替代类型级统一固定协方差 |
| Multi-hypothesis filter (MHF) & Multi-modal posterior | 多假设滤波 / 多峰后验 | TAN 面对地形对称性/无信息区诱发多峰发散时的多假设并存、剪枝合并与协方差冻结/膨胀机制 |

### 2.4 传感器、导航与误差

| 英文术语 | 建议中文 | 含义与用法 |
| :--- | :--- | :--- |
| INS / SINS / IMU | 惯导 / 捷联惯导 / 惯性测量单元 | 输出姿态、角速度、比力与递推位姿，误差随时间累积 |
| Dead reckoning (DR) | 航位推算（教材称推位导航） | 依据速度与航向积分递推，存在无界位置漂移 |
| Position drift / Error accumulation | 位置漂移 / 误差累积 | 无外部绝对定位时长航时导航的核心误差特性 |
| DVL / DVL installation misalignment angle | 多普勒计程仪 / 安装误差角 | 测底/对水三维速度；缺失时漂移加剧，安装偏角须在线标定 |
| USBL / LBL / SBL | 超短基线 / 长基线 / 短基线 | 依赖母船或海底基阵的外部水声绝对定位 |
| Acoustic beacon / Single-beacon navigation | 声信标 / 单信标导航 | 依托外部信标或单信标测距约束抑制大潜深惯导漂移 |
| Leader / Follower AUV | 主 AUV / 跟随 AUV | 协同导航分工：主艇上浮校 GNSS，从艇依托相对测距消漂 |
| GNSS surface fix | GNSS 上浮修正 | AUV 上浮获取卫星定位以重置累积误差 |
| Preintegration / Sonar odometry | 预积分 / 声呐里程计 | IMU+DVL 区间压缩因子；相邻声呐扫描配准得相对运动 |
| Sound velocity / Attitude / Tide | 声速 / 姿态 / 潮位 | 影响波束折射与测深归算的关键外部改正量 |
| Extrinsic calibration / Time synchronization | 外参标定 / 时间同步 | 多传感器融合前置条件；协同解算还须补偿声传播时延（acoustic propagation delay） |
| Magnetic beacon / Euler deconvolution | 磁信标 / 欧拉反褶积 | 磁测序列反演信标位置，可与测深联合提供绝对约束 |
| Tightly coupled MBES-INS / Joint IMU–DVL preintegration | 紧耦合多波束-惯导 / IMU-DVL 联合预积分 | 单因子联合预积分并在线联估 IMU 与 DVL 零偏，避免拆分因子共享陀螺仪破坏统计独立性 |

### 2.5 水下机器人导航教材经典表述

> 源自《水下机器人导航原理与系统》相关测深与地形导航章节。

| 教材术语 | 对应英文 | 要点 |
| :--- | :--- | :--- |
| 单/多波束测深仪与换能器阵 | single-/multibeam echosounder, transducer array | 单点测深 vs 多波束面扫测；换能器安装指向直接影响精度 |
| 脚点 / 单 Ping 扇区扫测 | footprint / single-ping sector scan | 发射与接收波束交叉最小采样单元；单脉冲覆盖横向范围 |
| 测深剖面 / 脚点归位解算 | bathymetric profile / footprint georeferencing | 沿航迹水深剖面；由波束角、时延与姿态换算至大地坐标 |
| 相对高程 $D$、潜深 $d$、潮位 $\Delta D_T$ | relative / vehicle depth, tidal correction | 绝对高程 $h = D + d + \Delta D_T$ |
| 地形基准图 / 地形高程作导航信标 | terrain reference map / elevation as beacon | 地形辅助导航先验库及其物理本质 |
| 惯性基导航单元 / 地形导航闭环 | inertial-based unit / TAN loop | 预测高程 → 实测高程 → 斜率/残差 → 滤波反馈修正 |
| TERCOM / SITAN / ICCP | Contour Matching / EKF TAN / Contour-Closest Point | 三类经典地形匹配与递推辅助导航算法 |
| 多值问题 / 滤波发散 | ambiguity / filter divergence | 平坦或重复地形下匹配不唯一致滤波器发散 |
| 相对 / 绝对 / 组合定位 | relative / absolute / integrated positioning | 推位惯导、GNSS/声学基线、多源融合三分法 |
| 机械扫描成像声呐（MSIS） | mechanical scanning imaging sonar | 极坐标组织：波束号（beam）× 距离门（bin）× 回波强度 |

### 2.6 测深 SLAM 代表文献常用中英表述

| 英文常用表述 | 推荐中文 | 典型场景 |
| :--- | :--- | :--- |
| maximum likelihood terrain estimation | 最大似然地形估计 | 子地图内位姿地形联合估计 |
| weak data association $p(X_i \mid X_{i-1}, m)$ | 弱数据关联 | 无 DVL 时测深补充运动约束 |
| invalid loop closures caused by nearly flat seabed topography | 近平坦海底地形引起的无效回环 | 动机句核心搭配 |
| may cause BSLAM to fail catastrophically | 可致测深 SLAM 灾难性失效 | 失效后果描述 |
| multiwindow consistency method (MCM) / RRR / DC-GM | 多窗口一致性 / 检出-反转-恢复 / 离散-连续图模型 | 鲁棒后端代表方法 |
| global map consistency $\chi^2$ | 全局地图一致性残差 | 图优化全局判别指标 |
| beliefs of historical loop closures | 历史回环信念 | PF-Backend 粒子状态语义 |
| posteriori state estimate function | 后验状态估计函数 | 滤波/优化量测更新目标 |
| global and local trajectory corrections | 全局与局部轨迹修正 | 回环后两级轨迹校正 |
| two-stage architecture (front-end / back-end) | 两段式架构 | 系统总体结构总述 |
| in the absence of a DVL | 无 DVL 条件下 | 高漂移实验工况限定 |
| communication-constrained cooperative BSLAM | 通信受限协同测深 SLAM | 多艇协同方向标准表达 |
| particle filter SLAM with graph-based trajectory update | 粒子滤波 SLAM 与图优化轨迹更新 | 混合后端架构表述 |

### 2.7 实验评价与规范工程词

| 术语 / 表达 | 建议中英文对照 | 准确含义 |
| :--- | :--- | :--- |
| Field dataset / Sea trial datasets | 外场实验数据集 / 海试数据集 | 依托真实外场实测多波束数据开展的离线序贯验证，顶刊高层口径统一写 `experiments on sea trial datasets` / `field datasets`（中文「基于外场实验数据进行的实验」），并在实验设置中如实交代序贯输入与误差注入条件；避用「仿真」/`Replay experiments`/`sea-trial` 连字符，严禁将离线验证夸大为现场实船闭环 `on sea trials` |
| Planned track / Trajectory update | 规划航迹 / 轨迹更新 | 预设计作业测线；后端优化后重算轨迹 |
| Real-time performance / Computational cost | 实时性 / 计算开销 | 在线工程可用性硬指标 |
| Positioning RMSE / ATE / RPE | 定位 RMSE / 绝对轨迹误差 / 相对位姿误差 | 须同时交代真值基准来源 |
| Overlapping swath registration error | 重叠条带配准误差 | 无外测真值时衡量重叠高程一致性的指标 |
| Ablation study | 消融实验 | 逐项移除/替换关键模块量化独立贡献 |
| 相邻子地图拼接 / 回环一致性检验 | adjacent submap assembly / loop closure consistency verification | 同测线邻接子地图拼接用于补充有效重叠；纳入位姿图前基于匹配评分与先验协方差马氏距离的统计检验（`gating / 门限 / 门控` 仅作底层工程词，不作学术层主名） |
| 主动回溯 / 离散测深条带 | active revisiting / discrete bathymetric swaths | 漂移增大后返高特征区消漂；多波束条带离散覆盖形态 |
| 条带建图 / 定高航行 / 定深航行 | swath mapping / altitude-keeping / depth-keeping | 多波束作业模式标准工程词 |
| RMS consistency error / Large-error tail | 均方根地图自洽误差 / 大误差长尾 | 无外测真值时衡量跨航段重叠高程一致性及异质地形误差分布尾部风险的标准指标 |
| Voxel compression / Generalized variance | 体素压缩率 / 广义方差 | 无真值时评估建图表面紧致度与状态协方差有界收敛的代理指标 |
| Blind traversal / NEES | 盲航距离 / 归一化估计误差平方 | 连续真阳性回环间的无回环航程分布；蒙特卡洛检验滤波器协方差一致性的标准统计量 |
| Reference / Pseudo ground truth trajectory | 参考轨迹 / 伪真值轨迹 | 离线注噪回放或水面参考轨迹的标准口径（禁混同深海原位绝对真值） |

### 2.8 高频英文拼写与无连字符校准（文献语料实证）

> 面向测深 SLAM 顶刊语料的高频纠偏：凡顶刊主流无连字符或已有通行表达者，严禁为省介词硬拼连字符修饰串或中式直译词。

| 推荐英文（顶刊主流） | 避用表达 | 校准要点 |
| :--- | :--- | :--- |
| `point cloud registration` / `submap registration` | `point-cloud registration` / `terrain registration` | 顶刊点云与子地图配准主流无连字符；测深领域鲜见 `terrain registration` |
| `relative pose` / `dead reckoning` | `relative-pose` / `dead-reckoning` | 高频基础名词短语正文一律不加连字符 |
| `root mean square error` | `root-mean-square error` / `trajectory localization RMSE` | 顶刊主流无连字符，不叠写 `trajectory localization` |
| `sea trial datasets` / `field datasets` | `sea-trial datasets` / `Replay experiments` / `on sea trials` | 离线序贯使用外场数据时的标准高层口径，兼顾准确度与证据边界 |
| `overlap between consecutive pings` / `error curves over pings` | `inter-ping overlap` / `ping-indexed error curves` / `per-ping` | 测深脉冲计数宜用自然介词短语，避用文献零命中生造连字符词 |
| `fixed diagonal covariance` | `uniform fixed diagonal covariance` / `constant covariance` | `fixed` 与 `uniform` 不重复堆叠；测深文献惯用 `fixed` 而非 `constant` |
| `optimized trajectory` / `bathymetric swaths` | `optimized track` / `Bathymetric Seafloor` | 区分规划测线 `track` 与优化后航迹 `trajectory`；多波束条带用 `bathymetric swaths` |
| `no overlap` / `low overlap` / `partial overlap` / `effective overlap` | `zero-direct-overlap` / `low-overlap` / `effective occupied overlap` | 重叠程度用自然短语表达，不叠连字符或无依据的 `occupied` 修饰；无“重叠率”语义时不擅加 `ratio` |
| `actively revisiting` / `limitations of this representation` | `active backtracking` / `representation boundary` | 讨论与展望节避用中式直译词 |

---

## 三、可直接仿用的高频英文句式

> 使用时必须替换为本篇真实数据、工况与证据边界。

- `Invalid loop closures caused by nearly flat seabed topography may cause BSLAM to fail catastrophically.`
- `Loop closures can only be generated where AUV path sections are closely adjacent or intersect.`
- `The trajectory is divided into bathymetric submaps based on …`
- `Loop closures between submaps are obtained through terrain matching.`
- `The SLAM performance relies heavily on both the number and accuracy of validated loop closures.`
- `… is applied as the measurement update in the particle filter.`
- `… improves data-association accuracy by <X>% and reduces the average positioning RMSE after optimization to below <Y> m.`
- `The absolute terrain elevation is obtained by combining the relative depth, vehicle depth, and tidal correction.`
- `This difference can be attributed to the different utilizations of ... in the two methods.`（结果对比后直扣机制归因，非表格报幕）
- `Despite <Method A> being effective for large-scale missions where significant DR drift exists, we recommend <Method B> for mid-scale missions.`（明示适用尺度与保守权衡）
- `For heterogeneous terrain mapping, the shape of the distribution provides more informative evidence of system performance than the mean value alone.`（论证为何不能只报均值 RMSE）
- `Since no ground truth is available, this error represents the difference between both estimates rather than absolute localization accuracy.`（无真值时的严谨口径声明）
- `Our approach performs updates and optimizes both ICP and the pose graph in only the well-constrained directions of the state space.`（退化感知子空间约束精准表达）
- `Accordingly, the trajectory error metrics should be interpreted as relative improvement with respect to the reference trajectory under controlled noise propagation.`（受控注噪离线回放的证据上限声明）
- `The runtime and storage comparisons indicate that our method has the potential to run on resource-constrained onboard systems.`（未做实机嵌入式部署时的审慎表述）
