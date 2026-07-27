# Paper Recommendations - 2026-07-03

## Summary

- Research directions: Semantic Communications, Multi-Agent Wireless Networks, Wireless Resource Allocation, Reinforcement Learning for Communications
- Recommendations: 30
- Minimum score: 2.5

## Recommended Papers

### 1. Quantum Machine Learning for Wireless-Powered UAV Positioning in 6G Digital Twin SAGIN With Cooperative Nano-Satellite Constellations

- Score: 24.0
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552462
- Published: 2026-06-05
- Matched directions:
  - Multi-Agent Wireless Networks (3.6): title=6G
  - Wireless Resource Allocation (10.0): title=6G; summary=edge computing, latency, mobile edge computing, resource allocation, wireless
  - Reinforcement Learning for Communications (10.4): title=6G; summary=DRL, deep reinforcement learning, edge computing, reinforcement learning, resource allocation

Energy-efficient space–air–ground integrated networks (SAGINs) are vital for sustainable
communications. This study presents an energy-aware SAGIN framework that utilizes a uncrewed aerial
vehicle (UAV)-mounted mobile edge computing (MEC) platform enhanced by digital-twin technology, UAV
energy harvesting via wireless power transfer, and a nano-satellite constellation with MEC
facilities. We formulate a joint optimization problem for UAV trajectory planning, task offloading,
computational resource allocation, and satellite load balancing as a mixed-integer nonlinear
programming (MINLP) problem that minimizes the weighted system cost while satisfying energy and
latency constraints. To address this complex problem, two quantum-driven deep reinforcement learning
(QD-DRL) algorithms namely quantum-driven cost-effective advantage actor–critic (QD-CE-A2C) and
quantum-driven cost-effective proximal policy optimization (QD-CE-PPO) are proposed. These
algorithms employ angle encoding with learnable parameters and variational quantum neural networks
to enhance policy exploration and accelerate convergence. Simulation results demonstrate that the
proposed QD-DRL approaches achieve superior cost efficiency and ensure effective service to all
access points within the defined mission duration. Moreover, QD-DRL approaches achieved higher
cumulative rewards and faster convergence compared to classical DRL baselines. Consequently, the
proposed frameworks provide a scalable and intelligent paradigm for cost-efficient resource
management in future 6G-enabled SAGINs.

### 2. Mobile-Edge Computing in SAGINs: A Hybrid Action Space P-DDQN Algorithm for Joint Offloading and Resource Allocation

- Score: 21.5
- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11589540
- Published: 2026-06-30
- Matched directions:
  - Wireless Resource Allocation (7.5): title=resource allocation; summary=edge computing, latency, mobile edge computing
  - Reinforcement Learning for Communications (13.0): title=resource allocation; summary=DDPG, DRL, deep Q-network, deep reinforcement learning, edge computing, policy gradient, reinforcement learning

The flexible deployment of uncrewed aerial vehicles (UAVs) and the wide-area coverage of low Earth
orbit (LEO) satellites make their integration in space–air–ground integrated networks (SAGINs) a
promising solution for communication in resource-constrained remote areas. This paper proposes a
SAGIN framework supporting mobile edge computing (MEC) with a three-layer architecture, which
provides heterogeneous computing resources for ground Internet of Things (IoT) devices and enables
users in remote and underdeveloped regions to access computational services. Our objective is to
minimize the weighted sum of energy consumption and latency in the SAGIN subject to satellite
coverage time constraints and partial task offloading requirements. The optimization problem is
formulated as a mixed-integer nonlinear programming (MINLP) challenge that jointly optimizes the
UAV’s three-dimensional trajectory, IoT device association, transmit power, and task assignment. The
coupled optimization variables form a hybrid action space with both discrete and continuous actions.
To address this challenge, a parameterized double deep Q-network (P-DDQN) algorithm based on deep
reinforcement learning (DRL) is proposed. The proposed method employs the DDQN algorithm to handle
discrete actions and the deep deterministic policy gradient (DDPG) algorithm to generate continuous
actions. Simulation results show that the proposed algorithm outperforms several baseline schemes in
terms of system cost, providing an efficient solution for highly coupled hybrid decision
optimization problems in SAGINs.

### 3. Hybrid Bit and Semantic Communications for UAV-Enabled Wireless Power Transfer Networks: A Decision-Assisted Deep Reinforcement Learning Approach

- Score: 21.25
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11554051
- Published: 2026-06-08
- Matched directions:
  - Semantic Communications (12.15): title=semantic communications, wireless; summary=semantic communication, semantic communications, wireless
  - Reinforcement Learning for Communications (9.1): title=deep reinforcement learning, reinforcement learning; summary=actor-critic

Semantic communications which can significantly reduce spectrum consumption in wireless networks,
have recently become a popular research area. When combined with wireless power transfer (WPT),
semantic communications can help achieve high spectral efficiency for energy-limited devices in
wireless communications. In energy-constrained and link budget-limited scenarios such as UAV
networks, the integration of semantic communications and WPT enables highly energy-efficient
transmission mechanisms. In this paper, we investigate semantic communications in UAV-enabled WPT
networks. To achieve adaptability to varying signal-to-noise ratio (SNR) and task requirements, we
introduce a multi-layer hybrid bit and semantic communication framework. We adopt a semantic
communication efficiency metric and aim to maximize it by jointly optimizing UAV trajectory, energy
harvesting base station (EHBS) selection, user association, semantic mode selection, and energy
harvesting time allocation. To address this complex long-term optimization problem, we introduce the
distributional soft actor-critic (DSAC) algorithm and introduce a decision assistant to further
enhance the convergence performance of DSAC. Simulation results validate the effectiveness of the
proposed method and framework and demonstrate that our algorithm can achieve superior long-term
optimization performance in dynamic network environments.

### 4. Toward Secure and Reliable SAGIN: Learning-Driven Multi-Dimensional Resource Scheduling for Multi-RIS-Assisted OTFS Transmission

- Score: 20.45
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552610
- Published: 2026-06-05
- Matched directions:
  - Wireless Resource Allocation (8.75): title=scheduling; summary=RIS, beamforming, scheduling, wireless
  - Reinforcement Learning for Communications (11.7): title=scheduling; summary=DRL, actor-critic, beamforming, deep reinforcement learning, reinforcement learning, scheduling

As a key component of the space-air-ground integrated network (SAGIN), low Earth orbit (LEO)
satellites aim to provide global coverage and reliable services under high-speed mobile conditions,
which are critically challenged by severe Doppler effect and inherent broadcast security threats. To
address these issues, this paper investigates a multi-reconfigurable intelligent surface
(RIS)-assisted orthogonal time frequency space (OTFS) downlink transmission system, where a LEO
satellite serves multiple information receivers and potential eavesdroppers acting as energy
receivers via simultaneous wireless information and power transfer (SWIPT). By jointly optimizing
multi-dimensional resource variables, such as transmit beamforming and RIS reflection coefficients
of the spatial domain, and the symbol scheduling matrix of the time-frequency domain, this paper
aims to maximize the sum secrecy rate while satisfying constraints on satellite transmit power, the
legitimate users’ quality of service, and energy-harvesting requirements. Given the high-
dimensional, non-convex, and NP-hard nature of this problem, we develop an enhanced actor-critic
deep reinforcement learning (DRL) framework. The core innovation lies in designing an episodic
return-prioritized experience selection mechanism with online mixing, which significantly improves
the sampling efficiency and policy stability by intelligently selecting training data. Simulation
results demonstrate that the proposed approach outperforms existing schemes in achieving a higher
sum secrecy rate, providing a practical and efficient resource scheduling solution for building
secure and reliable next-generation SAGIN.

### 5. DRL-Based Joint Beamforming and Surface Shape Optimization for Flexible Intelligent Metasurface-Aided ISAC Systems

- Score: 20.2
- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00951
- Published: 2026-07-02
- Authors: Maoyuan Wang, Qian Zhang, Jiancheng An, Xuejun Cheng, Zheng Dong, Deqiang Wang
- Categories: cs.IT, math.IT
- Matched directions:
  - Wireless Resource Allocation (7.5): title=beamforming; summary=QoS, beamforming, wireless
  - Reinforcement Learning for Communications (11.7): title=beamforming; summary=DDPG, DRL, beamforming, deep reinforcement learning, policy gradient, reinforcement learning

arXiv:2607.00951v1 Announce Type: new Abstract: Integrated sensing and communication (ISAC) unifies
high-precision sensing and wireless data transmission. In this paper, we investigate the design of
ISAC systems enabled by flexible intelligent metasurface (FIM) and aim to minimize the Cram\'er-Rao
bound (CRB) with quality of service (QoS) constraints using deep reinforcement learning (DRL).
Specifically, we formulate the joint design of beamforming matrix and FIMs surface shape to reduce
the CRB subject to transmit power, QoS and the FIMs surface shape constraints. However, the non-
convex formulation makes optimization problem difficult to solve. To tackle this issue, we develop a
deep deterministic policy gradient (DDPG) actor critic DRL scheme for the joint design, guided by a
constraint aware reward to progressively improve sensing performance. Numerical results demonstrate
that jointly optimizing the beamforming matrix and the FIMs surface shape substantially decreases
CRB while ensuring communication quality compared with existing rigid arrays.

### 6. Large Language Models for Optimization in Next-Generation Wireless Network Management: A Survey

- Score: 19.15
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11477808
- Published: 2026-04-08
- Matched directions:
  - Wireless Resource Allocation (8.75): title=wireless; summary=6G, latency, resource allocation, wireless
  - Reinforcement Learning for Communications (10.4): title=wireless network; summary=6G, DRL, deep reinforcement learning, reinforcement learning, resource allocation

The rapid advancement toward sixth-generation (6G) wireless networks has significantly intensified
the complexity and scale of optimization problems, including resource allocation and trajectory
design, often formulated as combinatorial problems in large discrete decision spaces. However,
traditional optimization methods, such as heuristics and deep reinforcement learning (DRL), face
practical challenges in meeting stringent latency and scalability requirements, especially in large-
scale, highly dynamic, and reconfiguration-sensitive deployments in increasingly heterogeneous and
resource-constrained network environments. Large language models (LLMs) present a transformative
paradigm by enabling natural language-driven problem formulation, context-aware reasoning, and
adaptive solution refinement through advanced semantic understanding and structured reasoning
capabilities. This paper provides a systematic and comprehensive survey of LLM-enabled optimization
frameworks tailored for wireless networks. We first introduce foundational design concepts and
distinguish LLM-enabled methods from conventional optimization paradigms. Subsequently, we
critically analyze key enabling methodologies, including natural language modeling, solver
collaboration, and solution verification processes. Moreover, we explore representative case studies
to demonstrate LLMs’ transformative potential in practical scenarios such as optimization
formulation, low-altitude economy networking, and intent networking. Finally, we discuss current
research challenges, examine prominent open-source frameworks and datasets, and identify promising
future directions to facilitate robust, scalable, and trustworthy LLM-enabled optimization solutions
for next-generation wireless networks.

### 7. AD-VRAN: DRL-Based Adaptive Deployment of Virtualized RAN in an Open Telco Edge Cloud

- Score: 19.0
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11488363
- Published: 2026-04-20
- Matched directions:
  - Multi-Agent Wireless Networks (3.6): summary=6G, MARL, multi-agent
  - Wireless Resource Allocation (5.0): summary=6G, QoS, resource allocation, wireless
  - Reinforcement Learning for Communications (10.4): summary=6G, DRL, MARL, MDP, Markov decision process, deep reinforcement learning, reinforcement learning, resource allocation

As wireless networks evolve to support diverse applications such as augmented reality (AR), virtual
reality (VR), distributed AI, and autonomous driving, traditional RAN architectures like Distributed
RAN (D-RAN) and Centralized RAN (C-RAN) struggle to meet increasingly stringent and heterogeneous
Quality of Service (QoS) demands. D-RAN offers localized processing for latency-sensitive tasks,
while C-RAN centralizes resources for efficiency, but both lack the flexibility to dynamically adapt
to varying traffic and application requirements. Emerging 6G networks are shifting toward open,
virtualized RAN (vRAN) architectures, enabling real-time resource allocation and network
reconfiguration to accommodate fluctuating demands. However, this virtualization introduces complex
trade-offs across computing, networking, and application performance metrics, requiring intelligent
orchestration. In this work, we propose a deep reinforcement learning (DRL)-based orchestration
policy implemented as a RAN intelligent controller (RIC) xApp, designed to optimize vRAN deployment
and configuration in multi-cell scenarios. We formulate the joint optimization problem as a Markov
Decision Process (MDP) and apply a multi-agent RL (MARL) framework to find the optimal policy.
Simulation results demonstrate that our approach achieves the highest composite QoS score compared
to traditional architectures, heuristic, and other RL-based methods by adaptively updating the vRAN
deployment configurations, reducing resource usage while maintaining equivalent application
performance.

### 8. Modeling and Operation of Underwater Intelligent Communication Systems: A Survey of Multi-Agent Reinforcement Learning-Based Approaches

- Score: 17.4
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11503247
- Published: 2026-05-04
- Matched directions:
  - Multi-Agent Wireless Networks (8.4): title=multi-agent; summary=6G, MARL, multi-agent, multi-agent reinforcement learning
  - Wireless Resource Allocation (2.5): summary=6G, resource allocation
  - Reinforcement Learning for Communications (6.5): summary=6G, MARL, multi-agent reinforcement learning, reinforcement learning, resource allocation

With the continuous evolution of the 6G sea-land-air integrated communication paradigm, underwater
intelligent communication systems have emerged as a prominent research focus in recent years. Due to
harsh environmental conditions, limited communication bandwidth, high propagation delays, and severe
energy constraints, the modelling and operation of underwater intelligent communication systems face
significant challenges in achieving intelligence, coordination, and sustainability. To meet the
above challenges, multi-agent reinforcement learning (MARL), characterized by its decentralized and
autonomous decision-making capabilities, has been regarded as a promising framework for intelligent,
distributed, and adaptive coordination in such environments. Nevertheless, there is still a lack of
comprehensive surveys on using MARL to optimize underwater communication networks. Therefore, this
survey provides a comprehensive overview of recent advancements in applying MARL techniques to
optimize underwater communication networks and bridges this gap. Specifically, we review the
fundamental components of MARL and explain why it is particularly well suited for optimizing
underwater networks. Then, we review MARL-based underwater applications in both static communication
systems and dynamic mobile networks, including routing strategies, network security, resource
allocation, MAC layer optimization, cooperative multi-robot formation, and target tracking.
Furthermore, we summarize algorithmic innovations tailored to underwater communication optimization,
focusing on improvements in training efficiency, robustness, and scalability. Building on these
analyses, we further analyze open challenges and outline future research directions for advancing
MARL-enabled underwater communication networks.

### 9. Hybrid GNN-Centric Architectures for AI-Native 6G Wireless Networks: A Comprehensive Survey

- Score: 16.4
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11474822
- Published: 2026-04-06
- Matched directions:
  - Multi-Agent Wireless Networks (6.0): title=6G; summary=6G, federated learning
  - Reinforcement Learning for Communications (10.4): title=6G; summary=6G, DRL, deep reinforcement learning, edge computing, reinforcement learning

The growing complexity, scale, and heterogeneity of 6G wireless systems call for a shift toward AI-
native architectures that are not only data-driven but also topology-aware, adaptive, and
distributed. Graph Neural Networks (GNNs), with their native support for graph-structured data, are
well-suited for modeling the irregular and dynamic relationships inherent in wireless communication
systems. However, standalone GNNs may be insufficient to address key 6G challenges such as continual
learning, data scarcity, and dynamic adaptation. This survey, therefore, explores the emerging
synergy between GNNs and complementary AI paradigms, including deep reinforcement learning (DRL),
federated learning (FL), meta-learning, generative models, mixture-of-experts (MoE), and world
models, enabling hybrid AI–GNN architectures for intelligent control, predictive adaptation, and
scalable optimization across the wireless stack. We systematically review how these GNN-centric AI
models can support intelligent functionality in next-generation network architectures such as O-RAN,
as well as core 6G domains, including edge computing for wireless systems, advanced MIMO, traffic
prediction, and digital twins. The survey also highlights key challenges in hybrid AI–GNN adoption,
particularly scalability, generalization across dynamic topologies, interpretability, and symbolic
reasoning, and discusses emerging strategies such as graph causality learning, dynamic GNNs, and
neurosymbolic integration to address them. By consolidating recent advances and outlining open
research directions, this work positions hybrid AI–GNN architectures as a promising approach toward
enabling intelligent, energy-efficient, and context-aware wireless systems for 6G and beyond.

### 10. Wireless Energy Transfer Solutions for Sustainable Connectivity Infrastructure From Space to Ground for 6G

- Score: 16.05
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11503312
- Published: 2026-05-01
- Matched directions:
  - Multi-Agent Wireless Networks (4.8): title=6G; summary=6G
  - Wireless Resource Allocation (11.25): title=6G, wireless; summary=6G, beamforming, wireless

The sixth generation (6G) wireless networks are expected to be supported by space-to-ground
infrastructures (SGIs) to enable global connectivity and intelligence. However, ensuring a
sustainable and continuous energy supply for SGIs, including satellites, high-altitude platforms,
and low-altitude platforms, remains a fundamental challenge. This paper presents a comprehensive
survey of wireless energy transfer technologies as key enablers for sustainable 6G connectivity from
space to ground. We first review fundamental WPT mechanisms, including radio-frequency and laser-
based approaches, and discuss their applicability in SGI-enabled networks (SGIENs). We then examine
practical energy provisioning architectures by mapping energy sources and delivery paths across
ground stations, aerial relays, and space-based platforms. Furthermore, advanced technologies such
as massive multiple-input multiple-output energy beamforming, cooperative energy relays, joint
waveform and rectifier design, and integrated mobility-aware beam control are reviewed to enhance
power delivery. Finally, we discuss network-level integration of energy, communication, sensing, and
computation, and outline open challenges in end-to-end efficiency optimization and promising
research directions. This survey provides a comprehensive overview and research roadmap toward self-
sustainable and carbon-neutral 6G infrastructures.

### 11. Optical Reflecting Intelligent Surface-Assisted Secure Visible Light Communication: An Inverse Pre-Reflection Model-Driven Deep Reinforcement Learning Approach

- Score: 15.25
- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11594001
- Published: 2026-07-02
- Matched directions:
  - Wireless Resource Allocation (1.25): summary=beamforming
  - Reinforcement Learning for Communications (13.0): title=deep reinforcement learning, reinforcement learning; summary=DRL, beamforming, deep reinforcement learning, reinforcement learning

Visible light communication (VLC) is emerging as a promising technology for next-generation
networks, attracting considerable attention due to its potential for high-speed and secure indoor
communication. To cope with the open visible light channel exposed to wiretapping, integrating
optical reflecting intelligent surface (ORIS) into VLC systems enables dynamic manipulation of
signal reflection paths, thereby altering channel states for legitimate users or eavesdroppers to
enhance communication security. Consequently, this paper investigates ORIS-assisted multi-user
secure VLC scenarios. Specifically, a deep reinforcement learning (DRL) based scheme is proposed,
aiming to maximize the system utility in terms of the secrecy rate, bit error rate, and energy
consumption by jointly optimizing the beamforming pattern of the LEDs and the orientations of the
ORIS. To overcome the challenges of traditional data-driven learning in high-dimensional continuous
spaces and time-varying complex environments, an inverse pre-reflection model-driven DRL scheme is
devised. It can effectively address the sparse reward issue in the optimization of the ORIS mirror
orientation, providing a more precise guidance for the learning and exploration of the DRL agent.
Furthermore, to better balance the quality-of-service among multiple users and try to avoid service
outage, an outage-aware DRL-based approach is proposed to reduce the outage probability. Simulation
results demonstrate that the proposed model-driven DRL-based scheme can effectively solve the
problem of multiuser anti-eavesdropping VLC in complex environments, and achieve superior
performance over some typical baseline schemes.

### 12. Mastering Beam Alignment for Satellite WPT: A Predictive ISAC Framework for Sustainable 6G Connectivity

- Score: 14.75
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552608
- Published: 2026-06-05
- Matched directions:
  - Multi-Agent Wireless Networks (6.0): title=6G; summary=6G, cell-free
  - Wireless Resource Allocation (8.75): title=6G; summary=6G, beamforming, latency, wireless

To tackle the distinctive challenges of satellite mobility—challenges that exert significant impacts
on both the reliability of communication links and the efficiency of wireless power transfer
(WPT)—we propose a distributed satellite-fusion cell-free (SFcf) integrated sensing and
communication (ISAC) architecture. Traditional adaptive beamforming, which performs reactive
compensation based on estimated channel state information (CSI), faces inherent limitations in
achieving robust data transmission and efficient energy delivery within such high-dynamic
environments, primarily due to its intrinsic latency. To surmount this bottleneck, we put forward a
novel closed-loop ISAC framework that facilitates a proactive paradigm for the joint transfer of
wireless information and power. The core concept lies in estimating the physical source of channel
variation—namely the satellite’s motion parameters—and utilizing these parameters to enable
predictive adaptation of both communication and energy beams. In this framework, sensing-derived
Doppler and time of arrival (ToA) parameters are fed back to actively pre-compensate for channel
mismatch, ensuring communication signals are robust and that energy beams remain precisely focused
on the moving target. Therefore, our proposed SFcf-ISAC framework is specifically designed to
validate this effective synergy, enabling sustainable 6G satellite-ground connectivity through high-
efficiency WPT, remote sensing and resilient high-mobility communication.

### 13. Resource Allocation for Pinching-Antenna Systems (PASS)-Enabled NOMA Communications

- Score: 13.75
- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568577
- Published: 2026-06-16
- Matched directions:
  - Wireless Resource Allocation (13.75): title=NOMA, resource allocation; summary=NOMA, beamforming, power allocation, scheduling, wireless

Pinching-antenna systems (PASS) have emerged as a promising technology due to their ability to
dynamically reconfigure wireless propagation environments. A novel PASS-based multi-user non-
orthogonal multiple access (NOMA) framework is proposed by exploiting the waveguide-division (WD)
transmission characteristic. Specifically, each NOMA user cluster is served by one dedicated
waveguide, and the corresponding pinching beamforming is exploited to enhance the intra-cluster
performance while mitigating the inter-cluster interference. Based on this framework, a sum-rate
maximization problem is formulated for jointly optimizing power allocation, pinching beamforming,
and user scheduling. To solve this problem, a two-step algorithm is developed, which decomposes the
original problem into two subproblems. For the joint power allocation and pinching beamforming
design, a penalty dual decomposition (PDD) algorithm is proposed to obtain the locally optimal
solutions. Specifically, the coupling constraints are alleviated through augmented Lagrangian
relaxation, and the resulting augmented Lagrangian (AL) problem is decomposed into four subproblems,
which are solved by the block coordinate descent (BCD) method. For the user scheduling, a low-
complexity matching algorithm is developed to solve the user-to-waveguide assignment problem.
Simulation results demonstrate that 1) the proposed PASS-based NOMA framework under the WD
transmission structure achieves significant sum-rate gain over conventional fixed-position antenna
systems and orthogonal multiple access (OMA) scheme; and 2) the proposed matching-based user
scheduling algorithm achieves near-optimal user-waveguide association with low computational
complexity.

### 14. Generative Feature Imputing—A Technique for Error-Resilient Semantic Communication

- Score: 13.3
- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11559159
- Published: 2026-06-11
- Matched directions:
  - Semantic Communications (10.8): title=semantic communication; summary=6G, deep joint source-channel coding, joint source-channel coding, semantic communication, source-channel coding
  - Wireless Resource Allocation (2.5): summary=6G, power allocation

Semantic communication (SemCom) has emerged as a promising paradigm for achieving unprecedented
communication efficiency in sixth-generation (6G) networks by leveraging artificial intelligence
(AI) to extract and transmit the underlying meanings of source data. However, deploying SemCom over
digital systems presents new challenges, particularly in ensuring robustness against transmission
errors that may distort semantically critical content. To address this issue, this paper proposes a
novel framework, termed generative feature imputing, which comprises three key techniques. First, we
introduce a spatial-error-concentration packetization strategy that spatially concentrates feature
distortions by encoding feature elements based on their channel mappings—a property crucial for both
the effectiveness and reduced complexity of the subsequent techniques. Second, building on this
strategy, we propose a generative feature imputing method that utilizes a diffusion model to
efficiently reconstruct missing features caused by packet losses. Finally, we develop a semantic-
aware power allocation scheme that enables unequal error protection by allocating transmission power
according to the semantic importance of each packet. Experimental results demonstrate that the
proposed framework outperforms conventional approaches, such as Deep Joint Source-Channel Coding
(DJSCC) and JPEG2000, under block fading conditions, achieving higher semantic accuracy and lower
Learned Perceptual Image Patch Similarity (LPIPS) scores.

### 15. Gauging, Measuring, and Controlling Critic Complexity in Actor-Critic Reinforcement Learning

- Score: 12.7
- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00452
- Published: 2026-07-02
- Authors: Konstantin Garbers
- Categories: cs.LG, cs.AI
- Matched directions:
  - Reinforcement Learning for Communications (11.7): title=actor-critic, reinforcement learning; summary=PPO, actor-critic, reinforcement learning

arXiv:2607.00452v1 Announce Type: new Abstract: Actor-critic methods depend on learned critics, but
critic quality is often evaluated only indirectly through return, temporal-difference error, or
value loss. Critic complexity is introduced as an additional diagnostic and intervention dimension
for actor-critic reinforcement learning. The analysis uses spectral effective-rank entropy, a rank-
like summary of the singular-value distributions of critic weight matrices, to assess critic model
complexity. Across TD3 and PPO experiments, critic complexity is tracked together with return and
Monte Carlo value-estimation bias. The results show that critic complexity is measurable throughout
training and is systematically associated with training behavior, while also making clear that the
relationship is heterogeneous across algorithms, tasks, and hyperparameters. A direct complexity-
control intervention is then evaluated by adding a spectral-entropy penalty to the critic loss. This
intervention reliably changes the targeted spectral quantity, demonstrating that critic complexity
can be controlled rather than only observed. Return effects are treated as task-dependent evidence
rather than as a general performance claim, because overall complexity-control results vary.

### 16. Dual-Security-Assured Computation Offloading for ISCC LEO Satellite-Enabled Space–Air–Ground Networks

- Score: 12.6
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11471679
- Published: 2026-04-02
- Matched directions:
  - Multi-Agent Wireless Networks (1.2): summary=multi-agent
  - Wireless Resource Allocation (7.5): title=computation offloading; summary=computation offloading, latency, resource allocation
  - Reinforcement Learning for Communications (3.9): summary=deep reinforcement learning, reinforcement learning, resource allocation

This paper presents a Dual-Security-Assured Computation Offloading (DSACO) scheme for space-air-
ground networks (SAGNs), which exploits the integrated sensing, communication, and computing (ISCC)
capability of the low Earth orbit (LEO) satellite to support secure and efficient computation
offloading. In the proposed scheme, the air-ground mode serves as the default edge-processing
strategy due to its low latency and energy consumption, while the LEO satellite senses the malicious
aerial eavesdropper and protects the ground device (GD)-to-UAV links through directional anti-
eavesdropping jamming. When such protection becomes insufficient, the system switches to direct GD-
to-LEO offloading via dedicated frequency bands. Accordingly, the secure offloading process is
formulated as a worst-case average long-term energy minimization problem under sensing uncertainty.
To solve the resulting dual-timescale mixed-integer nonlinear problem, we develop a hierarchical
multi-agent deep reinforcement learning (H-MADRL) framework for the joint optimization of sensing
duration, UAV trajectories, computation offloading, and resource allocation. Simulation results
demonstrate that the proposed scheme significantly enhances system security while maintaining
offloading efficiency, and that the H-MADRL framework outperforms benchmark methods.

### 17. RIS for 6G THz Networks: Advances in Modeling, Hardware, Signal Processing, and Standardization

- Score: 12.5
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11494009
- Published: 2026-04-23
- Matched directions:
  - Wireless Resource Allocation (12.5): title=6G, RIS; summary=6G, RIS, beamforming, wireless

The integration of reconfigurable intelligent surfaces (RIS) with terahertz (THz) communication is
emerging as a transformative enabler for sixth-generation (6G) wireless networks, offering
unprecedented capacity, spectrum utilization, and propagation control. This paper presents a
comprehensive survey of RIS-assisted THz systems, with a focus on their design, performance, and
integration challenges. A unified taxonomy is introduced, organizing the discussion into key
domains: system architectures, channel modeling, hardware implementation, signal processing, and
experimental validation. The paper consolidates diverse technological perspectives by examining
metasurface hardware, wideband and near-field propagation modeling, and signal processing tailored
to THz-specific impairments. It further reviews advanced methods for beamforming, phase error
mitigation, and channel estimation under practical hardware constraints. Beyond performance
optimization, the work explores deployment paradigms including indoor coverage, autonomous aerial
vehicles (AAV)-based relays, and RIS integration in joint communication and sensing frameworks. A
major contribution of this survey is the detailed mapping between RIS design strategies and 6G use
cases, offering deployment guidelines and highlighting trade-offs across different tuning
mechanisms, fabrication techniques, and control architectures. The paper also addresses open
research challenges such as hardware scalability and real-time reconfigurability, ultimately serving
as a foundational reference for researchers and engineers developing next-generation RIS-enabled THz
communication systems.

### 18. Channel Estimation for 6G Near-Field Wireless Communications: A Comprehensive Survey

- Score: 12.5
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11454539
- Published: 2026-03-23
- Matched directions:
  - Wireless Resource Allocation (12.5): title=6G, wireless; summary=6G, beamforming, reconfigurable intelligent surface, wireless

Sixth-generation (6G) wireless communication systems are expected to embrace extremely large
aperture arrays (ELAAs), novel antenna architectures, and operation in high-frequency bands to meet
the rapidly growing demand for data transmission. By increasing the number of antenna elements,
ELAAs enable finer spatial resolution and enhanced beamforming capabilities. At these high operating
frequencies, an ELAA aperture may span tens or even hundreds of wavelengths, causing the propagation
conditions to gradually depart from the conventional far-field assumption, and making spherical-wave
effects increasingly prominent. More generally, near-field behavior is jointly determined by the
array size relative to the wavelength and the link distance, and it may also arise in short-range
deployments. Consequently, near-field propagation is expected to play a key role in 6G systems. In
the near-field region, the electromagnetic field impinges on the array with a non-negligible
wavefront curvature. Consequently, the channel is parameterized by both angular information and the
propagation distance (range) between transmitter and receiver. This additional distance-dependent
degree of freedom increases the dimensionality of the channel parameters and alters the structural
properties exploited by far-field channel estimators. As a result, straightforward extensions of
conventional far-field channel estimation techniques, typically designed to exploit only angular
information, to near-field scenarios may lead to significant high computational complexity. These
challenges motivate the development of estimation methods tailored to the distinctive
characteristics of near-field propagation. This paper provides a comprehensive overview of recent
advances in near-field channel estimation. From an electromagnetic-wave perspective, we first
delineate the boundary between near- and far-field regions and highlight the fundamental differences
in their propagation mechanisms. We then summarize representative ELAA architectures, spherical-
wavefront control techniques, emerging near-field applications, and ongoing standardization efforts
related to near-field communications. Next, we introduce widely used near-field channel models and
contrast them with their far-field counterparts. Finally, we systematically review major estimation
techniques under various system configurations, including single- and multi-user, as well as single-
and multi-carrier settings, covering both direct channel estimation between the base station and
user equipments, and cascaded channel estimation assisted by a reconfigurable intelligent surface.
The surveyed techniques reflect different trade-offs among estimation accuracy, complexity, and
robustness. Overall, this survey aims to provide technical insights and theoretical foundations for
efficient and scalable near-field channel estimation in 6G systems, while also highlighting key
challenges and promising future research directions.

### 19. Multibeam High Throughput Satellite: Hardware Foundation, Resource Allocation, and Precoding

- Score: 12.5
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11433662
- Published: 2026-03-13
- Matched directions:
  - Wireless Resource Allocation (12.5): title=precoding, resource allocation; summary=6G, precoding, radio resource allocation, resource allocation

With its wide coverage and uninterrupted service, satellite communication is a critical technology
for next-generation 6G communications. High throughput satellite (HTS) systems, utilizing multipoint
beam and frequency multiplexing techniques, enable satellite communication capacity of up to Tbps to
meet the growing traffic demand. Therefore, it is imperative to review the-state-of-the-art of
multibeam HTS systems and identify their associated challenges and perspectives. Firstly, we
summarize the multibeam HTS hardware foundations, including ground station systems, on-board
payloads, and user terminals. Subsequently, we review the flexible on-board radio resource
allocation approaches of bandwidth, power, time slot, and joint allocation schemes of HTS systems to
optimize resource utilization and cater to non-uniform service demand. Additionally, we survey
multibeam precoding methods for the HTS system to achieve full-frequency reuse and interference
cancellation, which are classified according to different deployments such as single gateway
precoding, multiple gateway precoding, on-board precoding, and hybrid on-board/on-ground precoding.
Finally, we discuss the challenges related to Q/V band link outage, time and frequency
synchronization of gateways, the accuracy of channel state information (CSI), payload light-weight
development, and the application of deep learning (DL). Research on these topics will contribute to
enhancing the performance of HTS systems and finally delivering high-speed data to areas underserved
by terrestrial networks.

### 20. 5G Configured Grant Scheduling for 5G-TSN Integration for the Support of Industry 4.0

- Score: 12.25
- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00704
- Published: 2026-07-02
- Authors: Ana Larra\~naga, M. Carmen Lucas-Esta\~n, Imanol Martinez, Javier Gozalvez
- Categories: cs.NI
- Matched directions:
  - Wireless Resource Allocation (11.25): title=5G, scheduling; summary=5G, latency, scheduling

arXiv:2607.00704v1 Announce Type: new Abstract: Factories are evolving towards digitalized data-
based ecosystems under the paradigm of the Industry 4.0 where new industrial services allow the
implementation of more robust, resilient and customized manufacturing systems. Such services (e.g.,
digital twins, extended reality or cooperative robots) will require highly reliable and
deterministic communication networks capable of supporting stringent latency and reliability
requirements. 5G networks and their future evolution have the necessary capabilities to meet these
requirements. However, the use of 5G in industrial environments requires its effective and efficient
integration with Time Sensitive Networking (TSN), which is becoming the standard wired technology
for Industry 4.0 environments. TSN provides unprecedented deterministic service levels with
perfectly bounded latencies. The integration of the industrial 5G and TSN networks will be key to
support the flexibility and determinism demanded by the Industry 4.0 paradigm. A critical aspect to
achieve this integration is the coordination of the schedulers of both networks. TSN has information
about the capabilities of the 5G-TSN integrated network, and it is in charge of deciding the path
and scheduling for each TSN traffic flow. The scheduling in 5G must be done according to the
scheduling decisions and information provided by TSN to guarantee the end-to-end latency
requirements of TSN traffic. In this context, this paper proposes a novel Configured Grant
scheduling scheme for 5G integrated into a TSN network that aims to meet the latency requirements of
the different TSN flows. The proposed scheme exploits the information provided by TSN about the
characteristics of the TSN traffic to coordinate its decision with the scheduling of TSN. This study
demonstrates that the proposed scheduling scheme considerably increases the number of TSN flows that
can be satisfactorily served.

### 21. Deep Reinforcement Learning in Software Defined Networking: A Survey, Research Challenges, and Future Perspectives

- Score: 11.7
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11359682
- Published: 2026-01-21
- Matched directions:
  - Reinforcement Learning for Communications (11.7): title=deep reinforcement learning, reinforcement learning; summary=DRL, deep reinforcement learning, reinforcement learning

Recent advancements in mobile and internet communication technologies have resulted in the increased
complexity and heterogeneity of networking systems. In order to manage these heterogeneous systems
more efficiently, there is a requirement for greater intelligence. Since traditional networks with
decentralized architecture face challenges in implementing machine learning (ML) techniques to
manage the network, the Software Defined Networking (SDN) paradigm offers a solution by decoupling
the network’s control functions and data forwarding functions, and centralizing network management
through a programmable controller. The centralized controller enables ML techniques to optimize
network-wide policies. However, traditional ML techniques, like Reinforcement Learning (RL), face
challenges in managing complex networks due to a large state space. Deep Reinforcement Learning
(DRL) addresses these issues by combining RL with Deep Learning (DL) that improves the learning
efficiency of traditional RL. In this paper, we provide a survey of DRL applications in various SDN
domains. First, related work and a brief background of SDN and DRL are provided. Then, we present an
overview of existing DRL methods. Further, we systematically review how DRL methods are applied in
the SDN from various perspectives, including Traffic Engineering, Quality of Service/Quality of
Experience optimization, and Security. We present case studies that highlight the effectiveness of
DRL in dynamic network environments, and also analyze the training architecture of DRL in SDN.
Finally, we highlight current research challenges, recent advances, and outline future research
directions.

### 22. Distributed Coordination for Heterogeneous Non-Terrestrial Networks

- Score: 11.4
- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11346918
- Published: 2026-01-12
- Matched directions:
  - Multi-Agent Wireless Networks (2.4): summary=6G, multi-agent
  - Wireless Resource Allocation (2.5): summary=6G, scheduling
  - Reinforcement Learning for Communications (6.5): summary=6G, deep reinforcement learning, policy gradient, reinforcement learning, scheduling

To achieve global coverage and ubiquitous connectivity, the non-terrestrial network (NTN) has been
regarded as a key enabler in the sixth generation (6G) network, which includes uncrewed aerial
vehicles (UAVs), high-altitude platforms (HAPs), and satellites. Since the unique characteristics of
various NTN platforms strongly affect their implementation and lead to a highly dynamic and
heterogeneous NTN scenario, achieving distributed coordination remains an important research
direction. However, the explicit and systematic analysis of the individual layers' challenges and
corresponding distributed coordination solutions in heterogeneous NTNs has not been proposed yet.
Therefore, in this article, we summarize the unique characteristics of each NTN platform, identify
communication challenges within individual layers, and propose potential delay-tolerant or delay-
sensitive coordinated solutions accordingly. We further analyse the feasibility of leveraging multi-
agent deep reinforcement learning (MADRL) algorithms to achieve the proposed coordinated solutions.
Finally, we present a case study of the joint scheduling and trajectory optimization problem in
heterogeneous NTN, where a two-timescale multi-agent deep deterministic policy gradient (TTS-MADDPG)
algorithm is developed to validate the effectiveness of distributed coordination.

### 23. Joint Beamforming and Beam Scheduling in SWIPT for Fractionated Spacecraft Systems

- Score: 11.25
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11556225
- Published: 2026-06-09
- Matched directions:
  - Wireless Resource Allocation (11.25): title=beamforming, scheduling; summary=beamforming, scheduling, wireless

Fractionated spacecraft is a novel technology to improve flexibility, robustness, and survivability
in future satellite systems by decomposing a traditional spacecraft into multiple functional
modules. This paper investigates simultaneous wireless information and power transfer (SWIPT) for a
fractionated spacecraft system, where a primary satellite (PS) equipped with a large scale antenna
array transmits energy signals to charge multiple energy-constrained miniaturized satellites (MSs)
in the near field of the PS, and simultaneously sends information signals to serve ground
information receivers (IRs) in the far field of the PS. A joint optimization problem of digital
beamforming, analog beamforming, and beam scheduling at the PS is developed to maximize the
achievable sum rate of the IRs subject to a requirement on MSs’ harvested energy. Due to the highly
coupled optimization variables and the binary beam-scheduling variables, the formulated problem is a
mixed-integer non-linear programming (MINLP) problem and hence, is difficult to solve. We first
develop an alternating optimization algorithm to solve the formulated problem based on the weighted
minimum mean-square error method, the manifold optimization method, and the matching theory. To get
a low-complexity solution of the formulated problem, we derive the coherence between near- and far-
field steering vectors. Then by exploiting the channel coherence, we propose a low-complexity
algorithm that transforms the original MINLP problem to a linear programming problem. Numerical
results are provided to validate the performance improvement of our proposed algorithms compared to
various benchmark schemes, and reveal the practical significance of our developed beamforming and
beam scheduling strategies for spectral- and energy-efficient fractionated spacecraft SWIPT.

### 24. Quantum Optimization and Local Search on Conflict Graphs for Radio Resource Allocation

- Score: 11.25
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11506379
- Published: 2026-05-05
- Matched directions:
  - Wireless Resource Allocation (11.25): title=radio resource allocation, resource allocation; summary=radio resource allocation, resource allocation, wireless

Quantum optimization is expected to resolve many computationally hard problems, such as Radio
Resource Allocation (RRA) in wireless communications and networking. However, given noisy
intermediate-scale quantum (NISQ) computers that supply a very limited number of effective logical
qubits after quantum error correction, computationally efficient algorithms are highly desirable to
facilitate quantum advantages, particularly the required number of qubits. To achieve quantum
advantageous optimization by small number of qubits, we formulate RRA as a Maximum Independent Set
(MIS) on dense conflict graphs, which is challenging for the Quantum Approximate Optimization
Algorithm (QAOA) using NISQ computing machines. We further propose a modified Quantum Local Search
(QLS) framework that decomposes the global MIS into overlapping subgraphs defined by a tunable
neighborhood radius. Hard (feasibility) constraints are enforced via partial mixers, while soft
(adjacency) constraints are resolved in a classical post-processing step. Considering practical
interference issues that are typically ignored in quantum computational research, we uniquely extend
the method to accommodate minimal-adjacency scenarios by specifying shared boundaries causing
adjacent-channel interference. While complexity analysis shows polynomial scaling in the number of
feasible placements, computational experiments demonstrate substantial savings on required qubits
and simultaneously achieving optimal solutions across multiple adjacency configurations. Qubit-
efficient quantum optimization of RRA by NISQ computers of significantly fewer qubits is therefore
accomplished.

### 25. Latency Minimization for URLLC in MEC-Enabled IoT Networks With Multi-Connectivity

- Score: 11.0
- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11578171
- Published: 2026-06-24
- Matched directions:
  - Wireless Resource Allocation (10.0): title=latency; summary=edge computing, latency, mobile edge computing, power allocation, subcarrier allocation

Ultra-reliable and low-latency communication (URLLC) is a key enabler of emerging Internet of Things
(IoT) applications such as industrial automation and autonomous driving. Mobile edge computing (MEC)
and multi-connectivity are two promising technologies for URLLC, where MEC reduces computation
latency and multi-connectivity mitigates communication latency. However, their joint design for end-
to-end (E2E) latency minimization remains largely unexplored. To address this gap, we propose a
novel framework that integrates MEC and multi-connectivity to minimize the overall E2E service
latency. Beyond reducing communication latency, multi-connectivity is further leveraged to enable
parallel computing, thereby accelerating task execution. We formulate an overall E2E service latency
minimization problem that jointly optimizes subcarrier allocation, blocklength allocation, transmit
power allocation, data splitting ratio, computation frequency allocation, and block error rate. The
formulated problem is a mixed-integer nonlinear programming problem. To solve this challenging
problem, we develop an efficient algorithm that derives the optimal computation frequency allocation
in closed form, employs simulated annealing based swapping for subcarrier allocation, and leverages
techniques such as alternating optimization, variable substitution, linear programming, bisection
search, and successive convex approximation for the remaining variables. Extensive simulations
demonstrate that the proposed algorithm consistently outperforms general optimization algorithms
such as genetic algorithm, pattern search algorithm and interior-point algorithm, and the baselines
designed for the infinite blocklength regime, intra-site multi-connectivity, and single connectivity
scenarios.

### 26. Joint Positioning, Beamforming, and Power Allocation in Full-Duplex MIMO With Position-Reconfigurable Antenna Arrays

- Score: 11.0
- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570784
- Published: 2026-06-18
- Matched directions:
  - Wireless Resource Allocation (10.0): title=beamforming, power allocation; summary=beamforming, power allocation

We consider a multi-user (MU) full-duplex (FD) multiple-input multiple-output (MIMO) communication
system, in which the base station transceiver is equipped with transmit and receive position
reconfigurable antennas (PRAs) to mitigate both MU-interference (MUI) and self-interference (SI)
while enhancing the desired signal quality. We first formulate a joint design of beamforming,
transmit power allocation, and antenna placement to maximize the weighted sum-rate of the considered
PRA-based MU-FD-MIMO system under the constraints on reconfigurable region size, minimum antenna
spacing, and transmit power. To address this highly non-convex problem, we then propose an
alternating optimization (AO) framework that decomposes the original problem into subproblems and
solves them iteratively. In particular, fractional programming techniques are used to separate the
optimization variables from the logarithmic and ratio terms, while the block successive upper bound
minimization method handles the non-convexity of PRA placement. Simulation results confirm a
significant performance gain when integrating PRAs into the MU-FD-MIMO system and demonstrate the
advantage of the proposed optimization framework.

### 27. Generative AI Meets 6G and Beyond: Diffusion Models for Semantic Communications

- Score: 10.8
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11506355
- Published: 2026-05-05
- Matched directions:
  - Semantic Communications (10.8): title=6G, semantic communications; summary=semantic communications, wireless

Semantic communications mark a paradigm shift from bit-accurate transmission toward meaning-centric
communication, essential as wireless systems approach theoretical capacity limits. The emergence of
generative AI has catalyzed generative semantic communications, where receivers reconstruct content
from minimal semantic cues by leveraging learned priors. Among generative approaches, diffusion
models stand out for their superior generation quality, stable training dynamics, and rigorous
theoretical foundations. However, the field currently lacks systematic guidance connecting diffusion
techniques to communication system design, forcing researchers to navigate disparate literatures.
This article provides the first comprehensive tutorial on diffusion models for generative semantic
communications. We present score-based diffusion foundations and systematically review three
technical pillars: conditional diffusion for controllable generation, efficient diffusion for
accelerated inference, and generalized diffusion for cross-domain adaptation. In addition, we
introduce an inverse problem perspective that reformulates semantic decoding as posterior inference,
bridging semantic communications with computational imaging. Through analysis of human-centric,
machine-centric, and agent-centric scenarios, we illustrate how diffusion models enable extreme
compression while maintaining semantic fidelity and robustness. By bridging generative AI
innovations with communication system design, this article aims to establish diffusion models as
foundational components of next-generation wireless networks and beyond.

### 28. Digital Twin-Assisted Federated Quantum Deep Reinforcement Learning for Resilient and Dynamic ISL Routing

- Score: 10.4
- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11513405
- Published: 2026-05-08
- Matched directions:
  - Reinforcement Learning for Communications (10.4): title=deep reinforcement learning, reinforcement learning; summary=deep reinforcement learning, reinforcement learning

Reliable low Earth orbit satellite networks (LEO-SNs) should be capable of optimally adapting to
dynamic environments and remaining resilient against smart jamming attacks. In this context, dynamic
inter-satellite link (ISL) routing is crucial for enabling efficient and adaptive data transmission
across any satellite network during smart jamming attacks. However, due to the environmental
variability, ISL routing becomes a complex time-sequential optimization problem. Accordingly, in
this study, we propose a digital twin-assisted federated quantum deep reinforcement learning (DT-
FQDRL) framework to solve dynamic ISL routing with faster convergence and minimal-error solutions.
The DT-FQDRL framework optimizes ISL routing by minimizing jamming success rate and total delay
while maximizing energy efficiency. Specifically, a digital twin (DT) replicates the LEO-SN
environment to simulate satellite interactions and jamming behaviors at each time step. In this
virtual setting, each satellite employs quantum deep reinforcement learning (QDRL) for local
training and long-term prediction. To enhance data privacy and prevent node conflicts, a
hierarchical federated learning scheme aggregates local QDRL models within the DT. The optimized
weights are then transferred to real satellites. Our numerical results demonstrate that the DT-FQDRL
framework reduces jamming success rate by 48.16%, decreases total delay by 22.26%, and improves
energy efficiency by 6.17% over existing benchmarks.

### 29. “X of Information” Continuum: A Survey on AI-Driven Multi-Dimensional Metrics for Next-Generation Networked Systems

- Score: 10.15
- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11421338
- Published: 2026-03-04
- Matched directions:
  - Semantic Communications (1.35): summary=semantic communication
  - Multi-Agent Wireless Networks (2.4): summary=federated learning, multi-agent
  - Wireless Resource Allocation (2.5): summary=latency, resource allocation
  - Reinforcement Learning for Communications (3.9): summary=deep reinforcement learning, reinforcement learning, resource allocation

The development of next-generation networking systems has shifted from throughput-based paradigms
towards intelligent, information-aware designs that emphasize information quality, relevance, and
utility rather than data volume. Classical network metrics such as latency and packet loss remain
significant but are insufficient for modern intelligent applications that include autonomous
vehicles, digital twins, and metaverse environments. This survey presents the first comprehensive
study of the “X of Information” continuum through a systematic four-dimensional taxonomic framework
that structures information metrics along temporal, quality/utility, reliability/robustness, and
network/communication dimensions. We uncover increasing interdependencies among these dimensions,
where temporal freshness triggers quality evaluation, which enables reliability appraisal that
supports effective network delivery. Our analysis reveals that artificial intelligence technologies
such as deep reinforcement learning, multi-agent systems, and neural optimization models enable
adaptive, context-aware optimization of competing information quality objectives. Our study of six
critical application domains that span autonomous transportation, industrial IoT, healthcare digital
twins, UAV communications, LLM ecosystems, and metaverse settings illustrates the promise of multi-
dimensional information metrics for diverse operational needs. The survey identifies key
implementation challenges that include metric integration, information-driven resource allocation,
semantic communication, and federated learning optimization. We highlight critical research agendas
in unified theoretical models, AI-augmented dynamic optimization, and cross-layer orchestration
mechanisms that lay the foundation for intelligent, value-aware communication systems.

### 30. Synergizing RSMA and Beyond Diagonal RIS for Integrated Sensing and Communication

- Score: 10.0
- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568815
- Published: 2026-06-16
- Matched directions:
  - Wireless Resource Allocation (10.0): title=RIS; summary=QoS, RIS, beamforming, reconfigurable intelligent surface, wireless

This paper presents a novel integrated sensing and communication (ISAC) system enhanced by a beyond
diagonal reconfigurable intelligent surface (BD-RIS) and rate-splitting multiple access (RSMA). In
the proposed framework, BD-RIS is employed to increase the degrees of freedom in beamforming design,
while RSMA is utilized to effectively manage multi-user interference, thereby improving the trade-
off between sensing and communication performance. We formulate a joint optimization problem that
maximizes the radar sensing signal-to-noise ratio (SNR) subject to communication quality-of-service
(QoS) constraints, a total transmit power budget, and the hardware constraints of BD-RIS. To tackle
this non-convex problem, we decompose it into two subproblems and solve them iteratively within an
alternating optimization (AO) framework. Specifically, the transmit beamforming matrix is optimized
using the majorization-minimization (MM) approach, and the BD-RIS reflection matrix is designed via
the penalty dual decomposition (PDD) method. Simulation results demonstrate the superiority of the
proposed BD-RIS aided RSMA-ISAC system over conventional diagonal RIS and SDMA-based schemes. Among
the BD-RIS architectures, the fully-connected configuration achieves the highest sensing
performance, whereas the group-connected architecture offers a favorable trade-off between
complexity and performance, providing a scalable solution for next-generation wireless systems.
