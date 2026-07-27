# 论文推荐 - 2026-07-03

## 今日概览

- 候选论文数量：416 篇，来自默认配置中的 IEEE ComSoc 期刊、IEEE Communications Magazine、IEEE Communications Surveys and Tutorials 以及 arXiv 通信/网络/信号处理相关 RSS。
- 推荐论文数量：12 篇。
- 今日值得关注的主题集中在三条线：语义通信从概念走向抗误码、抗干扰和任务/目标导向网络指标；SAGIN、LEO、UAV 和 MEC 场景中继续大量出现 DRL/MARL 资源调度；RIS/ISAC/近场和新型天线系统的优化问题仍然是无线资源分配的高密度方向。
- 排序依据为标题和摘要的语义相关性、通信场景真实性、方法可迁移性和对后续研究的启发性。关键词分数仅用于在 416 篇候选中粗筛。

## 重点推荐

### 1. Hybrid Bit and Semantic Communications for UAV-Enabled Wireless Power Transfer Networks: A Decision-Assisted Deep Reinforcement Learning Approach

- 推荐等级：强烈推荐
- 相关方向：Semantic Communications / Reinforcement Learning for Communications / Wireless Resource Allocation
- 中文简介：论文研究 UAV 使能的无线能量传输网络中的语义通信，将比特通信和语义通信组织成多层混合框架，以适应不同 SNR 和任务需求。作者联合优化 UAV 轨迹、能量采集基站选择、用户关联、语义模式选择和能量采集时间分配，并用带决策辅助的 distributional soft actor-critic 处理长期动态优化。
- 推荐理由：这篇文章与语义通信和无线资源分配的结合非常直接，不只是讨论语义编码本身，而是把语义效率放进 UAV、WPT 和动态网络控制里。摘要中有明确的优化变量和 DRL 算法设计，适合作为“语义通信加资源调度”的重点阅读对象。
- 可能价值：可为语义模式选择、语义效率度量、能量受限语义传输和 RL 控制框架提供建模参考。若你的研究关注 6G 语义通信的网络层落地，这篇很值得优先读全文。
- 不确定性：需要阅读全文确认语义效率指标是否适用于非图像/非分类任务，以及决策辅助模块相比普通 SAC 的增益来源。
- 来源：IEEE Journal on Selected Areas in Communications
- 链接：http://ieeexplore.ieee.org/document/11554051
- 日期：2026-06-08
- 作者：RSS 未提供

### 2. Generative Feature Imputing-A Technique for Error-Resilient Semantic Communication

- 推荐等级：强烈推荐
- 相关方向：Semantic Communications / Wireless Resource Allocation
- 中文简介：论文面向数字系统中的语义通信误码鲁棒性问题，提出 generative feature imputing 框架。核心包括空间误差集中式分包、基于扩散模型的丢失特征重构，以及按语义重要性分配功率的不等保护机制。
- 推荐理由：摘要显示它正面处理 SemCom 部署中的关键痛点：传输错误会扭曲语义关键内容。相比泛泛谈“语义通信节省带宽”，它给出了分包、生成式补全和语义感知功率分配三层机制，方向匹配强且问题具体。
- 可能价值：适合作为语义鲁棒传输、语义重要性建模、扩散模型辅助信道错误恢复的基线或启发。它也能帮助设计“语义特征重要性”和“物理层保护”之间的接口。
- 不确定性：摘要主要提到图像传输和 LPIPS，跨任务泛化能力需要阅读全文确认。
- 来源：IEEE Transactions on Wireless Communications
- 链接：http://ieeexplore.ieee.org/document/11559159
- 日期：2026-06-11
- 作者：RSS 未提供

### 3. Mobile-Edge Computing in SAGINs: A Hybrid Action Space P-DDQN Algorithm for Joint Offloading and Resource Allocation

- 推荐等级：强烈推荐
- 相关方向：Wireless Resource Allocation / Reinforcement Learning for Communications
- 中文简介：论文研究 SAGIN 中面向远程 IoT 服务的 MEC 框架，联合优化 UAV 三维轨迹、IoT 设备关联、发射功率和任务分配。由于动作空间同时包含离散和连续变量，作者提出参数化 double DQN，将 DDQN 用于离散动作，将 DDPG 用于连续动作生成。
- 推荐理由：这篇文章对“通信系统中的混合动作空间 RL”非常有参考价值，摘要中问题变量、约束和算法结构都很清楚。它比单纯套用 DRL 更可取，因为它专门处理 offloading/resource allocation 中离散决策和连续控制耦合的难点。
- 可能价值：可作为 SAGIN-MEC、任务卸载、混合动作强化学习和能耗/时延联合优化的强基线。若后续做多智能体或分层 RL，也可以从它的动作空间拆解方式出发。
- 不确定性：需要确认实验规模、卫星覆盖时间建模和 P-DDQN 在更大网络上的扩展性。
- 来源：IEEE Transactions on Wireless Communications
- 链接：http://ieeexplore.ieee.org/document/11589540
- 日期：2026-06-30
- 作者：RSS 未提供

### 4. Queue-Aware Graph Reinforcement Learning for UAV-ISAC-Assisted Maritime Data Collection

- 推荐等级：强烈推荐
- 相关方向：Multi-Agent Wireless Networks / Reinforcement Learning for Communications / Wireless Resource Allocation
- 中文简介：论文研究 HAP 辅助的稀疏协作 ISAC 海洋数据采集，多个 UAV 感知漂移浮标、采集监测数据并向 HAP 汇报后验估计。作者将长期目标建模为 queue-weighted buffered-collection MDP，提出结构化可行关联图 MARL，用异构图编码器和带掩码的序列 b-matching 策略生成合法 UAV-浮标关联。
- 推荐理由：这篇 arXiv 新稿比一般 UAV-ISAC 论文更强调队列、约束可行性和多智能体关联结构，和多智能体无线网络方向高度贴合。摘要还给出了 MAPPO 风格训练、独立队列状态 critic 和跨规模迁移结果，方法细节看起来很实。
- 可能价值：适合借鉴到多 UAV 数据采集、边缘感知调度、图神经网络加 MARL 的动作约束建模。它对“不是最大瞬时吞吐，而是长期队列效用”的问题设定也很有启发。
- 不确定性：目前是 arXiv 预印本，需要关注仿真设定是否足够贴近实际海洋通信链路。
- 来源：arXiv Electrical Engineering and Systems Science - Systems and Control
- 链接：https://arxiv.org/abs/2607.00324
- 日期：2026-07-02
- 作者：Bohan Li, Min Ye, Haochen Liu, Yongkang Gong, Ning Gao, Jie Nie, Pei Xiao, Xiuzhen Cheng

### 5. Toward Secure and Reliable SAGIN: Learning-Driven Multi-Dimensional Resource Scheduling for Multi-RIS-Assisted OTFS Transmission

- 推荐等级：推荐
- 相关方向：Wireless Resource Allocation / Reinforcement Learning for Communications
- 中文简介：论文面向 LEO 卫星下行 OTFS 传输中的安全和可靠性问题，引入多 RIS 辅助和 SWIPT 场景。它联合优化发射波束成形、RIS 反射系数和时频域符号调度矩阵，以最大化保密和速率，并提出增强 actor-critic DRL 框架。
- 推荐理由：它把 SAGIN、RIS、OTFS、安全传输、SWIPT 和 DRL 调度放在同一个问题中，通信场景明确且优化变量丰富。摘要中提到的 episodic return-prioritized experience selection 对提升采样效率和策略稳定性可能有方法价值。
- 可能价值：可作为 RIS-assisted satellite/OTFS 安全资源调度的参考，也可启发高维连续和离散资源联合控制中的经验选择机制。
- 不确定性：系统元素很多，阅读全文时需要判断贡献是否分散，以及每个模块的必要性是否充分。
- 来源：IEEE Journal on Selected Areas in Communications
- 链接：http://ieeexplore.ieee.org/document/11552610
- 日期：2026-06-05
- 作者：RSS 未提供

### 6. Collaborative Beam Hopping of Load Balancing and Interference Avoidance for Multi-GEO Satellite Systems Using QMIX

- 推荐等级：推荐
- 相关方向：Multi-Agent Wireless Networks / Reinforcement Learning for Communications / Wireless Resource Allocation
- 中文简介：论文研究多 GEO 卫星系统中的协同 beam hopping，同时处理负载均衡和同频干扰避免。作者构建吞吐、时延公平和负载均衡的多目标优化，并使用集中训练、分散执行的 QMIX 学习适合星上轻量部署的全局协同策略。
- 推荐理由：这篇论文是典型的多智能体无线资源控制问题，且场景不是抽象 toy problem，而是多波束卫星中的时空频资源重构。QMIX 与 CTDE 的使用也和多智能体无线网络方向非常契合。
- 可能价值：适合参考多卫星协作、beam hopping、轻量化星上策略部署和干扰惩罚设计。对后续做 MARL 资源调度的 reward shaping 很有帮助。
- 不确定性：摘要未说明动作粒度和星间信息交换开销，部署可行性需要阅读全文确认。
- 来源：IEEE Transactions on Wireless Communications
- 链接：http://ieeexplore.ieee.org/document/11592728
- 日期：2026-07-01
- 作者：RSS 未提供

### 7. Semantic-Empowered Simultaneous Wireless Power Transfer and Anti-Jamming Communication in UAV Relay Networks

- 推荐等级：推荐
- 相关方向：Semantic Communications / Wireless Resource Allocation
- 中文简介：论文将语义通信嵌入 UAV 两跳中继网络，并与 SWIPT 结合，用于能量受限且存在恶意干扰的通信环境。作者在不完美 CSI 下最大化 worst-case sum SemCom rate，并联合优化发射波束、接收解码器和功率分割比例。
- 推荐理由：这篇文章很适合关注“语义通信是否能带来物理层抗干扰收益”的读者。它没有使用 RL，而是用鲁棒 monotonic optimization 和低复杂度可行性检查，能与学习方法形成互补参考。
- 可能价值：可为语义速率、抗干扰语义链路、SemCom 和 SWIPT 联合设计提供理论建模视角。若后续想把语义通信与安全/鲁棒资源分配结合，这篇可作为关键参考。
- 不确定性：摘要中的 SemCom rate 定义和语义编码/解码可行性约束需要阅读全文确认。
- 来源：IEEE Journal on Selected Areas in Communications
- 链接：http://ieeexplore.ieee.org/document/11556237
- 日期：2026-06-09
- 作者：RSS 未提供

### 8. A Lightweight Gated Convolution and Attention Joint Source-Channel Coding Architecture for Bandwidth-Limited Wireless Image Transmission

- 推荐等级：推荐
- 相关方向：Semantic Communications
- 中文简介：论文提出 GMCA-JSCC，一种面向带宽受限无线图像传输的轻量化 JSCC 架构。它用 SNR 驱动的门控机制融合 CNN 和 attention，并通过多层 SNR conditioning 适配不同信道质量。
- 推荐理由：虽然题名没有直接写 Semantic Communications，但 JSCC 是默认配置中语义通信方向的重要强信号。摘要给出了实际部署相关指标，包括 FLOPs、时延、显存和边缘部署可行性，这让它比只追求重构质量的模型更值得关注。
- 可能价值：可用于学习自适应 JSCC、SNR 条件化、轻量 attention 设计和图像语义传输的工程化评估方式。它也适合作为语义/JSCC 方法的性能基线。
- 不确定性：它主要面向图像重构，是否具备任务语义层面的目标导向能力需要进一步确认。
- 来源：IEEE Transactions on Wireless Communications
- 链接：http://ieeexplore.ieee.org/document/11589542
- 日期：2026-07-01
- 作者：RSS 未提供

### 9. DRL-Based Joint Beamforming and Surface Shape Optimization for Flexible Intelligent Metasurface-Aided ISAC Systems

- 推荐等级：推荐
- 相关方向：Wireless Resource Allocation / Reinforcement Learning for Communications
- 中文简介：论文研究 flexible intelligent metasurface 使能的 ISAC 系统，目标是在通信 QoS 约束下最小化 CRB。作者联合优化波束成形矩阵和 metasurface 表面形状，并设计带约束感知奖励的 DDPG actor-critic 方案。
- 推荐理由：它是 2026-07-02 的 arXiv 新稿，和 ISAC、智能超表面、波束成形、DRL 都直接相关。相比传统 RIS 只优化相位，这里把表面形状也作为控制变量，问题设定更新。
- 可能价值：适合跟踪 FIM/可变形超表面的资源优化建模，也可参考其约束感知 reward 如何在 sensing-communication trade-off 中起作用。
- 不确定性：预印本摘要未给出复杂度和硬件可实现性细节，FIM 表面形状控制的物理约束需细读。
- 来源：arXiv Computer Science - Information Theory
- 链接：https://arxiv.org/abs/2607.00951
- 日期：2026-07-02
- 作者：Maoyuan Wang, Qian Zhang, Jiancheng An, Xuejun Cheng, Zheng Dong, Deqiang Wang

### 10. Generative AI-Enabled Cooperative Jamming for Secure Semantic Communication

- 推荐等级：推荐
- 相关方向：Semantic Communications
- 中文简介：论文关注 SemCom 在窃听环境中的安全问题，尤其是窃听者拥有强语义解码器时，语义信息仍可能被恢复。作者提出不改动语义编码器和解码器参数的安全 SemCom 框架，通过协作干扰器削弱窃听端重构能力，并在合法接收端使用残差细化模块抵消干扰影响。
- 推荐理由：它抓住了语义通信安全中的新问题：传统物理层安全指标不一定能覆盖语义级泄露。摘要中提到的 jammer-Bob 双人博弈和对 AE-SemCom、GEN-SemCom 的兼容性，说明它有较强的方法延展性。
- 可能价值：可启发语义安全、语义保密指标、协作干扰和生成式语义通信防护机制。适合与语义抗干扰、鲁棒 SemCom 论文一起阅读。
- 不确定性：实验主要基于人脸识别数据集和 PSNR，语义安全评价是否充分需要阅读全文判断。
- 来源：IEEE Transactions on Communications
- 链接：http://ieeexplore.ieee.org/document/11552392
- 日期：2026-06-05
- 作者：RSS 未提供

### 11. Edge AI Inference in 6G Mobile Networks: From Communication-Efficient Techniques to Task-Oriented Optimization

- 推荐等级：可关注
- 相关方向：Semantic Communications / Wireless Resource Allocation
- 中文简介：这是一篇关于 6G 移动网络中边缘 AI 推理的综述，覆盖通信高效技术、自适应模型部署、云边端协同推理和任务导向优化。摘要强调在端到端推理流程中协同网络资源，以提升判别式和生成式边缘 AI 的任务性能。
- 推荐理由：它不完全是传统语义通信论文，但“task-oriented optimization”与语义/目标导向通信高度相关。对于把通信资源分配和 AI 推理任务性能绑定起来的研究，这篇综述能提供问题分类和系统视角。
- 可能价值：适合用来梳理边缘推理中的通信-计算协同、任务性能指标和系统平台。可作为语义通信从链路层走向应用层的桥梁文献。
- 不确定性：综述类论文短期内不一定直接提供可复现实验基线，适合作为选题和分类框架参考。
- 来源：IEEE Communications Surveys and Tutorials
- 链接：http://ieeexplore.ieee.org/document/11510260
- 日期：2026-05-06
- 作者：RSS 未提供

### 12. AD-VRAN: DRL-Based Adaptive Deployment of Virtualized RAN in an Open Telco Edge Cloud

- 推荐等级：可关注
- 相关方向：Multi-Agent Wireless Networks / Reinforcement Learning for Communications / Wireless Resource Allocation
- 中文简介：论文面向开放电信边缘云中的 virtualized RAN 部署和配置问题，使用 DRL xApp 进行多小区 vRAN 编排。作者将联合优化建模为 MDP，并使用 MARL 在不同 RAN 架构和应用 QoS 需求之间做动态调整。
- 推荐理由：它的价值在于贴近 O-RAN/RIC/xApp 这类真实网络控制接口，适合关注 RL 如何进入实际 RAN 编排的人。与纯仿真的资源分配论文相比，它更偏系统和控制闭环。
- 可能价值：可为多小区 vRAN、O-RAN 智能控制、QoS 驱动资源编排提供系统设计参考。若研究方向涉及边缘云和 RAN 智能化，这篇可以作为应用背景。
- 不确定性：需要阅读全文确认实验平台是否真实部署，以及 MARL 的 agent 划分、状态观测和动作设计是否足够通用。
- 来源：IEEE Journal on Selected Areas in Communications
- 链接：http://ieeexplore.ieee.org/document/11488363
- 日期：2026-04-20
- 作者：RSS 未提供

## 按研究方向归纳

### Semantic Communications

- 强烈建议优先读：`Hybrid Bit and Semantic Communications for UAV-Enabled Wireless Power Transfer Networks`、`Generative Feature Imputing-A Technique for Error-Resilient Semantic Communication`。
- 可配套阅读：`Semantic-Empowered Simultaneous Wireless Power Transfer and Anti-Jamming Communication in UAV Relay Networks`、`Generative AI-Enabled Cooperative Jamming for Secure Semantic Communication`、`A Lightweight Gated Convolution and Attention Joint Source-Channel Coding Architecture`。
- 今日趋势：语义通信正在从“压缩和重构”扩展到能量受限、抗干扰、安全、功率分配和任务驱动网络性能。值得关注的核心问题是语义指标如何进入资源优化目标，而不是只作为应用层评价。

### Multi-Agent Wireless Networks

- 强烈建议优先读：`Queue-Aware Graph Reinforcement Learning for UAV-ISAC-Assisted Maritime Data Collection`。
- 可配套阅读：`Collaborative Beam Hopping of Load Balancing and Interference Avoidance for Multi-GEO Satellite Systems Using QMIX`、`AD-VRAN`。
- 今日趋势：多智能体方法更强调 CTDE、QMIX、MAPPO、图结构约束和轻量化部署。优秀候选不只是“多个 agent”，而是能把无线系统中的合法关联、负载约束、队列状态和干扰结构编码进策略。

### Wireless Resource Allocation

- 强烈建议优先读：`Mobile-Edge Computing in SAGINs`、`Toward Secure and Reliable SAGIN`。
- 可配套阅读：`DRL-Based Joint Beamforming and Surface Shape Optimization for Flexible Intelligent Metasurface-Aided ISAC Systems`、`Radio Resource Management for the Uplink of Hybrid Beamforming Systems`、`Resource Allocation for Pinching-Antenna Systems (PASS)-Enabled NOMA Communications`。
- 今日趋势：SAGIN/MEC、RIS/ISAC、NOMA/PASS、hybrid beamforming 都有大量候选。最值得看的论文通常有明确的联合优化变量、清晰约束和可解释的复杂度处理，而不是只报告一个黑箱智能算法。

### Reinforcement Learning for Communications

- 强烈建议优先读：`Mobile-Edge Computing in SAGINs` 和 `Queue-Aware Graph Reinforcement Learning for UAV-ISAC-Assisted Maritime Data Collection`。
- 可配套阅读：`Collaborative Beam Hopping ... Using QMIX`、`AD-VRAN`、`DRL-Based Joint Beamforming and Surface Shape Optimization`、`Toward Secure and Reliable SAGIN`。
- 今日趋势：DRL 在通信中的重点正在从单一连续控制转向混合动作空间、多目标、多智能体、约束可行动作采样和跨场景泛化。读这些论文时，建议重点比较状态/动作设计、约束处理、reward 构造和 baseline 是否公平。

## 备选关注

- `Generative AI Meets 6G and Beyond: Diffusion Models for Semantic Communications`：综述性质强，适合梳理扩散模型和生成式语义通信。
- `Semantic and Goal-Oriented Wireless Network Coverage: The Area of Effectiveness`：提出超越传统覆盖的 AoE 概念，对目标导向通信和边缘 AI 网络规划有启发。
- `Quantum Optimization and Local Search on Conflict Graphs for Radio Resource Allocation`：如果关注量子优化和 RRA，可作为小众但有新意的方向观察。
- `Large Language Models for Optimization in Next-Generation Wireless Network Management`：适合了解 LLM 在无线网络优化建模、求解器协作和意图网络中的潜在角色。
