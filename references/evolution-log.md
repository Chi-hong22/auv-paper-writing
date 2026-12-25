# 递归自我进化记录本（Evolution Log）

承载 `auv-paper-writing` 的 **RSI（递归自我进化）闭环**，沉淀跨 AUV 论文通用的写作与审校教训。

## 一、RSI 写入协议

**触发条件**：作者纠正表述/逻辑/证据边界、指出 AI 味、补充通用术语，或要求“更新到 skill 中”。

**三层归类路由**：

| 层级 | 判定标准 | 写入目标 | 红线 |
| :--- | :--- | :--- | :--- |
| **L1：通用写作/审校** | 跨 AUV 论文通用叙事、改稿纪律、证据边界或审校规则 | 本文件 `evolution-log.md`（稳定高频规则升格至核心参考） | 禁写单篇私有方法名、数值或锁定标题 |
| **L2：通用术语/句式** | 领域通行概念、边界辨析、仿写句式或空泛词校准 | 按 7 字段写入 `terminology-auv-slam.md` 或 `terminology-cognitive-mapping.md` | 禁收私有造词、个人代号或脚本名 |
| **L3：单篇私有口径** | 专属算法名、自定义单元、阈值、数据集编号与符号 | **仅写项目根目录 `CONTEXT.md`** | **严禁写入公开仓库** |

**脱敏与 Anti-Bloat**：写入前确认 0 命中未发表代号、实验数值、个人姓名、本地路径、脚本名、海域代号与语音噪点（正反例均用通用 AUV/测深 SLAM 表达）；新增前先查重合并同类反例；活跃条目上限 **20 条**，逼近时将高频规则升格并入 `press-conference-and-prose.md` 或 `auv-robotics-guardrails.md`，不拉长 `SKILL.md`。

## 二、标准模板

`ID | 日期 | 生效范围 | 触发场景` + `错误示例（脱敏）` + `根因` + `固化规则`。

## 三、已升格核心基线索引（不占活跃 20 条名额）

以下 29 条实战教训已沉淀并升格至核心参考文档，此处仅留索引以便查重，详细规则与正反例以对应主文档为准：

| ID | 主题 | 已升格去向 | 核心防错要点 |
| :--- | :--- | :--- | :--- |
| `EVO-001` | 继承性外科修改 | `SKILL.md`（Mode A 第 4 条） | 先逐字比对作者手改增删，局部润色只做最小替换，不掀翻骨架、不写回已删废词 |
| `EVO-002` | 摘要与科学问题四拍节奏 | `press-conference-and-prose.md`（第四、五节） | 严格区分工程缺陷与客观结构性科学矛盾，陈述句收束，禁用反问找补、议论文套话与 AI 冒号 |
| `EVO-003` | 文献查证优先于造词 | `auv-robotics-guardrails.md`（第二节）、`terminology-and-context-protocol.md` | 动笔前先查 `CONTEXT.md` 与强相关论文原文，禁搬内部过渡标签与跨领域串味简称 |
| `EVO-004` | 术语层级与维度主语隔离 | `auv-robotics-guardrails.md`（第二节） | 科学层与工程航迹层用词隔离；多机制瓶颈分清逻辑主语，避免大小尺度称谓撞车 |
| `EVO-005` | 靶子真实与边界清晰 | `auv-robotics-guardrails.md`（第三节） | 先查基线物理机理，不批己方未改前提，不将本文极端工况优势倒挂为传统痛点，细节不抢摘要 |
| `EVO-006` | Related Work 演进逻辑与禁替前人背锅 | `auv-robotics-guardrails.md`（第三节） | 禁“大致可分为两/三类”机械列举壳，按“技术演进→真实缺口→本文切入”推进；禁把己方内部工程权衡安到前人文献头上 |
| `EVO-007` | 学术内容四类分工与去常识科普 | `press-conference-and-prose.md`（第三节） | 区分核心创新/必要支撑/常规实现/复现信息，不在问题定义、总览与结论复读全流程，删同行默认常识科普 |
| `EVO-008` | 测深 SLAM 惯用词与“局部”克制 | `terminology-auv-slam.md`（1.2、2.2 节） | 子地图禁加“局部”前缀，“局部”仅限小范围几何属性；避用跨界词、不准确动词与未查证自造词 |
| `EVO-009` | 去高压缩定语串、硬宣言与口语补丁 | `press-conference-and-prose.md`（第五节） | 拆解超长压缩定语串（禁“职责解耦、串联互补”）；用自然推演代生硬“而非……”宣言；禁正文箭头与括号口语补丁 |
| `EVO-010` | 去代码控制流腔、调度解耦与议论文词 | `press-conference-and-prose.md`（第五节） | 总览严守 L2；去“系统调用/缓存/拒收/回退/入图”；不把可配优化频率写死进原理；删“具体而言/归根结底/据此/得益于此” |
| `EVO-011` | 审稿实证扬弃、段落纯度与纯方法贡献 | `press-conference-and-prose.md`（第三、五节）、`triage-and-regression.md`（第四节） | 外部审稿意见逐条实证扬弃；引言首句扣题、Related Work 保持纯度；贡献仅列纯方法创新；彻底清零已否定定性同义变体 |
| `EVO-012` | 文献术语转译与前置证据/推论分界 | `press-conference-and-prose.md`（第三节） | 引证外部文献须忠实事实并转译为本文贯通术语，禁带入后文不展开的支线议题；多源前置证据与本文推论分清引文落点 |
| `EVO-013` | 严防“审稿焦虑型”防御性补丁 | `press-conference-and-prose.md`（第二、五节）、`triage-and-regression.md`（第四节） | 禁重复上限括号、长因果辩解括号与“（待绘制）”残留；Discussion 不堆实验短板免责清单；不在结果与结论反复表白公平 |
| `EVO-014` | 禁两字生造缩写、口语动词与说明书腔 | `press-conference-and-prose.md`（第五节）、`triage-and-regression.md`（第四节） | 宁写规范短语不硬压两字缩写（消漂/补盲/抑偏/成环等）或新闻口语；符号随公式后“其中”自然说明；去条款编号回指腔 |
| `EVO-015` | 讨论跨章一致、基线等价与契约防腐烂 | `auv-robotics-guardrails.md`（第五节）、`triage-and-regression.md`（第四节） | 讨论章零偷渡未提概念/孤立数字；基线严守共用前后端与触发时刻真实先验残差口径，剥离工程技巧；大改后清扫 `CONTEXT.md` 并独立盲审 |
| `EVO-016` | 学术主概念与实现二层分离及中英分流 | `auv-robotics-guardrails.md`（第二节）、`terminology-auv-slam.md`（1.1–2.7 节）、`terminology-and-context-protocol.md`（第四节） | 高层叙事固定单一中性学术主概念，判别分支/阈值/载体归入对应子节；禁 CS 串味词与杂糅造词；中英语感不对称时在 `CONTEXT.md` 显式锁定 |
| `EVO-017` | 去套话防报告腔、贡献闭环与学科惯例 | `press-conference-and-prose.md`（第三、五节） | 拆长句保留合理学术分号并列，禁工程报告连接词与无检验滥用“显著”；贡献词汇闭环正文；标题精简先查文献；尊重海洋工程披露粒度 |
| `EVO-018` | 交稿继承性核查与常驻规则双源同步 | `triage-and-regression.md`（第四节）、`terminology-and-context-protocol.md`（第四节） | 多轮大改交稿前对照历史审阅版说明骨架继承与实质变更；`CONTEXT.md` 收口后同步清扫项目级 `AGENTS.md` 等常驻规则旧词 |
| `EVO-019` | 真实触发工况与实证根因解耦排查 | `auv-robotics-guardrails.md`（第三、五节）、`terminology-auv-slam.md`（2.3 节） | 动机锚定真实触发工况不随意泛化；立题前先解耦排查前端质量、协方差量级与重叠地形重复连边引发的观测似然重复计数（Over-counting） |
| `EVO-020` | 工程开关与次生真科学难题及数学建模 | `press-conference-and-prose.md`（第四节） | 单行工程开关本身不构核心问题，立意须聚焦其引发的系统次生矛盾，并落回规范的状态估计或概率图模型表述 |
| `EVO-021` | 防 AI 迎合数学幻觉、经典专名与源码核验 | `auv-robotics-guardrails.md`（第二、五节）、`terminology-auv-slam.md`（2.3 节）、`triage-and-regression.md`（第四节） | 宣称数学性质须经方程/梯度/海森耦合自证；严禁偷换 `Gauge fixation` 或用物理比喻充当正式变量；伪代码与实际求解器核对一致，拒迎合提问盲目肯定 |
| `EVO-022` | 跨范式与前后端职责边界清晰 | `auv-robotics-guardrails.md`（第三节）、`terminology-auv-slam.md`（2.3 节） | 融合架构显式界定前后端分工；前端误匹配与协方差失配在前端准入解决，不把后端常规鲁棒核包装成前端兜底创新 |
| `EVO-023` | 隔离废弃探索草稿与清扫网页角标残留 | `terminology-and-context-protocol.md`（第四节）、`triage-and-regression.md`（第四节） | 已被证伪的探索期 AI 草稿与伪代码立即标废隔离防回流；终稿回归显式清扫网页复制残留的粘连数字角标 |
| `EVO-024` | 方法节直觉先行、一分钟口述与一图一命题 | `press-conference-and-prose.md`（第一、四、五节）、`triage-and-regression.md`（第三节） | 方法节先讲物理/工程直觉与存在理由再给公式，禁为普通操作硬套宏大理论壳；每幅图表聚焦单一认知任务；收稿前过一分钟口述主线检验 |
| `EVO-025` | 最终任务收益检验、新接手者自检与防盲目消融 | `SKILL.md`、`auv-robotics-guardrails.md`（第一、五节）、`press-conference-and-prose.md`（第四节）、`triage-and-regression.md`（第五节） | 过程/代理指标不等于最终任务收益，须交代相对强简单基线的净增益；问题决定方法并以新接手者视角自检；克制自动派活，尊重海洋工程传统不盲目堆砌消融 |
| `EVO-026` | 去外部模型升华空话、论辩腔与同类全稿通扫 | `press-conference-and-prose.md`（第五节）、`triage-and-regression.md`（第四节）、`terminology-auv-slam.md`（2.2 节） | 禁抽象“XX性”双联名、空转尾句（有效支撑了/提供了基础/几何保真度）、论辩起手式与生造复合词（条带子地图）；被指一处立即通扫全稿同类表达交作者拍板 |
| `EVO-027` | 插图标签与正文图引双向对齐及禁词全稿回扫 | `triage-and-regression.md`（第四节）、`terminology-and-context-protocol.md`（第四节） | 图面可见标签 ↔ 图注 ↔ 正文图引严格对应，图引不挂图面未画辅助条件句尾；新增禁用词立即回扫其余章节、旧图注与图源文本 |
| `EVO-028` | 英文词义与顶刊语料双核、控连字符与防二次造词 | `auv-robotics-guardrails.md`（第二节）、`press-conference-and-prose.md`（第三节）、`terminology-auv-slam.md`（1.2、2.2、2.8 节） | 英文核心短语与拟替换词均须经顶刊语料与词义双核（`relative`/`interval`/`zero mean`）；清理顶刊主流无连字符词，无固定复合词时用简洁自然短语，严防替换词二次造词 |
| `EVO-029` | 外场数据实验口径、正文去超参值与多稿源同轮同步 | `auv-robotics-guardrails.md`（第一节）、`press-conference-and-prose.md`（第三节）、`terminology-auv-slam.md`（2.7、2.8 节）、`terminology-and-context-protocol.md`（第四节）、`triage-and-regression.md`（第四节） | 真实外场数据离线序贯验证高层统一写 `experiments on sea trial datasets` / `field datasets`（禁仿真/`Replay experiments`/`sea-trial`/`on sea trials`）；正文不散落算法内部超参数值（保留 `$3\sigma$` 与评估/数据规格）；锁词后同轮同步双语多稿源与图源并重编 PDF |

## 四、增量演化区（活跃上限 20 条）

> 当前活跃区已清空（`0 / 20`）。新教训须先与上表查重合并；确属新类且通过脱敏校验后，自 `EVO-030` 起按第二节标准模板追加。逼近 20 条上限时，将高频稳定规则升格至主参考文档并降级为上表索引。
