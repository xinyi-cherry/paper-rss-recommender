# Paper Candidate Digest - 2026-07-03

This file is an input packet for Codex analysis. Do not treat the order below as a recommendation ranking.
For the final report, Codex should write Chinese paper introductions and Chinese recommendation reasons based on the title and abstract.

## Research Directions

### Semantic Communications

- Priority weight: 1.35
- Positive signals: semantic communication, semantic communications, semantic-aware communication, semantics-aware communication, task-oriented communication, goal-oriented communication, meaning-aware communication, intent-aware communication, knowledge-driven communication, knowledge graph, information bottleneck, joint source-channel coding, deep joint source-channel coding, JSCC, deep JSCC, end-to-end communication, source-channel coding, 6G, wireless, edge intelligence
- Strong signals: semantic communication, semantic communications, semantic-aware, semantics-aware, task-oriented communication, goal-oriented communication, joint source-channel coding, JSCC
- Negative signals: semantics of programming languages, semantic segmentation, semantic web

### Multi-Agent Wireless Networks

- Priority weight: 1.2
- Positive signals: multi-agent, multi agent, multiagent, MARL, multi-agent reinforcement learning, cooperative learning, decentralized learning, distributed learning, distributed optimization, game theory, mean-field game, federated learning, swarm intelligence, UAV network, vehicular network, device-to-device, D2D, cell-free, edge network, wireless network, 6G
- Strong signals: multi-agent, multi agent, multiagent, MARL, decentralized, distributed, cooperative
- Negative signals: social network analysis, software agent

### Wireless Resource Allocation

- Priority weight: 1.25
- Positive signals: resource allocation, radio resource allocation, power allocation, spectrum allocation, bandwidth allocation, channel allocation, subcarrier allocation, user association, scheduling, beamforming, precoding, interference management, network slicing, computation offloading, edge computing, mobile edge computing, NOMA, massive MIMO, cell-free massive MIMO, reconfigurable intelligent surface, intelligent reflecting surface, RIS, energy efficiency, latency, QoS, wireless, 5G, 6G
- Strong signals: resource allocation, power allocation, spectrum allocation, bandwidth allocation, channel allocation, scheduling, beamforming, network slicing, offloading
- Negative signals: cloud-only, data center scheduling

### Reinforcement Learning for Communications

- Priority weight: 1.3
- Positive signals: reinforcement learning, deep reinforcement learning, DRL, Q-learning, deep Q-network, DQN, actor-critic, policy gradient, PPO, DDPG, SAC, Markov decision process, MDP, multi-agent reinforcement learning, MARL, resource allocation, power control, spectrum access, dynamic spectrum access, scheduling, beamforming, network slicing, edge computing, wireless network, communication network, 5G, 6G
- Strong signals: reinforcement learning, deep reinforcement learning, DRL, Q-learning, DQN, actor-critic, policy gradient, PPO, DDPG, SAC, Markov decision process, MDP, MARL
- Negative signals: robotics-only, game playing, Atari

## Candidate Papers

- Candidates: 416
- Lookback days preference: 14

### C1. Optical Reflecting Intelligent Surface-Assisted Secure Visible Light Communication: An Inverse Pre-Reflection Model-Driven Deep Reinforcement Learning Approach

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11594001
- Published: 2026-07-02

Abstract:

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

### C2. Near-Field Sparse Bayesian Channel Estimation and Tracking for XL-IRS-Aided Wideband mmWave Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11593984
- Published: 2026-07-02

Abstract:

The rapid development of 6G systems demands advanced technologies to boost network capacity and
spectral efficiency, particularly in the context of intelligent reflecting surfaces (IRS)-aided
millimeter-wave (mmWave) communications. A key challenge here is obtaining accurate channel state
information (CSI), especially with extremely large IRS (XL-IRS), due to near-field propagation,
high-dimensional wideband cascaded channels, and the passive nature of the XL-IRS. In addition, most
existing CSI acquisition methods fail to leverage the spatio-temporal sparsity inherent in the
channel, resulting in suboptimal estimation performance. To address these challenges, we consider an
XL-IRS-aided wideband multiple-input multiple-output orthogonal frequency division multiplexing
(MIMO-OFDM) system and propose an efficient channel estimation and tracking (CET) algorithm.
Specifically, a unified near-field cascaded channel representation model is presented first, and a
hierarchical spatio-temporal sparse prior is then constructed to capture two-dimensional (2D) block
sparsity in the polar domain, one-dimensional (1D) clustered sparsity in the angle-delay domain, and
temporal correlations across different channel estimation frames. Based on these priors, a tensor-
based sparse CET (TS-CET) algorithm is proposed that integrates tensor-based orthogonal matching
pursuit (OMP) with particle-based variational Bayesian inference (VBI) and message passing.
Simulation results demonstrate that the TS-CET framework significantly improves the estimation
accuracy and reduces the pilot overhead as compared to existing benchmark methods.

### C3. Communication-Efficient Over-the-Air Federated Learning via Lightweight Gradient Compression

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11594002
- Published: 2026-07-02

Abstract:

Integrating over-the-air computations into the model aggregation process of federated learning (FL)
offers a promising solution to mitigate the communication bottleneck in FL model training. In this
approach, all the clients modulate their intermediate parameters, such as gradients, onto the same
set of orthogonal waveforms and transmit the resulting signals to the edge server simultaneously.
Capitalizing on the superposition property of the radio channel, the server can extract an
automatically aggregated global gradient from the received radio signal. However, the limited number
of orthogonal waveforms imposes a constraint on the dimensionality of transmittable updates,
hindering the adoption of more advanced, but high-dimensional models. In light of this challenge, we
propose OFLight, a lightweight, yet effective, gradient compression algorithm tailored for OTA-FL
systems. Specifically, in each communication round, the edge server constructs a low-rank projection
matrix based on the received gradient matrix from the previous round (initialized with an
independent and identically distributed standard normal matrix in the first round) and broadcasts
it, along with the global model, to all clients in the system. Based on this matrix, every client
projects its locally updated gradient matrix into a low-dimensional subspace through a linear
operation. The clients upload only their compressed gradients via OTA computations, and the edge
server can perform a linear decompression on the received signal, retrieving the original gradient
dimension. Moreover, an error feedback mechanism is incorporated to compensate for the approximation
error under aggressive compression. We derive analytical expressions for the convergence rate of
both convex and non-convex loss functions, quantitatively demonstrating the effect of OFLight on the
OTA-FL training efficiency. We also conduct extensive experiments to corroborate the efficacy of the
proposed method.

### C4. Pinching Antennas-Assisted Sensing: A Ziv-Zakai Bound (ZZB) Perspective

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00234
- Published: 2026-07-02
- Authors: Hao Jiang, Chongjun Ouyang, Yuanwei Liu, Arumugam Nallanathan, Robert Schober
- Categories: eess.SP

Abstract:

arXiv:2607.00234v1 Announce Type: new Abstract: The sensing capability of the pinching-antenna
system (PASS) is analyzed from a Ziv-Zakai bound (ZZB) perspective, motivated by the sensing
ambiguity arising from the multimodal observation model inherent to PASS. In comparison to other
Bayesian sensing bounds, the ZZB provides a lower bound on the mean-squared error (MSE) across a
broad range of signal-to-noise ratios (SNRs) and accounts for ambiguity in the likelihood functions.
First, an observation model is developed for an uplink sensing scenario where a single sensing
target transmits uplink pilots to a single-waveguide PASS receiver equipped with multiple pinching
antennas (PAs). Building on this model, general ZZB expressions are derived for arbitrary prior
distributions of the target's position, and are then specialized to the Gaussian and uniform cases.
Second, the asymptotic ZZBs in low- and high-SNR regimes are characterized, and the relationship
between the ZZBs and the conventional Bayesian Cram\'er-Rao bound (BCRB) is further studied by
introducing the concept of an ambiguity function. Furthermore, to reduce the high computational
complexity of direct evaluation of the ZZB, SNR-free and SNR-aware surrogate objective functions are
proposed to facilitate ZZB-based optimization for enhancing sensing performance. Numerical results
demonstrate that: i) Compared with the BCRB, the ZZB provides a tight sensing performance lower
bound over a wide range of SNRs, ii) the ambiguity-awareness of the ZZB can address the
multimodality-induced ambiguity in sensing, thereby yielding a reliable lower bound on the MSE, and
iii) the proposed surrogate objective functions enable effective ZZB minimization with a lower
computational complexity.

### C5. ADC-Aware End-to-End Optimization of a Dynamic Metasurface Antenna with Strong Mutual Coupling for Monostatic Scene Classification

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00253
- Published: 2026-07-02
- Authors: Philipp del Hougne
- Categories: eess.SP, physics.app-ph

Abstract:

arXiv:2607.00253v1 Announce Type: new Abstract: Dynamic metasurface antennas (DMAs) enable
programmable wave-domain signal processing that can be jointly optimized with downstream digital
processing in an end-to-end manner. Existing studies, however, typically assume ideal analog-to-
digital conversion (ADC) and often rely on simplified electromagnetic models. Here, we study ADC-
aware end-to-end optimization of a monostatic sensing pipeline based on a DMA with strong mutual
coupling (MC). We model the wave domain using an MC-aware multiport-network model whose parameters
were experimentally estimated for a fabricated chaotic-cavity-backed DMA with 96 one-bit-
programmable meta-elements. We perform ADC-aware end-to-end optimization of the DMA configurations
and digital classifier, either with awareness of a fixed uniform ADC or, optionally, with jointly
learned ADC decision thresholds, and compare against baselines that assume an ideal ADC and/or
ignore MC. Our results show that ADC awareness is essential in low-resolution ADC regimes: with one-
bit ADCs and eight DMA configurations, deploying an ideal-ADC-trained system with a uniform one-bit
ADC reduces the test accuracy from 95.5% to 56.0%, whereas ADC-aware training with the same fixed
uniform one-bit ADC achieves 87.2%. We also show that without MC awareness the accuracy drops to the
random-guess level. Learning non-uniform ADC thresholds provides at most modest additional gains
over fixed uniform ADCs in the considered DMA-based sensing pipeline.

### C6. Evolving Intelligent Complex Systems via Intellicise Networks: Architecture, Technologies, and Pathways

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00316
- Published: 2026-07-02
- Authors: Ping Zhang, Rui Meng, Xiaodong Xu, Song Gao, Zixuan Huang, Yaheng Wang, Yinqiu Liu, Ruichen Zhang, Yiming Liu, Kaiwen Yu, Yaping Sun, Han Meng, Haonan Tong, Huishi Song, Qianqian Yang, Shuoyao Wang, Lexi Xu, Qinghe Du, Geng Sun, Jiawen Kang, Gang Wu, Yiqing Zhou, Haixia Zhang, Zesong Fei, Aimin Hao, Ming Li
- Categories: eess.SP

Abstract:

arXiv:2607.00316v1 Announce Type: new Abstract: Future engineering infrastructures are evolving into
large-scale, open, heterogeneous, and wirelessly interconnected complex systems. These systems
present significant challenges in optimizing network resource utilization, managing high-dimensional
information spaces, and accommodating diverse business requirements. Intellicise networks,
characterized by Intent-driven operation, semantic-native capability, and distributed intelligence,
offer a promising paradigm for enabling such intelligent complex systems. We provide a systematic
exploration of future intelligent complex systems from the perspective of intellicise networks.
Specifically, we propose a cross-domain intelligent communication network architecture based on
intellicise networks, grounded in information theory, systems theory, game theory, and cybernetics.
The architecture comprises a cross-layer organizational framework, multi-functional planes, and
novel information flows. The cross-layer framework defines the vertical evolution from perception
and cognition to decision, while the control, user, data, computation, intelligence, and security
planes deliver horizontal intellicise capabilities. Moreover, data, knowledge, model, and task flows
interconnect the various layers and planes, forming a closed-loop process that derives simplicity
from high-level intelligene while concurrently pursuing enhanced. Building on this architecture, we
review key enabling technologies, tracing their evolution from semantic extraction to intent
understanding, from heterogeneous resource integration to self-configuration and self-optimization,
from generative artificial intelligence (AI) to agentic AI, and from embodied AI to symbodied AI.
Additionally, we present a case study on intellicise networks for embodied agent communications and
discuss representative applications and services for intelligent complex systems.

### C7. Semantic-based Internet of Embodied Intelligence: Visions and Frontiers

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00342
- Published: 2026-07-02
- Authors: Yaheng Wang, Rui Meng, Xiaodong Xu, Yiming Liu, Feiliang Song, Linyuan Hu, Huishi Song, Lexi Xu, Tony Q. S. Quek, Ping Zhang
- Categories: eess.SP

Abstract:

arXiv:2607.00342v1 Announce Type: new Abstract: Recent advances in generative artificial
intelligence (AI) and embodied intelligence (EI) enable autonomous agents to interact with the
physical world. However, scaling these systems into networks of multiple agents, namely the Internet
of EI (IoEI), faces critical bottlenecks. These include the overhead of massive multimodal data
transmission and the decoupling of logical reasoning from physical constraints. To address these
challenges, we envision the Semantic-based IoEI (SIoEI), which leverages semantic information as a
unified metric throughout the agent lifecycle. We systematically define four key dimensions of EI:
perception, intelligence, control, and communication. We further elaborate how semantic empowerment
revolutionizes environmental perception, cognition and task planning, action generation and robust
control, and communication and networking. We also present a case study to verify that, the
semantic-empowered end-to-end process significantly improves channel robustness and reduces end-to-
end latency for EI. Finally, we outline critical open research directions for the SIoEI paradigm.

### C8. B2X Networks: Joint Design of Communication and Control for Embodied Intelligence

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00537
- Published: 2026-07-02
- Authors: Yuanwei Liu, Xu Gan, Zhaolin Wang, Chongjun Ouyang, Hao Jiang, Zongyao Zhao, Kaibin Huang, Robert Schober
- Categories: eess.SP

Abstract:

arXiv:2607.00537v1 Announce Type: new Abstract: This article proposes the concept of \emph{brain-
body-to-everything (B2X)} networks to facilitate the integration of wireless networks and embodied
intelligence. In this framework, the \emph{brain} refers to the intelligence functions for
reasoning, planning, and decision-making, the \emph{body} denotes the physical embodied agent that
senses and acts in the real world, and \emph{X} represents the surrounding ecosystem involved in the
brain-body interaction loop. Two B2X architectures with \emph{distributed} and \emph{centralized}
brains are introduced to characterize different placements of intelligence across the body, base
station, and core network. The uplink and downlink designs of B2X networks are then discussed under
a representative base-station-side brain setting. For the uplink, communication is redesigned for
B2X state acquisition under event urgency, sensing volume, and simultaneous multi-body access. For
the downlink, communication is redesigned to coordinate command delivery and conventional service
under shared radio resources. Based on these uplink and downlink considerations, a communication-
control Pareto boundary is further used to characterize the loop-level trade-off between wireless
transmission performance and control quality in B2X networks. Finally, several open research
problems are discussed to guide future B2X network design.

### C9. Measurement-Based Characterization and Statistical Modeling of 6G Urban Low-Altitude A2G Channels across FR1 and FR3

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00541
- Published: 2026-07-02
- Authors: Bin Ao, Jianhua Zhang, Pan Tang, Peijie Liu, Boyang He, Hao Zheng
- Categories: eess.SP

Abstract:

arXiv:2607.00541v1 Announce Type: new Abstract: Unmanned aerial vehicle (UAV) communications have
been recognized as a key component of future sixth-generation (6G) space-air-ground-sea integrated
networks. Accurate characterization and modeling of air-to-ground (A2G) channels are essential for
the design and optimization of low-altitude communication systems. This paper presents a wideband
A2G channel measurement campaign in an urban environment at 2.85 and 4.6~GHz in FR1 and 7.25~GHz in
the FR3 frequency band, each with a bandwidth of 250~MHz. To enable reliable line-of-sight (LoS) and
non-line-of-sight (NLoS) propagation state identification, a weakly supervised method is developed
by fusing geometric priors, channel features, and spatial consistency constraints. Furthermore,
based on the measured data, A2G channel characteristics are extracted and analyzed under LoS/NLoS
conditions across different frequency bands, including path loss (PL), shadow fading (SF), power
delay profile, root-mean-square delay spread (RMS-DS), and Rician $K$-factor. The results show that
the close-in model fits the measured PL more accurately than the 3GPP reference model, and that NLoS
propagation leads to larger path loss exponents and stronger SF than LoS propagation. For channel
delay characteristics, higher-frequency channels exhibit fewer effective MPCs and weaker delay
dispersion, indicating increased channel sparsity. Specifically, the mean RMS-DS under LoS
conditions decreases from 93.11 to 46.84~ns, while the mean Rician $K$-factor increases from 9.16 to
12.88~dB. The statistical results further show that the RMS-DS and the Rician $K$-factor can be well
characterized by lognormal and normal distributions, respectively. Moreover, the movement of the
receiver in a complex scattering environment intensifies the spatial non-stationarity of the A2G
channel.

### C10. Frame-Based AFDM-ISAC Waveform Design With Chirp-Enabled Pulse Compression

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00632
- Published: 2026-07-02
- Authors: Qu Luo, Zilong Liu, Musavian Leila, Thomos Nikolaos, Qihao Peng, Pei Xiao
- Categories: eess.SP

Abstract:

arXiv:2607.00632v1 Announce Type: new Abstract: This paper proposes an Affine frequency division
multiplexing (AFDM)-empowered integrated sensing and communications (ISAC) design, referred to as
AFDM-ISAC. We first design a novel AFDM-ISAC frame structure that consists of both ISAC and pure
data symbols. Each ISAC symbol consists of a single chirp subcarrier for both sensing and channel
estimation, while the remaining subcarriers are allocated for communication. Building upon this
structure, we present an analog-domain sensing receiver that down-mixes the received echo with a
local chirp to fully exploit \textit{chirp compression} gains avoiding the need for full-duplex
hardware. In addition, a sensing fusion algorithm, guided by AFDM modulation parameters, is further
proposed in the digital domain. Leveraging the distinct features of the proposed AFDM-ISAC frame, we
present a low-complexity channel estimation scheme for high mobility channels based on a generalized
complex exponential basis expansion model (GCE-BEM), along with an optimal power allocation strategy
between pilot and data symbols. Moreover, to support frame-based AFDM communications, a GCE-BEM-
based Kalman filter is also employed for robust intra-frame channel estimation.

### C11. Assessing Cardiac Dynamics through RF Sensing for Hemodynamic Monitoring in Pacemakers

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00791
- Published: 2026-07-02
- Authors: A. Khaleghi, J. Bergsland, I. Balasingham
- Categories: eess.SP, cs.SY, eess.SY

Abstract:

arXiv:2607.00791v1 Announce Type: new Abstract: This paper examines the use of radiofrequency (RF)
channels for hemodynamic monitoring in cardiac pacemakers. It analyzes RF signal variations between
intracardiac transceivers in the right ventricle (RV) and right atrium (RA), as well as subcutaneous
receivers, to determine their correlation with cardiac dynamics. The study shows that temporal RF
signal variations closely align with cardiac rhythm, allowing for the estimation of parameters such
as chamber volume, valve behavior, and pressure changes. These results underscore the potential of
RF-based sensing as a novel method for real-time cardiac monitoring in pacemaker systems.

### C12. Meta-Transfer Learning for mmWave Beam Alignment

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00860
- Published: 2026-07-02
- Authors: Ahmet Nuri Cevik, Sinem Coleri
- Categories: eess.SP, cs.AI, cs.SY, eess.SY

Abstract:

arXiv:2607.00860v1 Announce Type: new Abstract: Millimeter-wave (mmWave) beam alignment plays a
critical role in next-generation wireless systems, yet its efficient implementation remains
challenging. Meta-learning and transfer learning have been explored to enable deep learning-based
beam prediction models to rapidly adapt to unseen environments; however, existing meta-learning
approaches adapt the entire network and are trained from random initialization, leading to a large
number of updated parameters and a high meta-training cost, while transfer learning approaches
restrict adaptation to part of the network but do not exploit episodic meta-learning, which
explicitly trains the model over multiple tasks, to optimize the adaptation process itself. To
overcome these limitations, we propose MTL-BA, a meta-transfer learning framework for beam alignment
in millimeter-wave multiple-input single-output (MISO) systems that freezes a pre-trained
convolutional backbone and meta-learns only lightweight Scale-and-Shift (SS) adapters together with
a classifier head. Warm-starting from the pre-trained model and restricting adaptation to the SS
adapters and classifier head reduce both the adaptation cost and the meta-training budget without
sacrificing prediction performance. Simulation results on the DeepMIMO ray-tracing dataset show that
MTL-BA matches the accuracy and spectral efficiency of full fine-tuning across various SNR levels
despite updating approximately $17\times$ fewer parameters than both full fine-tuning and Model-
Agnostic Meta-Learning (MAML), outperforms last-layer fine-tuning while updating a comparable number
of parameters, and approaches MAML's performance while requiring $60\%$ fewer meta-training epochs.

### C13. Lightweight Vision-Aided Beam Tracking for Cross-Environment mmWave Communications

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00936
- Published: 2026-07-02
- Authors: Mengyuan Ma, Ahmed Alkhateeb, Nhan Thanh Nguyen, A. Lee Swindlehurst, Markku Juntti
- Categories: eess.SP

Abstract:

arXiv:2607.00936v1 Announce Type: new Abstract: Sensing-aided beam tracking is a promising approach
to reduce the overhead for millimeter-wave beam management. However, real-world application remains
challenging due to rapid channel variations and substantial environmental differences across
deployment scenarios. Developing low-complexity sensing assisted approaches that generalize to
diverse environments can alleviate the problem. With this motivation, this paper proposes a
lightweight vision-aided model for cross-environment beam tracking. The task is formulated as a
sequence-to-sequence classification problem, where the model jointly predicts the current and future
optimal beams from past visual observations. We develop a low-complexity model based on depthwise
separable convolutions and introduce hierarchical data augmentation and beam power-based label
smoothing to improve robustness and generalization. Experimental results on real-world images from
two geometrically distinct DeepSense 6G scenarios show that the proposed strategies consistently
improve cross-environment beam prediction accuracy up to 84% across the current and three future
time slots, outperforming the state-of-the-art solution. Notably, this performance is achieved while
reducing the number of model parameters and computational complexity by factors of approximately 52
and 79, respectively, compared with the high-capacity ResNet baseline.

### C14. Channel Estimation and Beamforming for Microwave Linear Analog Computers (MiLACs)-Aided Multiuser MISO Systems

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00954
- Published: 2026-07-02
- Authors: Qiaosen Zhang, Matteo Nerini, Bruno Clerckx
- Categories: eess.SP, cs.IT, math.IT

Abstract:

arXiv:2607.00954v1 Announce Type: new Abstract: Microwave linear analog computers (MiLACs) have
recently gained attention for future gigantic multiple-input multiple-output (MIMO) systems by
enabling beamforming with greatly reduced hardware and computational cost. However, channel
estimation for MiLAC-aided multiuser systems remains an open problem. Conventional channel
estimation requires many radio-frequency (RF) chains to access full-dimensional received signals,
followed by massive digital processing, which undermines the advantages of MiLAC-aided systems in
reducing the number of RF chains and computational complexity. In this paper, we propose
computationally efficient channel estimation and beamforming schemes for MiLAC-aided multiuser
multiple-input single-output (MU-MISO) systems with a limited number of RF chains. We consider the
general case where different user groups experience different channel correlation matrices. By
exploiting the rank deficiency of these matrices, the proposed schemes use MiLAC to compress the
full-dimensional received signals in the analog domain, making them compatible with the available RF
chains while preserving the essential channel information. Then, in the digital domain, only low-
dimensional channel estimation is performed based on these compressed observations, substantially
reducing computational cost. We further show how regularized zero-forcing beamforming (R-ZFBF) can
be efficiently realized from the low-dimensional channel estimates through a cascade of two MiLACs,
which offers greater computational flexibility than a single MiLAC. Numerical results show that the
proposed schemes reduce computational complexity up to $1540\times$ and $16108\times$, for channel
estimation and beamforming, respectively, while achieving performance comparable to digital
baselines.

### C15. Opportunistic Positioning with LEO Satellites based on SSB from NR NTN

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00967
- Published: 2026-07-02
- Authors: Rainer Bachl, Muhammad Nabeel, Tingting Lei
- Categories: eess.SP

Abstract:

arXiv:2607.00967v1 Announce Type: new Abstract: Forthcoming Low Earth Orbit (LEO) satellite networks
such as Starlink's Mobile Satellite Service (MSS) will incorporate the New Radio (NR) Non-
Terrestrial Network (NTN) standard. The Synchronization Signal Block (SSB) specified as part of NR
is periodically broadcast for cell search and initial access. We propose to exploit the SSB for
opportunistic receiver positioning. Doppler shift measurements are modeled and pseudoranges are
derived from SSB while also taking into account the receiver's clock bias and drift. The resulting
per satellite integer ambiguity in the pseudorange is resolved by geometry alone, without inter-
satellite differencing or an a-priori position. Measurements are taken from SSBs of multiple
satellites and at multiple occasions per satellite, whereby the SSBs are subject to different
transmission timings and varying propagation delays. Finally, a simulation model is developed for
positioning based on the actual Starlink constellation and the NR NTN standard to evaluate the
positioning accuracy to be expected. The proposed approach achieves a mean positioning error of less
than 10m without requiring any modification of the NR NTN standard.

### C16. Low-Complexity Sensing-Aware PAPR Reduction for AFDM-based ISAC Systems

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.01064
- Published: 2026-07-02
- Authors: Eya Gourar, Abdul Karim Gizzini, Yahia Medjahdi, Patrick Sondi, Laurent Clavier
- Categories: eess.SP

Abstract:

arXiv:2607.01064v1 Announce Type: new Abstract: Integrated sensing and communication (ISAC) has
emerged as a key technology for future wireless networks by enabling communication and environmental
sensing through a common waveform and hardware platform. Among the candidate waveforms for ISAC,
Affine Frequency Division Multiplexing (AFDM) had attracted significant attention due to its
robustness in high-mobility environments, but it suffers from a high peak-to-average power ratio
(PAPR). In this paper, we propose a sensing-aware chirp-subcarrier reservation (CSR) framework that
reduces PAPR while improving ranging performance. The proposed method combines low-complexity
gradient-based PAPR minimization with a randomized local search that exploits the phase sensitivity
of the AFDM autocorrelation function to suppress delay low-ambiguity-zone (LAZ) sidelobes. Numerical
results show that the proposed scheme achieves significant PAPR reduction together with significant
sidelobe suppression, resulting in improved weak-target detection performance.

### C17. Urban Deceleration Behavior Modes Under Scene Context: An Early-Kinematic Classifier from Argoverse 2 Multi-Agent Trajectories

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00027
- Published: 2026-07-02
- Authors: Eni Solomon Laughter
- Categories: cs.RO, cs.LG, cs.SY, eess.SP, eess.SY

Abstract:

arXiv:2607.00027v1 Announce Type: cross Abstract: Urban deceleration is one of the most empirically
studied yet least taxonomically organized behaviors in car-following research. Recent perception-
equipped autonomous-vehicle datasets enable trajectory-anchored mode discovery. We extract 1,219
sustained deceleration events from 234 urban driving logs of the Argoverse 2 Sensor dataset, encode
each event in a 19-dimensional kinematic feature vector, discover behavioral modes via K-means
clustering with bootstrap stability analysis, and quantify modulation by eleven scene-context
variables. A HistGradientBoosting classifier predicts mode membership from the first 1.0 s of each
event. Four stable modes emerge with a bootstrap Adjusted Rand Index of 0.897 across 50 resamples:
anticipatory soft (62.8%), reactive closing (30.6%), brake-like jerk (4.8%), and an outlier category
(1.8%). Only pair age shows a medium effect (epsilon^2 = 0.085); scene geometry and vulnerable-road-
user proximity show negligible effects. The early-event classifier achieves macro-F1 = 0.758 at 1.0
s, with scene context contributing +0.059 F1 over kinematics alone. Modes are regime-invariant in
medium-speed driving (ARI = 0.817) but regime-dependent at low speed (ARI = 0.166). A small set of
stable kinematic modes structures urban deceleration; early-window jerk dominates predictive signal;
and pair age is the primary contextual modulator.

### C18. An analog ac voltage amplifier based on a single straintronic magnetic tunnel junction

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00104
- Published: 2026-07-02
- Authors: Cael Johnson, Rahnuma Rahman, Supriyo Bandyopadhyay
- Categories: cond-mat.mes-hall, eess.SP

Abstract:

arXiv:2607.00104v1 Announce Type: cross Abstract: Magnetic tunnel junctions (MTJs) are known for
their digital applications (memory and logic). A special class of them called "straintronic"
magnetic tunnel junctions (s-MTJ) has lately emerged as a potential platform for analog applications
because their conductance can be varied continuously with mechanical strain generated with a gate
voltage. The conductance versus gate voltage (transfer) characteristic always has a linear region
and that can be leveraged for a variety of analog applications. Here, we discuss one such
application, namely analog voltage amplification. If the s-MTJ's gate voltage is fixed around the
midpoint of the linear region and a small ac voltage is superimposed on it, then the ac voltage can
be amplified without distortion as long as its amplitude is small enough to avoid gate voltage
excursion beyond the linear region. Unlike a transistor-based voltage amplifier whose amplification
is determined solely by the transistor's internal parameters - namely the transconductance and Early
resistance - here the amplification can be varied by an external power supply voltage. We examine
the maximum allowed amplitude and frequency of input signal for distortion-free amplification by
modeling the magnetization dynamics and derive an expression for the amplification.

### C19. Decision Feedback Differential Detection for Reconfigurable Intelligent Surfaces

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00121
- Published: 2026-07-02
- Authors: Jiawei Qiu, Harry Leib
- Categories: cs.IT, eess.SP, math.IT

Abstract:

arXiv:2607.00121v1 Announce Type: cross Abstract: This work considers a Differential Reflecting
Modulation (DRM) scheme for Reconfigurable Intelligent Surfaces (RIS) not requiring channel state
information (CSI). When operating over time-varying fading channels, such schemes with Conventional
Differential Demodulation (CDD) receivers experience high error floors and performance degradation.
To address these issues, we propose a Decision Feedback Differential Detection (DFDD) technique for
DRM. We explore the application of DFDD for RIS DRM and conduct extensive Monte-Carlo simulations to
analyze performance. Results demonstrate the viability of our DFDD technique across various RIS
scenarios and highlight the importance of proper parameter selection to achieve good performance.
The DFDD scheme is also compared with uncoded and Differential Space-Time Modulation (DSTM) coded
DRM using CDD based receivers. We observe that at low SNR, the DFDD scheme performs almost as well
as the DRM with CDD scheme, but worse than the DSTM coded DRM. As the SNR increases however, both
CDD-detected systems encounter high error floors while the error rate of DFDD based scheme continues
to improve until it reaches a relatively low error floor. It is shown that the chief merits of
employing DFDD receivers in such RIS systems is the low error floors they provide over time varying
fading channels, albeit at expense of a small increased complexity.

### C20. Device Passport: Enabling Spatio-Temporal Pretrained Models to Generalize Across Input Layouts

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00249
- Published: 2026-07-02
- Authors: Geeling Chau, Ran Liu, Juri Minxha, Wenhui Cui, Erdrin Azemi, Ellen L. Zippi, Behrooz Mahasseni, Christopher M. Sandino
- Categories: cs.LG, eess.SP

Abstract:

arXiv:2607.00249v1 Announce Type: cross Abstract: New device layouts pose a challenging modeling
problem due to the lack of large datasets for each specific layout. Biosignal foundation models
offer a plausible solution if they are able to generalize to new layouts effectively. To improve
cross-layout transfer, we study how different channel embedding techniques behave when pretraining
layouts differ substantially from the downstream decoding layout. We propose Device Passport, a new
channel embedding technique that learns experts and mixture models that take each channel's
functional activity and metadata as input. This contrasts with prior embedding methods, which
typically use only functional information or only metadata to look up learned or fixed positional
embeddings. Across controlled subset-transfer experiments and realistic transfer to ear-EEG, Device
Passport is competitive overall and improves over the strongest learned baseline in the layout-
transfer regimes that motivate this work. These results suggest that channel embedding design is a
key consideration when reusing large-scale pretrained biosignal models on new devices.

### C21. Polarimetric SAR Model Fitting for Soil Moisture Retrieval: Study of PALSAR-2 data over a Heterogeneous Mine Environment in Finland

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00294
- Published: 2026-07-02
- Authors: Oleg Antropov, Alireza Hamedianfar, Matthieu Molinier, Ulla Salmela, Hanna Kukkula, Lauri Seitsonen, Pauliina Liwata-Kentt\"al\"a, Maarit Middleton
- Categories: eess.IV, eess.SP

Abstract:

arXiv:2607.00294v1 Announce Type: cross Abstract: This paper examines several model based approaches
for retrieving surface soil moisture from ALOS-2 PALSAR-2 quad-pol imagery, over a lime stone quarry
in southeastern Finland. The study primarily targets physically interpretable semi-empirical
modeling approaches, with generic ML modeling used as a benchmark. Along with common polarimetric
observables, we propose a generalization of the SAR time series based TU Wien soil moisture index
(SMI) retrievals examined across several representational spaces derived from polarimetric coherency
matrix $[T3]$. This study was conducted over a closed tailing storage facility and a landfill, with
a set of 9 repeat pass PALSAR-2 images. The best semi-empirical configuration combining temporal
context SMI and current observation PolSAR parameters achieved $R^2=0.67$ and RMSE $=5.65$
volumetric \% units. The strongest $SMI_{[T3]}$ approach with sediment-specific calibration,
achieved $R^2=0.66$ and RMSE $=5.67$ vol. \%, which was considerably better than using $SMI_{HH}$ or
$SMI_{VV}$. The proposed approach was sensitive to representations: dB-based projection outperformed
linear or trace-normalized $[T3]$ representation. Factoring in sediment information dramatically
improved retrieval performance compared to using global model fitting. Machine learning results
closely approached but not outperformed semi-empirical model based methodologies. Similarly, they
highlighted the need for sediment-specific modeling as well as the importance of including time-
series/temporal backscatter dynamics during SSM retrieval. Our study demonstrated the utility of
physics based SSM retrieval approaches in the complex multi-sediment mine environment under
relatively scarce reference data conditions.

### C22. Performance Evaluation of A Certain Transceiver Architecture for Multiple-Input Multiple-Output Phase-Modulated Channels

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00356
- Published: 2026-07-02
- Authors: Hengyu Cui, Ru-Han Chen, Zhenyao He, Shijun Zhu, Ruoqi Sun, Yeqin Tai
- Categories: cs.IT, eess.SP, math.IT

Abstract:

arXiv:2607.00356v1 Announce Type: cross Abstract: For multiple-input multiple-output (MIMO) channels
with phase modulation, we recently proposed a method of unitarily transforming the channel matrix
into a certain row-echelon form, by which the original MIMO channel can be converted into a certain
number of scalar sub-channels with two phase inputs, thereby forming an annulus constellation
geometry, and corrupted by both the additive white Gaussian noise and weak self-interference. In
this paper, several bounds are derived to evaluate the fundamental limit of such a specific
transceiver architecture. Two upper bounds are obtained by upper-bounding the capacity of a scalar
channel with an annulus support constraint from the perspective of the convex geometry, while a
lower bound is obtained by the standard entropy power inequality. Numerical results show that the
gaps between these bounds are small at high signal-to-noise ratios for the MIMO phase-modulated
channels over the Rayleigh fading and the single-input multiple-output symbiotic communication
system assisted by a reconfigurable intelligent surface.

### C23. Robust Base Station Placement in Agricultural IoT via Bayesian Optimization

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00549
- Published: 2026-07-02
- Authors: Gourav Prateek Sharma, Durgesh Singh, James Gross
- Categories: cs.NI, eess.SP

Abstract:

arXiv:2607.00549v1 Announce Type: cross Abstract: Precision-agriculture networks based on private 5G
NR should ensure reliable connectivity for IoT sensor nodes throughout the crop growing season, yet
the propagation environment changes dramatically as vegetation grows and matures. We formulate
$K$-base-station~(BS) placement as a \textit{maximin seasonal coverage} problem that maximizes the
worst-case coverage fraction across all crop growth stages. Since each objective evaluation requires
expensive ray-tracing simulations across all stages, we adopt a Gaussian-process Bayesian
optimization~(GPBO) framework that builds a probabilistic surrogate of the robust objective using
ray tracing. On a $1\,\text{km}^2$ multi-crop farm with three distinct crop zones at
$3.5\,\text{GHz}$, the proposed scheme achieves $72.8\%$ worst-case coverage with $K{=}3$ BSs in
fewer than fifty ray-tracing evaluations, outperforming budget-matched state-of-the-art approaches
by at least $4.6\,\text{pp}$ across all four seasonal stages.

### C24. Which Metric Reflects the Spelling Rate Accuracy in Event-Related Potential-Based Brain-Computer Interfaces?

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00794
- Published: 2026-07-02
- Authors: Okba Bekhelifi, Naoual El Djouher Mebtouche
- Categories: cs.LG, eess.SP

Abstract:

arXiv:2607.00794v1 Announce Type: cross Abstract: For predictive models, the often-reported
performance metrics are the loss and accuracy. In synchronous Brain- Computer Interface (BCI)
systems, these metrics are informative for most BCI paradigms; however, for Event-Related Potential
(ERP) applications the spelling rate, which measures the number of characters correctly selected is
more important as it influences the estimation of information transfer rate (ITR) and any related
metric measuring spelling performance. Moreover, ERP-based BCIs hold imbalanced data class
distributions, which require reporting metrics that can handle the imbalance, such as the area under
the receiver operating characteristic curve (ROC AUC). In this work, we study the correlation of the
spelling rate with 13 metrics to identify which among them best reflect user spelling performance
and how they are affected by trial repetition. The Results of two datasets (a private LARESI ERP
dataset and the public OpenBMI ERP dataset) favor the Brier score, Matthews Correlation Coefficient
(MCC), and the metrics that account for class imbalance in binary classification: ROC AUC, area
under the Precision-Recall curve (PR AUC), Average Precision (AP), and partial AUC (pAUC). These
findings encourage researchers and practitioners to report those metrics in ERP-based BCI
experiments.

### C25. Fundamental Limits of Random Downlink Integrated Sensing and Communication over Rician Channels

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.00912
- Published: 2026-07-02
- Authors: Marziyeh Soltani, Mahtab Mirmohseni, Rahim Tafazolli, Mark F. Flanagan
- Categories: cs.IT, eess.SP, math.IT

Abstract:

arXiv:2607.00912v1 Announce Type: cross Abstract: This paper studies the stochastic performance of a
downlink multiple-input multiple-output integrated sensing and communication (ISAC) system over
Rician fading channels. Rician fading is important in line-of-sight (LoS)-dominated deployments,
where a deterministic propagation component can strongly affect sensing and communication
reliability. The base station (BS) simultaneously serves a user and senses a target. The BS-user
channel contains LoS and non-line-of-sight components. The user LoS angle may be fixed or random,
and the target angle may follow an arbitrary distribution potentially correlated with the user
angle. Compared with Rayleigh fading, the deterministic LoS component introduces angle-dependent
terms and leads to generally independent but non-identically distributed random vectors, requiring
new analysis. We analyze two beamforming strategies: subspace joint beamforming (SJB), optimal for
the shared waveform structure, and linear beamforming (LB), a practical alternative using separate
sensing and communication beamformers. For both schemes, we derive communication outage probability
(OP) and sensing OP based on the Cramer--Rao bound (CRB). We also identify special cases with
simpler expressions. For LB, we derive upper and lower bounds on sensing OP and a tractable
approximation. We characterize large-system and high-power scaling laws. LB without dirty paper
coding (DPC) is interference-limited at high power due to radar self-interference. Results show the
Rician K-factor affects communication more strongly than sensing, with non-monotonic behavior across
regimes. LB with DPC achieves the best overall performance in strong LoS environments and is the
only scheme achieving ultra-high communication reliability in Rayleigh fading, while SJB provides a
robust lower-complexity alternative across operating conditions.

### C26. Image-Domain Tilt Constrained Distributed Fusion for Maneuvering UAV Tracking with Multi-Camera Electro-Optical Observations

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.01008
- Published: 2026-07-02
- Authors: Minxing Sun, Yao Mao
- Categories: eess.IV, cs.RO, eess.SP

Abstract:

arXiv:2607.01008v1 Announce Type: cross Abstract: Short-horizon prediction is essential for electro-
optical UAV tracking, especially when the target is small, maneuvering, or intermittently observed.
Image center, line-of-sight, and range measurements provide direct constraints on target position,
but their constraints on acceleration are weak. As a result, prediction can lag during aggressive
maneuvers. This paper proposes an image-domain tilt constrained distributed fusion method for
maneuvering UAV tracking. The method uses the apparent roll and pitch of a rotorcraft target in the
image as low-level maneuver cues. A weak-prior auto-labeling pipeline first generates oriented
bounding box and image-domain tilt labels from synchronized video, gimbal IMU, and UAV IMU data. A
YOLO-OBB detector is then trained to provide online target position and tilt measurements. The
front-end Python implementation is publicly available at github.com/ShineMinxing/PythonYOLO. In the
fusion stage, the UAV state is modeled by position, velocity, and acceleration. Image-domain roll
and pitch are introduced as acceleration-related pseudo-observations. For distributed tracking, one
mobile gimbal camera and two fixed ground cameras are fused asynchronously. Camera attitude error
states are augmented into the filter to absorb extrinsic drift and cross-camera systematic
inconsistency. A Mahalanobis gate with time-since-last-valid covariance widening is used to reject
false detections and handle dropouts. In simulation, adding roll/pitch observations reduces the
prediction RMSE from 1.991 m to 0.821 m and decreases the cumulative prediction error by 60.75\%. In
real distributed experiments, a self-consistency evaluation shows an 18.10\% reduction in cumulative
prediction error. The results show that image-domain tilt can provide useful acceleration
constraints for robust short-horizon UAV prediction.

### C27. Plenoptic imaging of particle interactions in scintillation detectors

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.01123
- Published: 2026-07-02
- Authors: Xiang Dai, Chi-Jui Ho, Kevin Tandi, Chang Lee, Alex Bocchieri, David Parra, Forrest Peterson, Talha Sultan, Felicia Sutanto, Andreas Velten, Jingke Xu, Nicholas Antipa
- Categories: physics.ins-det, eess.SP, physics.optics

Abstract:

arXiv:2607.01123v1 Announce Type: cross Abstract: Accurate 3D localization of radiation interactions
in scintillation detectors is essential for nuclear and particle physics, safeguards, and medical
imaging, but remains difficult in light-starved regimes with limited photon statistics. We present
PRISM, a multifocal plenoptic imaging system designed for millimeter-scale 3D position
reconstruction in a single-volume scintillator. PRISM uses a multifocal microlens array with diverse
focal lengths and high effective numerical aperture to balance photon collection with spatial and
depth encoding. A Cram'er--Rao lower bound analysis shows that the multifocal design improves axial
sensitivity over conventional unifocal plenoptic systems under photon-limited conditions. We build a
prototype system, calibrate its optical response with a tunable light source, and form photon-
limited measurements with $\mathcal{O}(100)$ detected photons. For sparse single-vertex events, we
reconstruct interaction locations using an Alternating Descent Conditional Gradient-inspired
algorithm and demonstrate an average 3D localization error of approximately 1 mm. We also provide an
initial evaluation of double-vertex events, showing that localization improves as the axial
separation between interactions increases. These results demonstrate that multifocal plenoptic
imaging can mitigate the traditional trade-off between light collection and spatial resolution,
providing a photon-efficient approach to 3D reconstruction in scintillation detectors and a
foundation for future multi-scattering event reconstruction.

### C28. A Lightweight Self-Supervised Learning Framework for Multivariate Time Series using Hierarchical-JEPA on ECG Data

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2607.01145
- Published: 2026-07-02
- Authors: Siwon Kim
- Categories: cs.LG, eess.SP

Abstract:

arXiv:2607.01145v1 Announce Type: cross Abstract: Data analysis in the medical domain often
encounters scenarios involving a limited target dataset and a large, unannotated dataset with a
general distribution. Under such circumstances, self-supervised learning (SSL) methods are highly
effective for utilizing large datasets, making them a popular choice for electrocardiogram (ECG)
analysis. This work presents the Event Reconstruction Joint-Embedding Predictive Architecture (ER-
JEPA), a lightweight SSL framework for multivariate time series, whose name and two-fold
hierarchical structure are inspired by the diagnostic approach of cardiologists. At its core, ER-
JEPA features: (1) a two-stage structure that constructs representations for each time interval and
subsequently processes these representations as a univariate time series, (2) the hierarchical
integration of two Joint-Embedding Predictive Architectures (JEPAs), and (3) a Vision Transformer
(ViT) backbone. The structural concatenation of two JEPAs categorizes the model as a Hierarchical
JEPA (H-JEPA), designed to encode multiple levels of abstract representations for enhanced
prediction on complex tasks. This study reports a successful application of H-JEPA to 12-lead ECG
data as a multivariate time series alongside an analysis of the sensitivity of hierarchical
representation during the pretraining stage. Pretrained on approximately 180,000 10-second
recordings, the model achieves state-of-the-art downstream performance on the ST-MEM benchmark, with
rapid computation and minimal resource usage.

### C29. GRN-Transformer: Enhancing Motion Artifact Detection in PICU Photoplethysmogram Signals

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2308.03722
- Published: 2026-07-02
- Authors: Thanh-Dung Le, Clara Macabiau, K\'evin Albert, Philippe Jouvet, Rita Noumeir
- Categories: eess.SP

Abstract:

arXiv:2308.03722v3 Announce Type: replace Abstract: Photoplethysmogram (PPG) signals, optical
measurements of pulsatile blood flow used continuously in intensive care monitoring, are frequently
contaminated by motion, low perfusion, or sensor displacement, producing waveform artifacts that
propagate into downstream estimates such as SpO\textsubscript{2} and trigger spurious clinical
alarms. Automated artifact detection is therefore a prerequisite for reliable bedside decision
support. Transformer classifiers, which use self-attention to weight contributions from every part
of the input pulse, are well suited to learning artifact morphology, but their performance is known
to degrade on the small, imbalanced datasets typical of single-center clinical studies. We propose
the \emph{GRN-Transformer}, which integrates a single Gated Residual Network (GRN) block atop a
standard Transformer encoder stack, serving as a small-data regularizer. On a labeled Pediatric
Intensive Care Unit (PICU) PPG dataset from CHU Sainte-Justine Hospital (CHUSJ), the GRN-Transformer
reaches $98\%$ accuracy, $90\%$ precision, $97\%$ recall, and $93\%$ F1-score using only $5\%$ of
the annotated pulses, substantially improving recall over the baseline Transformer ($+11$ points)
without sacrificing precision. Cross-validated evaluation indicates that clean-data accuracy gains
are modest once fold-to-fold variability is accounted for, but the GRN-Transformer is markedly more
robust to realistic signal degradations (noise, baseline wander, sensor dropout), trains
approximately $2.7\times$ faster than the baseline, and runs at $6.33$~ms p99 latency on a CPU-only
consumer laptop. A retrospective simulation suggests the model could meaningfully reduce clinician
review burden when used as a pre-filter for PPG-driven alarms. These results support the GRN-
Transformer as a deployable artifact-detection component for resource-constrained pediatric clinical
settings.

### C30. Optimization of Beyond Diagonal RIS: A Universal Framework Applicable to Arbitrary Architectures

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2412.15965
- Published: 2026-07-02
- Authors: Zheyu Wu, Bruno Clerckx
- Categories: eess.SP, cs.IT, math.IT, math.OC

Abstract:

arXiv:2412.15965v2 Announce Type: replace Abstract: Reconfigurable intelligent surfaces (RISs) are
envisioned as a promising technology for future wireless communication systems due to their ability
to control the propagation environment in a hardware- and energy-efficient way. Recently, the
concept of RISs has been extended to beyond-diagonal RISs (BD-RISs), which unlock the full potential
of RISs thanks to the presence of tunable interconnections between RIS elements. While various
algorithms have been proposed for BD-RIS optimization, they mainly focus on specific architectures
whose scattering matrices exhibit very special structures. A universal optimization framework that
can accommodate different BD-RIS circuit topologies is still lacking. In this paper, we bridge this
research gap by proposing an architecture-independent framework for BD-RIS optimization, with the
main focus on sum-rate maximization and transmit power minimization in multiuser multi-input single-
output (MU-MISO) systems. Specifically, we first incorporate BD-RIS architectures into the models by
connecting the scattering matrix with the admittance matrix and introducing appropriate constraints
to the admittance matrix. The formulated problems are then solved by our custom-designed partially
proximal alternating direction method of multipliers (pp-ADMM) algorithms. The pp-ADMM algorithms
are computationally efficient, with each subproblem either admitting a closed-form solution or being
easily solvable. Simulation results demonstrate that the proposed approaches achieve a better trade-
off between performance and computational efficiency compared to existing methods.

### C31. Energy-Efficient Real-Time 4-Stage Sleep Classification at 10-Second Resolution

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2508.11664
- Published: 2026-07-02
- Authors: Zahra Mohammadi, Parnian Fazel, Siamak Mohammadi
- Categories: eess.SP, cs.LG

Abstract:

arXiv:2508.11664v2 Announce Type: replace Abstract: Sleep stage classification is critical for
diagnosing and managing disorders like sleep apnea and insomnia. However, conventional methods like
polysomnography are costly and impractical for long-term, home-based monitoring. This study presents
an energy-efficient approach for detecting four sleep stages (wake, rapid eye movement (REM), light
sleep, deep sleep) using a single-lead electrocardiogram (ECG) signal. We evaluate various machine
learning and deep learning models, introducing two windowing strategies: (1) a 5-minute window with
30-second steps for machine learning and (2) a 30-second window with 10-second steps for deep
learning, enabling 10-second temporal resolution for real-time predictions. While deep learning
models like MobileNet-v1 achieve high accuracy (92%) and F1-score (91%), their energy demands make
them unsuitable for wearables. To address this, we design SleepLiteCNN, optimized for ECG-based
sleep staging, achieving 89\% accuracy and 89% F1-score while minimizing energy use. Applying 8-bit
quantization further reduces energy consumption to 5.48 microJ per inference, with 90% accuracy and
F1-score. Additionally, field-programmable gate array (FPGA) deployment shows significant reductions
in resource usage. This approach provides a practical, energy-efficient solution for continuous ECG-
based sleep monitoring in resource-constrained wearable devices.

### C32. CWT-Enhanced Vibration Sensing With Time-Frequency Region Localization Using YOLO

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2509.03070
- Published: 2026-07-02
- Authors: Po-Heng Chou, Wei-Lung Mao, Ru-Ping Lin, Jen-Yu Chiu, Chun-Yu Yeh
- Categories: eess.SP, cs.AI, cs.CV, cs.LG, eess.IV

Abstract:

arXiv:2509.03070v5 Announce Type: replace Abstract: This letter presents a CWT-enhanced vibration
sensing framework for bearing fault monitoring through localized time-frequency region detection on
continuous wavelet transform (CWT) spectrograms. Vibration signals are transformed into CWT
spectrograms to improve the observability of weak and non-stationary fault signatures, and YOLOv9,
YOLOv10, and YOLOv11 are employed to detect and identify localized fault-related energy regions in
the time-frequency domain. Experiments on the CWRU, PU, and IMS datasets show that the proposed
framework improves the detectability and robustness of fault-related sensing patterns compared with
conventional time-series models, modern vision backbones, and short-time Fourier transform
(STFT)-based representations, achieving mean average precision (mAP) values up to 99.4%, 97.8%, and
99.5%, respectively. In addition, the localized region detection framework provides a more
interpretable relationship between time-frequency energy distributions and characteristic bearing
fault frequencies. These results demonstrate an effective and generalizable approach for
interpretable vibration sensing in noisy industrial environments.

### C33. On the Performance of THz Wireless Systems over $\alpha$-$\mathcal{F}$ Channels with Beam Misalignment, Mobility and Hardware Impairments

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2509.19235
- Published: 2026-07-02
- Authors: Wamberto J. L. Queiroz, Higo T. P. Silva, Hugerles S. Silva, Alexandros-Apostolos A. Boulogeorgos
- Categories: eess.SP, math.ST, stat.TH

Abstract:

arXiv:2509.19235v2 Announce Type: replace Abstract: This paper investigates the performance of
terahertz (THz) wireless systems over the $\alpha$-$\mathcal{F}$ fading channels with beam
misalignment, mobility and hardware impairments. New expressions are derived for the probability
density, cumulative distribution, and higher-order moments of the instantaneous signal-to-noise
ratio (SNR). Building upon the aforementioned expressions, we extract novel formulas for the outage
probability (OP), average symbol error probability, and average channel capacity. Asymptotic
expressions are also derived, providing useful insights into system performance in the high-SNR
regime. Furthermore, an upper bound on the capacity metric is obtained. Monte Carlo simulation
results are presented to validate the developed analytical framework.

### C34. DL-Based Beam Management for mmWave Vehicular Networks Exploring Temporal Correlation

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2511.02260
- Published: 2026-07-02
- Authors: Ailton Oliveira, Amir Khatibi, Daniel Suzuki, Ilan Correa, Jos\'e Rezende, Aldebaro Klautau
- Categories: eess.SP

Abstract:

arXiv:2511.02260v2 Announce Type: replace Abstract: Millimeter wave communications are essential for
modern wireless networks. It supports high data rates but suffers from severe path loss, which
requires precise beam alignment to maintain reliable links. This beam management is particularly
challenging in highly dynamic scenarios such as vehicle-to-infrastructure, and several methods have
been presented. In this work, we propose a deep learning-based beam tracking framework that combines
a position-aware beam pre-selection strategy with sequential prediction using recurrent neural
networks. The proposed architecture can support deep learning models trained for both classification
and regression. In contrast to many existing studies that evaluate beam tracking under predominantly
line-of-sight (LOS) conditions, our work explicitly includes highly challenging non-LOS scenarios -
with up to 50% non-LOS incidence in certain datasets - to rigorously assess model robustness.
Experimental results demonstrate that our approach maintains high top-K accuracy, even under adverse
conditions, while reducing the beam measurement overhead by up to 50%.

### C35. Deep Learning-Driven Black-Box Doherty Power Amplifier with Pixelated Output Combiner and Extended Efficiency Range

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2603.16565
- Published: 2026-07-02
- Authors: Han Zhou, Haojie Chang, David Widen
- Categories: eess.SP, cs.AI, cs.AR, cs.SY, eess.SY

Abstract:

arXiv:2603.16565v2 Announce Type: replace Abstract: This article presents a deep learning-driven
inverse design methodology for Doherty power amplifiers (PA) with multi-port pixelated output
combiner networks. A deep convolutional neural network (CNN) is developed and trained as an
electromagnetic (EM) surrogate model to accurately and rapidly predict the S-parameters of pixelated
passive networks. By leveraging the CNN-based surrogate model within a blackbox Doherty framework
and a genetic algorithm (GA)-based optimizer, we effectively synthesize complex Doherty combiners
that enable an extended back-off efficiency range using fully symmetrical devices. As a proof of
concept, we designed and fabricated two Doherty PA prototypes incorporating three-port pixelated
combiners, implemented with GaN HEMT transistors. In measurements, both prototypes demonstrate a
maximum drain efficiency exceeding 74% and deliver an output power surpassing 44.1 dBm at 2.75 GHz.
Furthermore, a measured drain efficiency above 52% is maintained at the 9-dB back-off power level
for both prototypes at the same frequency. To evaluate linearity and efficiency under realistic
signal conditions, both prototypes are tested using a 20-MHz 5G new radio (NR)-like waveform
exhibiting a peak-to-average power ratio (PAPR) of 9.0 dB. After applying digital predistortion
(DPD), each design achieves an average power added efficiency (PAE) above 51%, while maintaining an
adjacent channel leakage ratio (ACLR) better than -60.8 dBc.

### C36. Downlink Performance Analysis of Pinching Antenna Systems: WDMA or NOMA?

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2605.15129
- Published: 2026-07-02
- Authors: Han Zhang, Bingxin Zhang, Yizhe Zhao, Kun Yang
- Categories: eess.SP

Abstract:

arXiv:2605.15129v3 Announce Type: replace Abstract: This paper presents an analytical framework for
downlink pinching antenna systems (PASS) employing waveguide division multiple access (WDMA) and
non-orthogonal multiple access (NOMA). A unified channel model is developed to capture antenna
deployment, user spatial distribution, and path loss. Closed-form and single-integral expressions
for the outage probability and average achievable rate are derived and validated via Monte Carlo
simulations. The results show that NOMA achieves higher spectral efficiency at high transmit signal-
to-noise ratio (SNR) due to successive interference cancellation (SIC), whereas WDMA offers more
reliable performance at low to moderate SNR but suffers from an outage floor and rate saturation at
high SNR. Moreover, WDMA performance is more sensitive to the user spatial distribution due to the
spatially dependent inter-waveguide interference. These findings provide design insights for access-
scheme selection and antenna placement in PASS.

### C37. A Computationally Efficient Reciprocal Effective Roughness Model for Diffuse Scattering

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2605.17988
- Published: 2026-07-02
- Authors: Giacomo Melloni, Enrico M. Vitucci, Vittorio Degli Esposti, Samuel Berweger, Jack Chuang, Camillo Gentile, Nada Golmie
- Categories: eess.SP, physics.optics

Abstract:

arXiv:2605.17988v2 Announce Type: replace Abstract: Ray-tracing (RT) has become central to site-
specific electromagnetic propagation modeling in dynamic complex environments. Yet its computational
burden grows sharply as high-fidelity digital twins of these environments scale to millions of
facets whose material parameters must be continuously updated as the environment changes. The
challenge is amplified at mmWave and sub-THz frequencies, where surface roughness becomes comparable
to the wavelength and so diffuse scattering can account for up to 40% of the received power, making
accurate yet tractable models essential. The popular Effective Roughness (ER) approach offers
physical consistency but become increasingly costly when highly directive lobes are required or when
parameters must be iteratively tuned. This communication introduces a directive, reciprocal diffuse
scattering model that preserves the structure of the ER while enabling an order-of-magnitude
reduction in computational cost. Validation across eight materials shows no loss in accuracy - and a
slight improvement - demonstrating a scalable and physically meaningful solution for RT in scenarios
where diffuse scattering is non-negligible.

### C38. Nuisance parameters and elliptically symmetric distributions: a geometric approach to parametric and semiparametric efficiency

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2506.23213
- Published: 2026-07-02
- Authors: Stefano Fortunati, Jean-Pierre Delmas, Esa Ollila
- Categories: math.ST, eess.SP, stat.TH

Abstract:

arXiv:2506.23213v5 Announce Type: replace-cross Abstract: Elliptically symmetric distributions are a
classic example of a semiparametric model where the location vector and the scatter matrix (or a
parameterization of them) are the two finite-dimensional parameters of interest, while the density
generator represents an \textit{infinite-dimensional nuisance} term. This basic representation of
the elliptic model can be made more accurate, rich, and flexible by considering additional
\textit{finite-dimensional nuisance} parameters. Our aim is therefore to investigate the deep and
counter-intuitive links between statistical efficiency in estimating the parameters of interest in
the presence of both finite and infinite-dimensional nuisance parameters. Previous seminal works
have addressed this problem by leveraging a general result: if the statistical model has a specific
group invariance, then the projection operator onto the semiparametric nuisance tangent space can be
asymptotically expressed as a conditional expectation with respect to the maximal invariant
sub-$\sigma$ algebra. In this article, we show that, for the statistical model of elliptical
distributions, the projection operator can be explicitly computed without relying on the above-
mentioned asymptotic approximation. This allows us to obtain original results also for the case in
which the location vector and the scatter matrix are parameterized by a finite-dimensional vector
that can be partitioned in two sub-vectors: one containing the parameters of interest and the other
containing the nuisance parameters. As an example, we illustrate how the obtained results can be
applied to the well-known \virg{low-rank} parameterization. Furthermore, while the theoretical
analysis will be developed for Real Elliptically Symmetric (RES) distributions, we show how to
extend our results to the case of Circular and Non-Circular Complex Elliptically Symmetric (C-CES
and NC-CES) distributions.

### C39. Timely Information for Strategic Persuasion

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2512.04679
- Published: 2026-07-02
- Authors: Ahmet Bugra Gundogan, Melih Bastopcu
- Categories: cs.IT, cs.GT, cs.NI, cs.SY, eess.SP, eess.SY, math.IT

Abstract:

arXiv:2512.04679v2 Announce Type: replace-cross Abstract: This work investigates a dynamic variant
of Bayesian persuasion, in which a strategic sender seeks to influence a receiver's belief over time
through controlling the timing of the information disclosure, under resource constraints. We
consider a binary information source (i.e., taking values 0 or 1), where the source's state evolve
according to a continuous-time Markov chain (CTMC). In this setting, the receiver aims to estimate
the source's state as accurately as possible. In contrast, the sender seeks to persuade the receiver
to estimate the state to be 1, regardless of whether this estimate reflects the true state. This
misalignment between their objectives naturally leads to a Stackelberg game formulation where the
sender, acting as the leader, chooses an information-revelation policy, and the receiver, as the
follower, decides whether to follow the sender's messages. As a result, the sender's objective is to
maximize the long-term average time that the receiver's estimate equals 1, subject to a total
sampling constraint and a constraint for the receiver to follow the sender's messages called
incentive compatibility (IC) constraint. We first consider the single-source problem and show that
the sender's optimal policy is to allocate a minimal sampling rate to the undesired state 0 (just
enough to satisfy the IC constraint) and assign the remaining sampling rate to the desired state 1.
Next, we extend the analysis to the multi-source case, where each source has a different minimal
sampling rate. Our results show that the sender can leverage the timeliness of the revealed
information to influence the receiver, thereby achieving a higher utility.

### C40. Instantaneous Frequency in Power Systems using the Teager-Kaiser Energy Operator

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2601.15099
- Published: 2026-07-02
- Authors: A. Vaca, J. Gutierrez Florensa, F. Milano
- Categories: eess.SY, cs.SY, eess.SP

Abstract:

arXiv:2601.15099v2 Announce Type: replace-cross Abstract: This letter develops an instantaneous-
frequency (IF) local estimator calculated with the complex Teager-Kaiser energy operator (CTKEO) and
the dynamic-signal identity. The contribution is a novel CTKEO-based IF expression that makes the
envelope-curvature terms explicit, thus correcting the bias that affects conventional estimators
used in power systems. The estimator aligns with complex-frequency (CF) kinematics and admits a
geometric interpretation (curvature) without phase unwrapping. This yields an accurate local
frequency estimate in operating conditions where magnitude variations contribute non-negligibly to
the signal dynamics. Tests on field measurements illustrate the practical behavior of the proposed
approach and its consistency with a geometric-frequency benchmark.

### C41. Dependence on Early and Late Reverberation of Single-Channel Speaker Distance Estimation

- Source: arXiv Electrical Engineering and Systems Science - Signal Processing
- Link: https://arxiv.org/abs/2605.07694
- Published: 2026-07-02
- Authors: Michael Neri, Archontis Politis, Tuomas Virtanen
- Categories: eess.AS, cs.AI, cs.SD, eess.SP

Abstract:

arXiv:2605.07694v2 Announce Type: replace-cross Abstract: Single-channel speaker distance estimation
has recently achieved centimeter-level accuracy in simulated environments, yet it remains unclear
which components of the room impulse response (RIR) the model exploits and how performance depends
on the recording conditions. In this work, we decompose simulated RIRs into four variants (full,
direct-only, no-late, and no-early) using the mixing time estimated from the echo density function
as the boundary between early reflections and late reverberation. We define four calibration
scenarios, from fully calibrated (synchronised capture, known source level) to fully uncalibrated
(arbitrary onset, unknown level), and evaluate all combinations on a matched dataset. Results show
that without time calibration, mean absolute error (MAE) increases to $1.29$ m and the model
extracts reverberation-based cues, with early reflections emerging as the most informative
component. Further analysis against DRR, $C_{50}$, and $T_{60}$ confirms that estimation accuracy
improves with stronger early energy and degrades in highly reverberant environments. When time
calibration is available, the model achieves a MAE of $0.14$ m by extracting the propagation delay
alone, regardless of the RIR content.

### C42. Active Sensing for RIS-Aided Tracking and Power Control: A Hybrid Neuroevolution and Supervised Learning Approach

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00056
- Published: 2026-07-02
- Authors: George Stamatelis, Hui Chen, Henk Henk Wymeersch, George C. Alexandropoulos
- Categories: cs.IT, cs.AI, cs.MA, cs.NI, math.IT

Abstract:

arXiv:2607.00056v2 Announce Type: new Abstract: This paper studies energy efficient tracking of
power-limited mobile users with the assistance of a Reconfigurable Intelligent Surface (RIS). Since
localization pilot transmissions dominate the energy budget of power-constrained devices, we
introduce a low-overhead feedback link from the Base Station (BS) to the user to enable dynamic
uplink power control. To navigate the discrete and decentralized nature of this active sensing
problem, we propose a novel Dual-Agent (DA) deep learning framework that jointly optimizes the
discrete RIS phase profiles and the UE's transmit power in real time. Specifically, our approach
employs a hybrid training methodology integrating the neuroevolution paradigm with supervised
learning, effectively overcoming the non-differentiability of discrete phase responses from the RIS
unit elements and the strict information bottleneck of single-bit feedback messages for pilot power
control. The proposed DA active sensing framework can be applied with both single- and multi-antenna
BSs, the latter with only minor modifications in the structure of one NN: an additional output
branch with appropriate structure is included for the latter case to select a valid digital combiner
from a finite set. Extensive numerical simulations demonstrate that the proposed scheme achieves
highly accurate and robust tracking across diverse target motion models, outperforming extended
Kalman and particle filters, as well as, machine learning-based trackers. Furthermore, in static
localization, it is shown to significantly outperform traditional fingerprinting schemes, deep
reinforcement learning baselines, and standard backpropagation-based estimators.

### C43. Guesswork Under Linear Constraints: Exact Exponent for Coset Decoding

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00205
- Published: 2026-07-02
- Authors: Hassan Tavakoli
- Categories: cs.IT, cs.GT, math.CO, math.IT, math.PR

Abstract:

arXiv:2607.00205v1 Announce Type: new Abstract: We establish the exact exponential growth rate of
the $\rho$-th moment of the constrained guesswork $G_{\mathrm{coset}}$ -- the rank of the true noise
vector within its syndrome coset of a random binary linear code under i.i.d.\ Bernoulli$(p)$ noise:
\( \lim_{n\to\infty} \frac{1}{n}\log_2\Eb\!\left[G_{\mathrm{coset}}^{\rho}\right] =
\rho\,h_{\frac{1}{1+\rho}}(p)\;+\;\rho(R-1), \, \rho>0, \) where $h_\alpha(p)$ is the binary
R\'{e}nyi entropy and $R=k/n$ is the code rate. The exponent shifts down by exactly $\rho(1-R)$
relative to the unconstrained Ar{\i}kan--Merhav exponent, with each of the $n(1-R)$ parity checks
contributing equally. Finite-length simulations confirm convergence from below. We further
establish: (i)~a transfer theorem expressing the partition-function exponent in terms of an
arbitrary weight-enumerator growth rate $g(\delta)$; (ii)~the exact exponent for $L_n$-list
(``$k$-th'') constrained guesswork; and (iii)~a sharp second-order refinement of order $\rho\log_2
n$. Beyond the binary i.i.d.\ setting, we prove a universality theorem: for any code ensemble
$\mathcal{E}$ whose weight enumerator concentrates at rate $g_{\mathcal{E}}(\delta)$, the guesswork
exponent equals $(1+\rho)\psi_{1/(1+\rho)}(g_{\mathcal{E}})-\rho\,\psi_1(g_{\mathcal{E}})$, where
$\psi_\alpha(g)=\sup_\delta[g(\delta)+\alpha\ell(\delta)]$. As concrete applications, we instantiate
this theorem for the $q$-ary extension,
$\Lambda_q(\rho)=\rho\,h^{(q)}_{1/(1+\rho)}(P)+\rho(R-1)\log_2 q$, and for Gallager's regular LDPC
ensemble, obtaining a closed-form guesswork exponent via an exact finite-length identity for the
ensemble-average weight enumerator.

### C44. SLM, LLM or Agentic AI? Toward Intelligent UAV-Enabled WPT Systems in Low-Altitude Economy Networks

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00255
- Published: 2026-07-02
- Authors: Feibo Jiang, Li Dong, Lei Mao, Kezhi Wang, Xianbin Wang, Abbas Jamalipour
- Categories: cs.IT, math.IT

Abstract:

arXiv:2607.00255v1 Announce Type: new Abstract: Unmanned Aerial Vehicles (UAVs) have become key
enabling platforms for low-altitude economic networks, yet achieving efficient and adaptive
optimization under resource-constrained and dynamic environments remains challenging. This paper
investigates language models for UAV-enabled Wireless Power Transfer (WPT) systems. First, a
lightweight Small Language Model (SLM)-based solution is developed using a pre-trained BERT
backbone, enhanced UAV embeddings and contextual features, a geometry-aware path decoder, and
ensemble inference to achieve low complexity, low latency, and high energy efficiency. Second, an
Agentic AI-based framework is designed to exploit the reasoning and interactive capabilities of
Large Language Models (LLMs). It integrates four collaborative agents-Initializer, Actor, Critic,
and Reflector-to form a closed loop of generation, optimization, evaluation, and reflection for
iterative UAV path and energy optimization. Finally, simulations compare the SLM-, LLM-, and Agentic
AI-based approaches.

### C45. Recovery of Planted Subgraphs

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00897
- Published: 2026-07-02
- Authors: Wasim Huleihel
- Categories: cs.IT, math.IT, math.PR, math.ST, stat.TH

Abstract:

arXiv:2607.00897v1 Announce Type: new Abstract: Understanding the fundamental limits of recovering
planted subgraphs in random graphs is a central challenge in high-dimensional statistics and
theoretical computer science. While existing work has largely focused on special subgraph families
such as cliques, bicliques, or dense blocks, the exact recovery of a general planted subgraph in
Erd\H{o}s--R\'enyi random graphs remains poorly understood. In this paper, we study the exact
recovery of an arbitrary planted subgraph $\Gamma = \Gamma_n$ embedded in a dense Erd\H{o}s--R\'enyi
random graph $\mathcal{G}(n,q_n)$, where edges within $\Gamma$ are present independently with
probability $p_n > q_n$. Our main results identify sharp conditions under which exact recovery is
possible with high probability, and we establish matching lower bounds showing the necessity of
these conditions. The resulting statistical threshold is characterized by a new graph-theoretic
quantity, which we term the \emph{minimal maximum subgraph density}. This quantity is defined as the
maximum subgraph density of the smallest induced balanced subgraph of $\Gamma$. We then turn to the
problem of recovery under polynomial-time constraints. We propose a computationally efficient
recovery algorithm that applies to arbitrary planted subgraphs and analyze its performance in terms
of certain spectral properties of the adjacency matrix. In addition, we derive computational lower
bounds for recovery using the low-degree polynomial framework, establishing regimes where recovery
is statistically possible but computationally hard. Finally, we consider several extensions of our
setting, including recovery in semi-random models and weaker notions of recovery.

### C46. DRL-Based Joint Beamforming and Surface Shape Optimization for Flexible Intelligent Metasurface-Aided ISAC Systems

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00951
- Published: 2026-07-02
- Authors: Maoyuan Wang, Qian Zhang, Jiancheng An, Xuejun Cheng, Zheng Dong, Deqiang Wang
- Categories: cs.IT, math.IT

Abstract:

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

### C47. QuaMoE-DRF: Proactive Beam and Rate Adaptation via Multimodal Dynamic Radio Map Forecasting in ISAC Networks

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00974
- Published: 2026-07-02
- Authors: Zhihan Zeng, Kaihe Wang, Zhongpei Zhang, Chongwen Huang
- Categories: cs.IT, cs.CV, math.IT

Abstract:

arXiv:2607.00974v1 Announce Type: new Abstract: Static radio maps provide location-dependent
propagation priors, but they cannot capture short-term blockage caused by moving objects. Direct
sensing-assisted beam prediction is also limited because a beam index discards SINR margins, MCS
thresholds, BS alternatives, and communication-equivalent neighboring beams. This paper proposes
QuaMoE-DRF, a quality-aware multimodal dynamic radio map forecasting framework for proactive beam
and rate adaptation in ISAC networks. Its core representation is a future beam-SINR field. We show
that the full multi-BS beam-SINR field is sufficient for finite-codebook threshold-rate BS, beam,
MCS, goodput, and outage decisions. For tractability, the implemented model learns a compact
reference-BS local field, complemented by BS-level supervision, joint BS--beam supervision, and
latent network context; we also clarify that this compact projection alone is not sufficient for BS
association. QuaMoE-DRF fuses static geometry, event-like motion observations, structured sensing
states, and wireless history through a quality-aware mixture-of-experts module motivated by inverse-
variance fusion under heteroscedastic modality errors. It jointly predicts communication-oriented
map channels and proactive BS, beam, and MCS decisions. On a dynamic multi-BS and multi-UE urban
benchmark, QuaMoE-DRF achieves 402.5 Mbps effective rate, 0.0417 outage probability, and 0.1836 map
RMSE, improving the effective rate by 5.67% and reducing outage by 8.35% over the strongest
completed effective-rate baseline. The current validation uses labels from a compact blockage/path-
loss simulator, with ray tracing used only for calibration and sanity checking.

### C48. Sample Complexities of Estimating Gumbel--Max Watermark Proportions with and without Reduction to Pivotal Statistics

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00224
- Published: 2026-07-02
- Authors: Shuwen Chai, Qiaosen Wang
- Categories: math.ST, cs.IT, cs.LG, math.IT, stat.ML, stat.TH

Abstract:

arXiv:2607.00224v2 Announce Type: cross Abstract: Watermarking promises statistical traceability of
large language model (LLM) uses, but real documents rarely arrive as purely human-written or purely
LLM-generated. This motivates a quantitative question beyond detection: what proportion of a
document is generated from a pre-specified watermarked LLM? We study this watermark proportion
estimation problem under the Gumbel--max watermarking mechanism, treating the next-token prediction
distributions as unknown and arbitrary nuisance parameters subject to a non-degeneracy condition. We
compare two observation regimes: in the full observation regime, the estimator observes the
pseudorandom vector and the selected token at each position; in the more prevalent setting of
pivotal reduction, it observes only a scalar pivot, which follows a one-dimensional Uniform--Beta
mixture distribution. Under pivotal reduction, we develop a Laguerre-polynomial estimator and
establish a matching information-theoretic lower bound for the sample complexity. For full
observation, we introduce an event-counting estimator and show a matching lower bound, yielding a
substantially smaller sample complexity. As our results imply, although reducing to pivotal
statistics is an elegant and prevalent choice, it is not always sample-efficient for estimating the
proportion of watermarks.

### C49. From Signals to Structure: How Memory Architecture Drives Language Emergence in LLM Agents

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00233
- Published: 2026-07-02
- Authors: Yashar Talebirad, Eden Redman, Ali Parsaee, Osmar R. Zaiane
- Categories: cs.AI, cs.CL, cs.IT, cs.MA, math.IT

Abstract:

arXiv:2607.00233v1 Announce Type: cross Abstract: How do two agents invent a shared language from
scratch? In a Lewis signaling game, a sender and receiver must coordinate on a code using only their
interaction history. We study five memory architectures across varying channel configurations with
LLM agents and find that memory architecture matters more than channel capacity. Agents with a
persistent private notebook benefit from surplus channel capacity and avoid the high-capacity
collapse seen in stateless agents, achieving the most reliable coordination ($0.867 \pm 0.023$ at
capacity = 25). Stateless agents peak at moderate capacity and then degrade as the vocabulary grows
beyond what a rolling context window can track The notebook externalizes learned conventions,
freeing agents from having to re-derive codes each round. An information bottleneck-inspired
argument predicts an optimal capacity equal to the number of objects. Instead, the bottleneck
(capacity = 8) proves to be a fragility point, and surplus capacity is generally better. We show
that channel capacity alone cannot predict coordination; memory architecture determines whether
agents turn interaction history into stable conventions, and both dimensions are needed to
understand how signals become language.

### C50. Hierarchical Variational Kalman Filtering

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.00877
- Published: 2026-07-02
- Authors: Shilei Li, Dawei Shi, Wei Zheng, Ling Shi
- Categories: stat.ML, cs.IT, math.IT

Abstract:

arXiv:2607.00877v1 Announce Type: cross Abstract: Traditional variational Kalman filtering with
unknown noise statistics suffers from inconsistent process covariance estimation and slow
convergence speed, limiting its practical utility. To address these issues, we introduce a surrogate
variable representing the process-noise-free state, which enables explicit modeling and inference of
process noise statistics. In addition, we reformulate the conventional coordinate ascent variation
inference (CAVI) as a marginalized maximum a posteriori problem, followed by a single-step
hyperparameter fitting. This reformulation obviates the need for multiple inner iterations inherent
to CAVI and decouples the design of the covariance tracking filters. Consequently, this architecture
permits the deployment of higher-order filters for covariance tracking and enables sliding-window
hyperparameter estimation. Notably, when this window encompasses all historical data, the covariance
tracking estimator intrinsically operates as a zero-phase filter. Numerical simulations validate the
theoretical framework, demonstrating the enhanced convergence speed and superior estimation accuracy
compared with existing methods.

### C51. Function-Counting Theory for Low-Dimensional Data Structures

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.01010
- Published: 2026-07-02
- Authors: Konstantin H\"aberle, Helmut B\"olcskei
- Categories: stat.ML, cs.IT, cs.LG, math.CA, math.CO, math.IT

Abstract:

arXiv:2607.01010v1 Announce Type: cross Abstract: The success of deep learning models in
classification and regression is widely attributed to the low-dimensional structure that real-world
data tend to exhibit, despite their high-dimensional representation. This work attempts to provide a
mathematical framework for binary classification on low-dimensional data, building on Cover's (1965)
function-counting theory. With our framework, we aim to address the question of how the low-
dimensional structure of the data affects the classification capabilities of learning models.
Cover's theory relies on a general position assumption that blinds it to the underlying data
structure. We refine this assumption to account for the low-dimensionality of the data and derive
dichotomy counts that reflect the data structure. We further extend Cover's separation capacity and
problem of generalization to the low-dimensional setting, enabling the impact of the underlying data
structure on both to be analyzed.

### C52. Balancing Expressivity and Learnability in Quantum Kernel Bandit Optimization

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.01080
- Published: 2026-07-02
- Authors: Yuqi Huang, Vincent Y. F. Tan, Sharu Theresa Jose
- Categories: cs.LG, cs.IT, math.IT

Abstract:

arXiv:2607.01080v1 Announce Type: cross Abstract: We investigate Gaussian process (GP) bandit
optimization with quantum kernels, assuming the mean reward function lies in the reproducing kernel
Hilbert space (RKHS) induced by the quantum kernel. This setting is motivated by NISQ-era tasks such
as quantum control, state preparation and variational quantum algorithms. While quantum kernels can
offer a `quantum advantage' via domain-specific inductive biases, na\"{i}vely using full, high-
dimensional kernels increases model complexity and information gain, leading to higher cumulative
regret and poor learnability. To address this, we propose projected quantum kernels and classical
kernel approximation techniques that reduce feature dimensionality while preserving key quantum
properties. Using these approximate kernels, we develop misspecified GP bandit algorithms and derive
regret bounds that characterize the trade-off between approximation error and information gain. The
regret bounds provide principled guidance for selecting the optimal model complexity. Empirically,
our methods outperform full quantum kernels in sample efficiency, while substantially reducing
computational overhead, enabling scalable GP optimization for quantum-native applications.

### C53. All-out Attack: Optimal Block Withholding Under Pay-Per-Share Scheme

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2607.01209
- Published: 2026-07-02
- Authors: Mustafa Doger, Sennur Ulukus
- Categories: cs.CR, cs.DC, cs.IT, math.IT, math.PR

Abstract:

arXiv:2607.01209v1 Announce Type: cross Abstract: Classical Block Withholding (BWH) attacks have
been extensively studied in block-dependent reward schemes, where pool members are compensated upon
a block discovery within the pool. However, most contemporary mining pools operate under share-based
scheme wherein participants are paid immediately upon submission of valid shares. In this paper, we
analyze BWH under Pay-Per-Share (PPS) and Full-PPS (FPPS) schemes for Nakamoto-style blockchains and
prove that these mechanisms are not incentive compatible -- contrary to claims in prior literature.
Under PPS/FPPS, the optimal strategy for a BWH attacker is the All-out Attack (AoA): the adversary
allocates its entire hashpower toward the victim pool, submitting only partial Proof-of-Work shares
(pPoW) while withholding all valid blocks, i.e., full Proof-of-Work (fPoW). Under AoA, prior to the
first difficulty adjustment, the adversary incurs negligible loss due to the withheld fPoWs. After
the first difficulty adjustment, which reduces block difficulty, the adversary generates more pPoWs
per unit time, achieving a relative gain of $\frac{\alpha}{1-\alpha}$ compared to pre-adjustment
rates, where $\alpha$ is the fraction of adversarial hashpower. Moreover, per unit time and per unit
hashpower, all honest miners benefit at the same rate as the adversary. In contrast, the victim pool
operator incurs losses: it pays the attacker out-of-pocket for pPoW submissions but receives no fPoW
compensation in return. Finally, advanced variants of BWH, such as Fork After Withholding (FAW), do
not yield additional profit to the attacker.

### C54. Physical-Layer Security of Pinching-Antenna Systems

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2503.18322
- Published: 2026-07-02
- Authors: Osamah S. Badarneh, Hugerles S. Silva, Meysam Ghanbari, Yazan H. Al-Badarneh, Tamer M. Khattab, Mazen O. Hasnaa, Khalid A. Qaraqe
- Categories: cs.IT, math.IT

Abstract:

arXiv:2503.18322v2 Announce Type: replace Abstract: In this paper, we investigate the performance of
physical-layer security of a pinching-antenna system on a lossless dielectric waveguide. In
particular, the system uses a single pinching-antenna to convey confidential information from a base
station to a legitimate destination equipped with a single antenna, while an eavesdropper, also
equipped with a single antenna, attempts to decode the transmitted information. As such, the
performance of the pinching-antenna system is evaluated in terms of average secrecy capacity,
strictly positive secrecy capacity, and secrecy outage probability. To this end, accurate
mathematical expressions for the aforementioned performance metrics are provided. To validate the
analysis, the analytical results are numerically evaluated and further validated through Monte-Carlo
simulations. The results demonstrate that secrecy capacity between the base station and the
legitimate destination improves when the height of the pinching-antenna placed closer to the
destination. Additionally, the performance can be improved when the eavesdropper's location over a
rectangular area increases.

### C55. Function-Correcting Codes for Insertion-Deletion Channel

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2512.07243
- Published: 2026-07-02
- Authors: Anamika Singh, Abhay Kumar Singh
- Categories: cs.IT, math.IT

Abstract:

arXiv:2512.07243v3 Announce Type: replace Abstract: In coding theory, handling errors that occur
when symbols are inserted or deleted from a transmitted message is a long-standing challenge.
Optimising redundancy for insertion and deletion channels remains a key open problem with
significant importance for applications in DNA data storage and document exchange. Recently, a
coding framework known as function-correcting codes has been proposed to address the challenge of
minimising redundancy while preserving specific functions of the message. This framework has gained
attention due to its potential applications in machine learning systems and long-term archival data
storage. Motivated by the problem of redundancy optimisation for insertion and deletion channels, we
propose a new framework called function-correcting codes for insdel channels. In this paper, we
introduce the notions of function-correcting insertion codes, function-correcting deletion codes,
and function-correcting insdel codes, and we show that these three formulations are equivalent. We
then define insdel distance matrices and irregular insdel-distance codes, and derive lower and upper
bounds on the optimal redundancy achievable by function-correcting codes for insdel channels. In
addition, we establish Gilbert-Varshamov and Plotkin-like bounds on the length of irregular insdel-
distance codes. Using the relation between optimal redundancy and the length of such codes, we
obtain a simplified lower bound on optimal redundancy. Finally, we derive bounds on the optimal
redundancy of function-correcting insdel codes for several classes of functions, including locally
bounded functions, VT syndrome functions, the number-of-runs function, and the maximum-run-length
function.

### C56. Double-Cover-Based Analysis of the Bethe Permanent of Block-Structured Positive Matrices

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2601.17508
- Published: 2026-07-02
- Authors: Binghong Wu, Pascal O. Vontobel
- Categories: cs.IT, math.CO, math.IT

Abstract:

arXiv:2601.17508v3 Announce Type: replace Abstract: We consider the permanent of a square matrix
with non-negative entries. A tractable approximation is given by the so-called Bethe permanent that
can be efficiently computed by running the sum-product algorithm on a suitable factor graph. While
the ratio of the permanent of a matrix to its Bethe permanent is, in the worst case, upper and lower
bounded by expressions that are exponentially far apart in the matrix size, in practice it is
observed for many ensembles of matrices of interest that this ratio is strongly concentrated around
some value that depends only on the matrix size. In this paper, for an ensemble of block-structured
matrices where entries in a block take the same value, we numerically study the ratio of the
permanent of a matrix to its Bethe permanent. It is observed that also for this ensemble the ratio
is strongly concentrated around some value depending only on a few key parameters of the ensemble.
We use graph-cover-based approaches to explain the reasons for this behavior and to quantify the
observed value.

### C57. Spectral Conditions for the Ingleton Inequality

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2602.16536
- Published: 2026-07-02
- Authors: Rostislav Matveev, Andrei Romashchenko
- Categories: cs.IT, math.IT

Abstract:

arXiv:2602.16536v3 Announce Type: replace Abstract: The Ingleton inequality is a classical linear
information inequality that holds for representable matroids but fails to be universally valid for
entropic vectors. Understanding the extent to which this inequality can be violated has been a
longstanding problem in information theory. In this paper, we show that for a broad class of jointly
distributed random variables $(X,Y)$ the Ingleton inequality holds up to a small additive error,
even even though the mutual information between $X$ and $Y$ is far from being extractable. Contrary
to common intuition, strongly non-extractable mutual information does not lead to large violations
of the Ingleton inequality in this setting. More precisely, we consider pairs $(X,Y)$ that are
uniformly distributed on their joint support and whose associated biregular bipartite graph is an
expander. For all auxiliary random variables $A$ and $B$ jointly distributed with $(X,Y)$, we
establish a lower bound on the Ingleton quantity $I(X;Y | A) + I(X;Y | B) + I(A;B) - I(X;Y)$ in
terms of the spectral parameters of the underlying graph. Our proof combines the expander mixing
lemma with a partitioning technique for finite sets.

### C58. Probability distributions over CSS codes: two-universality, QKD hashing, collision bounds, security

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2510.02402
- Published: 2026-07-02
- Authors: Pete Rigas
- Categories: quant-ph, cs.IT, math.IT, math.PR

Abstract:

arXiv:2510.02402v2 Announce Type: replace-cross Abstract: We characterize novel probability
distributions for CSS codes. Such classes of error correcting codes, originally introduced by
Calderbank, Shor, and Steane, are of great significance in advancing the fidelity of Quantum
computation, with implications for future near term applications. Within the context of Quantum key
distribution, such codes, as examined by Ostrev in arXiv: 2109.06709 along with two-universal
hashing protocols, have greatly simplified Quantum phases of computation for unconditional security.
To further examine novel applications of two-universal hashing protocols, particularly through the
structure of parity check matrices, we demonstrate how being able to efficiently compute functions
of the parity check matrices relates to marginals of a suitably defined probability measure
supported over random matrices. The security of the two-universal QKD hashing protocol will be shown
to depend upon the computation of purified states of random matrices, which relates to probabilistic
collision bounds between two hashing functions. Central to our approach are the introduction of
novel real, simulator, and ideal, isometries, hence allowing for efficient computations of functions
of the two parity check matrices. As a result of being able to perform such computations involving
parity check matrices, the security of the two-universal hashing protocol is a factor of $2^{
\frac{5}{2} ( 5 - \frac{3}{2} ) + \mathrm{log}_2 \sqrt{C}}$ less secure, for some strictly positive
constant $C$.

### C59. On minimal codes arising from projective embeddings of point-line geometries

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2511.22747
- Published: 2026-07-02
- Authors: Ilaria Cardinali, Luca Giuzzi
- Categories: math.CO, cs.IT, math.IT

Abstract:

arXiv:2511.22747v3 Announce Type: replace-cross Abstract: Let ${\mathcal C}(\Omega)$ be the linear
code arising from a projective system $\Omega$ of $\mathrm{PG}(V).$ Consider the point-line geometry
$\Gamma=({\mathcal P},{\mathcal L})$ and a projective embedding $\varepsilon\colon \Gamma\rightarrow
\mathrm{PG}(V)$ of $\Gamma.$ We show that the projective code obtained by taking as projective
system $\Omega:=\varepsilon(\mathcal{P})$ is minimal if the graph induced on the set
$\Gamma\setminus\varepsilon^{-1}(H)$ by the collinearity graph of $\Gamma$ is connected for any
hyperplane $H$ of $\mathrm{PG}(V)$. As an application, we prove that Grassmann codes, Segre codes,
line polar Grassmann codes of orthogonal, symplectic, hermitian type, codes arising from dual polar
spaces of orthogonal and symplectic type and codes arising from the point-hyperplane geometry of a
projective space are minimal codes.

### C60. Privacy-Aware State Estimation: From Coarse to Precise Privacy Protection

- Source: arXiv Computer Science - Information Theory
- Link: https://arxiv.org/abs/2606.29412
- Published: 2026-07-02
- Authors: Zhongyao Hu, Jason J. R. Liu, Jun Shang, Zhan Shu
- Categories: eess.SY, cs.IT, cs.SY, math.IT

Abstract:

arXiv:2606.29412v2 Announce Type: replace-cross Abstract: This paper addresses the problem of
achieving both coarse and precise privacy in state estimation. Coarse privacy forces the
eavesdropper's total mean-square error (MSE) to infinity, but errors along certain confidential
directions may remain bounded. This motivates precise privacy, which additionally drives the MSE
along prescribed directions to infinity. For coarse privacy, an analytical transformation is
established, preserving the user's optimality and driving the eavesdropper's total MSE to infinity
at a polynomial-exponential rate. A stochastic intermittent encryption scheme is further developed,
and an explicit lower bound on the encryption probability is derived to guarantee divergence. For
precise privacy, by analyzing the behavior of the Riccati equation on the unobservable subspace, we
prove that the eavesdropper's directional MSE becomes unbounded if and only if the direction's
unstable component lies outside the observable subspace. Finally, a systematic method is proposed to
exclude target vectors from the observable subspace, forcing the directional MSE to infinity.

### C61. MeshDNS: A Cooperative DNS Resolution Framework for Resource-Constrained IoT Networks

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00122
- Published: 2026-07-02
- Authors: Asif Mahbub, Md. Abir Hossain, Nabil Bin Hannan
- Categories: cs.NI

Abstract:

arXiv:2607.00122v1 Announce Type: new Abstract: Domain Name System (DNS) resolution in Internet of
Things (IoT) networks presents unique challenges due to resource constraints, unreliable
connectivity, and security vulnerabilities. Traditional centralized DNS architectures introduce
single points of failure. This paper presents MeshDNS, a cooperative DNS resolution framework
designed for resource-constrained IoT environments operating under shared-key admission. MeshDNS
employs a decentralized architecture where nodes maintain cache awareness using hash-based summaries
and secure cold-cache misses via Ed25519-signed, identical-answer quorum voting. Our implementation
on commodity ESP8266 microcontrollers (sub-50 KB usable RAM, 80 MHz) achieves a 0.47 ms warm-cache
resolution, outperforming native mDNS baselines (1.39 ms). To secure initial cold-cache misses,
MeshDNS trades a predictable ~1.3-1.7s cryptographic penalty to successfully isolate Byzantine
faults among admitted peers. Assuming a threat model where physical hardware extraction remains out
of scope, MeshDNS demonstrates Byzantine fault isolation. We validated the framework via a 5-node
physical testbed and discrete-event simulations scaling to 1,000 nodes; the results demonstrate that
MeshDNS maintains resilient local name caches for persistent edge telemetry under network churn.
Code is available at https://github.com/mahbubasif/MeshDNS-Artifact.

### C62. An LLM-Based Framework for Intent-Driven Network Topology Design

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00292
- Published: 2026-07-02
- Authors: Kholoud El-Habbouli, Fen Zhou, Stephane Huet
- Categories: cs.NI, cs.AI, cs.CL

Abstract:

arXiv:2607.00292v1 Announce Type: new Abstract: Designing deployable and resilient network
topologies from natural language requirements remains a challenging problem in network automation.
This work investigates the ability of Large Language Models (LLMs) to generate structurally valid
and constraint-compliant network topologies through a constraint-driven pipeline combining
hierarchical modeling and systematic validation. The framework is evaluated via a multimodel
comparison of proprietary and open-weight LLMs across four realistic network scenarios released as a
public dataset. We assess structural correctness using node and edge F1-scores against reference
topologies, and evaluate resilience through server and content connectivity metrics. In addition, we
analyze common failure modes, including interface mismatches and directional inconsistencies in
generated topologies. Overall, this work provides a systematic benchmark for understanding how LLMs
handle structural and resilience constraints in topology synthesis, and supports informed model
selection for AI-driven network design.

### C63. Vehicle-to-Grid as a 5G Smart Grid Vertical: Non-Technical Barriers and Implications for Communication Networks

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00589
- Published: 2026-07-02
- Authors: Shangqing Wang, Laura del Rio Carazo, Frank H. P. Fitzek
- Categories: cs.NI

Abstract:

arXiv:2607.00589v1 Announce Type: new Abstract: Vehicle-to-Grid (V2G) and broader Vehicle-to-
Everything (V2X) technologies are technically mature and widely demonstrated, yet large-scale
deployment is constrained mainly by non-technical rather than communication or power-electronics
limits. This paper targets the wireless communications community and frames V2G as a 5G-enabled
smart grid vertical, linking business, governance, social, and infrastructure barriers to concrete
communication-system requirements. Building on a PRISMA-guided systematic review of 974 V2G/V2X
publications (2009-2025), and 162 implementation-critical studies, we adopt a four-domain framework
of non-technical barriers: Business/Economic, Governance/Policy, Social, and
Infrastructure/Ecosystem. Temporal and regional analyses show a shift from technical dominance to
multidisciplinary integration after 2021. We translate these domains into communication requirements
for V2G verticals, including fine-grained metering and settlement, protocol interoperability (e.g.,
ISO~15118, OCPP), privacy-by-design data governance, latency- and reliability-differentiated
services, and edge-cloud partitioning for flexibility control. The results demonstrate that 5G
design for V2G cannot be a purely technical optimization task and must integrate socio-technical
constraints from the outset, suggesting research directions for sustainable, data-driven V2G
communication architectures.

### C64. Fluid-Spatiotemporal Stochastic Geometry: Information Flow in Non-Stationary Fields

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00616
- Published: 2026-07-02
- Authors: Wen-Yu Dong, Weiwei Jiang, Song Zhao, Qi Bi, Sheng Chen
- Categories: cs.NI

Abstract:

arXiv:2607.00616v1 Announce Type: new Abstract: The fundamental limits of information flow in
spatial networks are usually characterized under stationary spatial point processes, but this
assumption cannot capture non-stationary regimes where the node intensity field evolves continuously
in space and time. This paper develops Fluid-Spatiotemporal Stochastic Geometry (F-STSG), treating
dynamic network topology as a hydrodynamic limit of the discrete node constellation. We formulate
the identification of latent network dynamics as an inverse boundary value problem and, using the
minimum kinetic energy principle from optimal transport, establish the existence and uniqueness of a
scalar potential field governing the compressive evolution of network load. The resulting field-
theoretic formulation couples continuous Lagrangian transport with discrete Eulerian interference
geometry. Based on this model, we derive the information flux vector as a sufficient statistic for
macroscopic advection and the material derivative as a kinematic predictor of topological
divergence. We further characterize non-stationary network limits through energy-density scaling and
source-channel interpretation, showing how coordination overhead, topology deformation, and control
signaling requirements are linked to the kinematic entropy of the evolving network topology.

### C65. 5G Configured Grant Scheduling for 5G-TSN Integration for the Support of Industry 4.0

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00704
- Published: 2026-07-02
- Authors: Ana Larra\~naga, M. Carmen Lucas-Esta\~n, Imanol Martinez, Javier Gozalvez
- Categories: cs.NI

Abstract:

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

### C66. Common Radio Resource Management Policy for Multimedia Traffic in Beyond 3G Heterogeneous Wireless Systems

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00705
- Published: 2026-07-02
- Authors: M. Carmen Lucas-Esta\~n, Javier Gozalvez, Joaquin Sanchez-Soriano
- Categories: cs.NI

Abstract:

arXiv:2607.00705v1 Announce Type: new Abstract: Beyond 3G wireless systems will be composed of a
variety of Radio Access Technologies (RATs) with different, but also complementary, performance and
technical characteristics. To exploit such diversity while guaranteeing the interoperability and
efficient management of the different RATs, common radio resource management (CRRM) techniques need
to be defined. This work proposes and evaluates a CRRM policy that simultaneously assigns to each
user an adequate combination of RAT and number of radio resources within such RAT to guarantee its
QoS requirements. The proposed CRRM technique is based on linear objective functions and programming
tools.

### C67. Latency-Sensitive 5G RAN Slicing for Industry 4.0

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00707
- Published: 2026-07-02
- Authors: Jan Garc\'ia-Morales, M. Carmen Lucas-Esta\~n, Javier Gozalvez
- Categories: cs.NI

Abstract:

arXiv:2607.00707v1 Announce Type: new Abstract: Network slicing is a novel 5G paradigm that exploits
the virtualization and softwarization of networks to create different logical network instances over
a common network infrastructure. Each instance is tailored for specific Quality of Service (QoS)
profiles so that network slicing can simultaneously support several services with diverse
requirements. Network slicing can be applied at the Core Network or at the Radio Access Network
(RAN). RAN slicing is particularly relevant to support latency-sensitive or timecritical
applications since the RAN accounts for a significant part of the end-to-end transmission latency.
In this context, this study proposes a novel latency-sensitive 5G RAN slicing solution. The proposal
includes schemes to design slices and partition (or allocate) radio resources among slices. These
schemes are designed with the objective to satisfy both the rate and latency demands of diverse
applications. In particular, this study considers applications with deterministic aperiodic,
deterministic periodic and nondeterministic traffic. The latency-sensitive 5G RAN slicing proposal
is evaluated in Industry 4.0 scenarios where stringent and/or deterministic latency requirements are
common. However, it can be evolved to support other verticals with latency-sensitive or time-
critical applications.

### C68. Mobile Base Station Positioning in Smart Ports Based on Kriged Sparse Measurements and Obstacle Inference

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00709
- Published: 2026-07-02
- Authors: Paulo Furtado Correia, Andr\'e Coelho, Manuel Ricardo
- Categories: cs.NI

Abstract:

arXiv:2607.00709v1 Announce Type: new Abstract: Smart-port wireless networks suffer from dynamic
radio blockage caused by container stacks and industrial structures, challenging efficient mobile
integrated access and backhaul (MIAB) deployment. Existing approaches rely on obstacle maps,
geometry information, or computationally intensive propagation models that limit adaptability. This
paper presents DOCKING, a radio environment map (REM)-driven framework that converts sparse radio
measurements into optimization-ready obstacle representations for MIAB deployment. The framework
infers propagation-relevant obstacle abstractions from reconstructed REMs, eliminating the need for
obstacle-geometry databases while relying only on known network parameters and sparse measurements.
Reference signal received power (RSRP) and signal-to-interference-plus-noise ratio (SINR)
observations are reconstructed using Ordinary Kriging (OKG), and dominant attenuation regions are
approximated by compact cuboidal blockage models. The inferred geometry feeds a backhaul-aware
optimization that determines MIAB placement, user equipment (UE) association, and backhaul
selection. Under realistic smart-port conditions, REM reconstruction achieves prediction errors
below 3 dB at the 90th percentile using only 15% spatial sampling, while obstacle characterization
exceeds 85% true-positive coverage. Capacity gains reach 150% in sparse deployments, and a fast
Genetic Algorithm converges within 5-15 s per network snapshot. A field campaign using real
measurements validates the workflow, showing throughput trends consistent with optimization
predictions. Results demonstrate that sparse radio measurements provide sufficient environmental
awareness for practical obstacle-aware MIAB deployment in obstruction-prone industrial environments.

### C69. SNR-Adaptive Optimal Threshold Design for Energy Detection in Dynamic Spectrum Access

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00754
- Published: 2026-07-02
- Authors: Sushila Dhaka, Jane-Hwa Huang, Chin-Min Yu, Li-Chun Wang
- Categories: cs.NI

Abstract:

arXiv:2607.00754v1 Announce Type: new Abstract: This paper proposes an SNR-adaptive optimal
threshold design framework for energy detection in Dynamic Spectrum Access (DSA). Unlike
conventional constant false-alarm rate (CFAR)-based schemes that determine the sensing threshold
solely from a predefined false-alarm constraint, the proposed method directly minimizes the total
probability of error by deriving a closed-form analytical solution. The threshold optimization
problem is formulated as a quadratic expression whose coefficients explicitly characterize the
effects of signal-to-noise ratio (SNR) and number of samples. This analytical structure enables
adaptive threshold selection under heterogeneous SNR conditions without exhaustive numerical search.
Simulation results demonstrate that the proposed approach reduces the error probability compared
with fixed-threshold and detection-constrained schemes, particularly in low-SNR regimes.
Furthermore, the impact of SNR and number of samples on detection performance is systematically
analyzed, providing deeper insight into the trade-off between false alarm and missed detection. The
proposed framework improves sensing reliability and practical adaptability in dynamic spectrum
access systems. It also establishes a foundation for secure cooperative spectrum sensing, including
blockchain-assisted aggregation mechanisms.

### C70. Data-driven mitigation of catastrophic forgetting in dynamic physical layer attack detection

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.01041
- Published: 2026-07-02
- Authors: Aleksandra Knapi\'nska, Marija Furdek
- Categories: cs.NI

Abstract:

arXiv:2607.01041v1 Announce Type: new Abstract: Optical networks are critical infrastructure that
underpins global communications, and detecting security breaches that jeopardize them is essential
to maintaining worldwide connectivity. As malicious actors continuously evolve their attack
techniques, dynamically updated intrusion detection models have become a key component of modern
defense mechanisms. By incorporating newly acquired telemetry data, these models can adapt to
emerging threats while maintaining high detection performance. However, when previously encountered
attacks reappear after a prolonged period of absence, adaptive models may fail to recognize them due
to the phenomenon of catastrophic forgetting. In contrast, statically trained models can reliably
detect attacks represented in the original training data but lack the ability to adapt to previously
unseen attack patterns. Consequently, intrusion detection systems face a fundamental tradeoff
between adaptability to evolving threats and long-term retention of previously acquired knowledge.
In this work, we propose a data-driven mechanism to cope with catastrophic forgetting in dynamic
attack detection systems. Our approach balances the model update datasets by using parts of past
attack data. We utilize a threshold-based mechanism to trigger data balancing after accuracy drops
due to an active attack change. Applied to an experimental optical network security dataset, the
proposed approach reduces the average model adaptation time by 37% compared to its dynamic
counterpart that does not employ data balancing. Compared to a baseline from the literature that
relies on neural network depth increasing, our approach requires 6% fewer data batches to adapt to
changing conditions and regain performance.

### C71. Memory-Native Non-Terrestrial Networks for Embodied Intelligence

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2607.00029
- Published: 2026-07-02
- Authors: Chengyang Li, Yikun Wang, Jiahui He, Yujie Wan, Shuai Wang, Yuan Wu, Yik-Chung Wu, Chengzhong Xu, Huseyin Arslan
- Categories: cs.RO, cs.AI, cs.MA, cs.NI

Abstract:

arXiv:2607.00029v1 Announce Type: cross Abstract: Non-terrestrial networks (NTN) provide ubiquitous
connectivity for embodied intelligence (EI), enabling robots in wilderness to leverage cloud
resources or report critical information to remote centers. However, the synergy is nontrivial due
to the highly-dynamic, resource-constrained, topology-varying, and task-oriented environment.
Existing memoryless NTN protocols become inefficient, since the decisions are driven by local
channel conditions and instantaneous service demands. To address these limitations, this paper
proposes the memory-native NTN (MemNTN) paradigm that leverages long-horizon contexts for memory
augmented system optimization. To realize this paradigm shift, we establish a dual-memory
architecture that distinguishes between physical memory representing the state of the world and
digital memory encoding historical network experience. We develop memory acquisition, compression,
valuation, update, and utilization mechanisms that facilitate cross-layer, memory-native decision-
making, spanning from the physical and access layers up to the network and application layers.
Experiments in satellite embodied question answering (SEQA) demonstrate that the proposed MemNTN
significantly outperforms conventional stateless NTN and terrestrial approaches.

### C72. Sample-Efficient Misconfiguration Classification for Network Resilience in Wireless Communications

- Source: arXiv Computer Science - Networking and Internet Architecture
- Link: https://arxiv.org/abs/2605.19303
- Published: 2026-07-02
- Authors: Xin Hao, Massimo Piccardi, Chenhan Zhang, Vijaya Durga Chemalamarri, Qiwen Jiang, Wei Ni, Raymond Owen
- Categories: cs.NI

Abstract:

arXiv:2605.19303v2 Announce Type: replace Abstract: As modern wireless communication networks grow
increasingly complex, network outages driven by the inconsistency between dynamic topologies and
protocol configurations have become a critical concern. To solve this issue, we mathematically
formulate a protocol misconfiguration classification problem as a graph-based learning task and
solve it with our proposed EtaGATv2 algorithm, an edge-type-aware graph attention network with
dynamic attention. EtaGATv2 addresses two critical challenges: i) it captures non-uniform symptom
propagation for protocol misconfiguration classification tasks, where certain network paths and
nodes become critical for diagnosis, and ii) it extracts protocol-specific features from
heterogeneous routing protocols with distinct message-passing behaviors by utilizing edge-type-aware
transformations. Experiments across diverse and real-world topologies demonstrate that EtaGATv2
reaches state-of-the-art performance with 50% of the training samples, making it particularly
suitable for networks with dynamic topologies and limited negative-labeled data.

### C73. Grid-Interactive Thermal Management of AI Data Centers via Contextual Distributionally Robust Optimization

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00099
- Published: 2026-07-02
- Authors: Jiachen Shen, Jian Shi, Yijie Yang, Chenye Wu, Dan Wang, Ju Bin Song, Zhu Han
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00099v1 Announce Type: new Abstract: Thermal management in AI data centers is
increasingly challenged by bursty workloads and uncertain heat generation. To prevent thermal
violations, existing cooling strategies either enforce conservative, rigid bounds that severely
limit grid responsiveness, or rely on forecast-driven controllers that perform poorly under AI
workload uncertainty and distribution shifts. To overcome the above challenges, this paper proposes
a Contextual Distributionally Robust Optimization (CDRO) framework for grid-interactive cooling
control. Unlike standard DRO with fixed ambiguity sets, the proposed approach dynamically adapts the
Wasserstein radius using real-time AI and grid context. This safely shrinks uncertainty bounds
during stable regimes, unlocking deep demand-side flexibility. Theoretically, we formulate the
control as an infinite-dimensional inf-sup problem, derive an exact tractable reformulation for the
Wasserstein worst-case expected-cost term, and then derive a tractable conservative deterministic
counterpart for the Distributionally Robust Conditional Value at Risk (DR-CVaR) thermal safety
constraint. Solved via a scalable nested Alternating Direction Method of Multipliers (ADMM)
algorithm, the CDRO controller achieves near-zero thermal violations under extreme workload spikes
in high-fidelity EnergyPlus co-simulations. Simultaneously, it reduces the operational cost premium
of robustness by approximately 13.7 percentage points relative to standard Min-Max Model Predictive
Control (MPC).

### C74. A Shallow Recurrent Decoder for Dynamic State Estimation with a Limited Number of PMUs in Power Systems

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00116
- Published: 2026-07-02
- Authors: Andrea Pomarico, Alberto Berizzi, J. Nathan Kutz
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00116v1 Announce Type: new Abstract: Dynamic State Estimation (DSE) will play a
fundamental role in future power system operation by providing real-time estimates of the system
state and enabling enhanced situational awareness. Existing DSE approaches are primarily based on
Kalman filter variants or Machine Learning (ML) techniques. However, Kalman-based methods often
suffer from high computational complexity, sensitivity to model inaccuracies, and performance
degradation under strongly nonlinear operating conditions. Moreover, their effectiveness critically
depends on the number and placement of measurements, since suboptimal PMU locations can reduce
observability and even render state estimation infeasible. Machine learning approaches alleviate
some of these limitations but typically require large amounts of training data and may struggle to
generalize. To address these challenges, this paper proposes a SHallow REcurrent Decoder (SHRED)
architecture for full-state reconstruction of power systems from sparse measurements. Unlike
conventional model-based estimators, the proposed approach does not rely on an accurate physical
model and is largely insensitive to PMU placement, making it particularly attractive for practical
deployment in existing Wide Area Measurement Systems (WAMS). The method is validated on the IEEE
39-bus system under strongly nonlinear conditions, including short-circuit disturbances. The results
demonstrate that SHRED can accurately reconstruct the complete system state using only a limited
number of PMU measurements, consistently outperforming a state-of-the-art shallow decoder benchmark
in sparse-measurement scenarios. Furthermore, the proposed framework exhibits strong robustness to
measurement noise and maintains high reconstruction accuracy even under severe disturbances,
highlighting its potential as a scalable and reliable alternative to conventional DSE techniques.

### C75. Small-signal Stability of a Unified Single-unit Infinite-bus Swing-equation Model for Generators and Inverters

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00161
- Published: 2026-07-02
- Authors: Debjyoti Chatterjee, Nathan Baeckeland, Bala Kameshwar Poolla, Gab-Su Seo, Brian Johnson, Sairaj Dhople
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00161v1 Announce Type: new Abstract: We present a swing-equation model with generalized
and equilibria-dependent inertia, damping, and synchronization constants for energy conversion
interfaces with second-order active-power versus voltage-phasor-angle dynamics connected to an
infinite bus. The model is unified in that prudent parameterization of the second-order angle-to-
power transfer function aligns with reduced-order models for synchronous generators, grid-following
inverters with fast frequency-response capability, and droop- and virtual synchronous generator-
based grid-forming inverters. Parametric necessary and sufficient conditions to examine small-signal
stability of angle equilibria are derived from the unified swing-equation model.

### C76. Parameterizing Operating-Point-Dependent IBR Using Coherent Operating Regions for Sub-synchronous Oscillation Analysis

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00216
- Published: 2026-07-02
- Authors: Gabriel Covarrubias Maureira, Balarko Chaudhuri, Mark O'Malley
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00216v1 Announce Type: new Abstract: Analysis of sub-synchronous oscillations (SSO) in
IBR-dominated grids relies on frequency scan-based estimation of black-box IBR models at selected
operating points. Since IBRs may operate over a wide range of operating conditions, frequency
responses obtained at a limited number of operating points may not adequately represent the dynamics
required for system-level SSO analysis. Accurate parameterization of operating-point-dependent IBR
dynamics is challenging due to the heterogeneous dynamic behaviors that may arise across the
operating space. This paper addresses this challenge by analytically characterizing the conditions
that give rise to discontinuous and non-smooth variations in IBR dynamics. Leveraging these
insights, a geometric representation based on singular value decomposition is used to identify
coherent operating regions and partition the operating space into dynamically consistent regions.
Within each region, the operating-point dependence of the IBR frequency response is accurately
captured using simple linear regression. The proposed framework is validated on a modified IEEE
39-bus system. Results demonstrate that the parameterized IBR frequency responses accurately
reconstruct system-level dynamics at the prevailing operating condition, enabling frequency-response
and modal analysis without repeated system-level frequency scans.

### C77. Communication-Aware and Safety-Aware UAV Control via Predictive Latent Models

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00288
- Published: 2026-07-02
- Authors: Hamid Shiri, Mehdi Bennis
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00288v1 Announce Type: new Abstract: This article presents a communication-aware and
risk-aware predictive latent control (CRPL) framework for unmanned aerial vehicle (UAV) systems
operating under partial observability and uncertain environment dynamics. CRPL integrates a joint-
embedding predictive architecture (JEPA) with probabilistic communication and safety constraints to
jointly optimize UAV motion and transmission power. The learned latent model generates recursive
multi-step rollouts, enabling the controller to anticipate future motion, channel degradation, and
collision risk. These predictions are incorporated into a unified safety-aware optimization
framework for proactive, energy-aware trajectory and communication adaptation. Simulation results
show that CRPL closely approaches the performance of an oracle analytical predictive controller and
outperforms reactive constrained and unconstrained baselines under limited bandwidth and dynamic
uncertainty. In the bandwidth-limited regime, CRPL reduces terminal error, i.e., the final UAV-to-
goal distance, by up to a factor of approximately $3$ and outage duration by up to approximately
$18$, while also lowering communication energy and collision risk. These improvements are achieved
with only a moderate motion-energy overhead, demonstrating a favorable trade-off among mobility
effort, communication reliability, and operational safety.

### C78. Queue-Aware Graph Reinforcement Learning for UAV-ISAC-Assisted Maritime Data Collection

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00324
- Published: 2026-07-02
- Authors: Bohan Li, Min Ye, Haochen Liu, Yongkang Gong, Ning Gao, Jie Nie, Pei Xiao, Xiuzhen Cheng
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00324v1 Announce Type: new Abstract: This paper studies high-altitude platform
(HAP)-assisted sparse cooperative integrated sensing and communication (ISAC) for UAV-enabled ocean
monitoring. A fleet of rotary-wing UAVs senses drifting buoys, collects their monitoring data, and
reports local posterior estimates to a HAP that performs fusion and sparse cooperation control. The
model explicitly accounts for a spatially correlated sea-patch field, patch-aware buoy dynamics,
RCS- and clutter-aware echo sensing, fused posterior Cram\'er-Rao bounds (PCRBs), and propulsion-
energy-limited UAV mobility. The long-horizon objective is cast as a queue-weighted buffered-
collection Markov decision process rather than instantaneous throughput, where each buoy maintains a
backlog of buffered observations. The resulting long-horizon design is formulated as a mixed
discrete-continuous problem with sensing, communication, mobility, safety, buffered-collection, and
onboard-energy constraints. To address the combinatorial association component without replacing
learning by a deterministic optimizer, we propose a structured feasible-association graph-MARL
framework. A heterogeneous graph encoder produces candidate-edge logits, and a masked sequential
b-matching policy samples legal UAV-buoy associations while exactly satisfying UAV-load and buoy-
cluster constraints. A MAPPO-style training procedure, an independent queue-state value critic, and
a consistency-verification protocol are then specified to support reproducible training. Simulation
results on congested maritime scenarios show that the proposed policy improves the cumulative queue-
weighted collection utility by about 106\% over the rate-driven deterministic decoder, maintains a
large margin across sea-state sweeps and medium-to-heavy traffic loads, and transfers to larger
networks without fine-tuning.

### C79. Sinusoidality Index

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00419
- Published: 2026-07-02
- Authors: J. Guti\'errez Florensa, L. Sigrist, \'A. Ortega, F. Milano
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00419v1 Announce Type: new Abstract: Maintaining sinusoidal or near-sinusoidal operating
conditions in electrical systems is essential, as is their accurate assessment. This letter proposes
a novel metric, namely the sinusoidality index, which quantifies the instantaneous deviation of the
trajectory of an ac voltage vector with respect to a circle under any periodic operating conditions.
This metric differs from conventional Fourier-based estimations by accounting for the trajectory of
the waveform rather than its spectral decomposition. A variety of examples illustrates the
properties of the proposed metric and highlights insights that may not be captured by conventional
approaches.

### C80. Mobility Safe Adaptive Reserve Certification for Electric Vehicle Hydrogen Bus and Building Resilience Hubs

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00585
- Published: 2026-07-02
- Authors: Yifan Wang
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00585v1 Announce Type: new Abstract: Zero-emission mobility depots are becoming
resilience assets because one site can host EV charging, hydrogen-bus operation, stationary
conversion equipment, and nearby critical-building backup. The key question is not raw outage export
capacity: hydrogen exported to buildings can strand buses, EV availability is stochastic, and
building demand shifts seasonally. We introduce a mobility-safe reserve certification framework for
a coupled EV, hydrogen-bus, and critical-building hub. It combines a physics-hybrid universal
differential equation building-load twin, one-sided split conformal reserve calibration, adaptive
conformal inference for seasonal drift, and a mobility-first scheduling rule that protects post-
event bus service before assigning hydrogen to buildings. Evaluation uses 495,221 real EV charging
sessions across eight regions, AC Transit GTFS-derived hydrogen-bus service days, and EnergyPlus
25.2 simulations under real TMY3 weather. Across 66,816 held-out outage scenarios, a mobility-blind
hydrogen-export policy served 39.2\% of building demand but protected buses in 0\% of cases and
caused a 426.7 kg mean bus-hydrogen shortfall. A nominal mean-resource promise delivered only 45.4\%
of commitments. The certified mobility-first policy was the only tested policy to achieve 100\%
commitment delivery, 100\% bus protection, and zero mean bus-hydrogen shortfall, while serving
20.5\% of critical-building demand. Under a summer-to-winter load shift, adaptive conformal
inference raised late-period empirical coverage from 0.687 to 0.831 and reached 0.891 overall
coverage against a 0.90 target with lower mean reserve than static split conformal. Across 12
building/seed drift runs, it kept low late-coverage variability and the lowest mean reserve. These
results show that resilience value in shared zero-emission hubs depends on service-aware
certification, not raw export capacity alone.

### C81. Learning-based control of a single-DOF Aero system

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00640
- Published: 2026-07-02
- Authors: Gabriel da Silva Lima, Wallace Moreira Bessa
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00640v1 Announce Type: new Abstract: This paper presents a learning-based control
framework that integrates feedback linearization with reinforcement learning for the adaptive
control of nonlinear mechatronic systems. The control law is derived using Lyapunov stability
analysis, ensuring closed-loop stability in the presence of modeling uncertainties and external
disturbances. Feedback linearization serves as the main control framework, while a reinforcement
learning component estimates and compensates for unmodeled dynamics and disturbances online. The
learning module is based on the REINFORCE-with-baseline algorithm, which improves learning
efficiency by reducing the variance of policy-gradient estimates and enabling stable policy updates
during adaptation. The proposed controller is evaluated on a single-degree-of-freedom rotor-based
AERO system. Results from simulations demonstrate accurate trajectory tracking, fast adaptation, and
strong robustness against parameter variations and external disturbances. Overall, the proposed
approach combines the analytical guarantees of Lyapunov-based control with the adaptability of
reinforcement learning, providing an effective solution for controlling nonlinear mechatronic
systems.

### C82. A Data-Enabled Primal-Dual Approach for Policy Learning with SDP Formulations

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00644
- Published: 2026-07-02
- Authors: Han Wang, Feiran Zhao, Florian Dorfler
- Categories: eess.SY, cs.SY, math.OC

Abstract:

arXiv:2607.00644v1 Announce Type: new Abstract: This paper develops a data-enabled primal-dual
framework for learning optimal control policies for unknown linear discrete-time systems from online
data. The proposed approach views the data-dependent control synthesis problem as a time-varying
semidefinite program (SDP) whose coefficients are recursively updated from online closed-loop
measurements. Instead of repeatedly solving a full SDP as new data arrive, the policy is updated
online through lightweight primal-dual iterations, each consisting of a linear equation solve and a
projection onto the positive semidefinite cone. The framework applies to both direct and indirect
data-driven formulations and covers a broad class of control objectives, including LQR, $H_\infty$
control, and safety-critical control. To characterize the coupling between online optimization and
closed-loop data generation, we introduce two data-dependent quantities: the Sim-to-Real Gap, which
measures the mismatch between noisy and noiseless data-induced SDPs, and the Difference-of-Signal,
which measures the temporal variation of the SDP coefficients. Under persistency of excitation,
suitable SDP regularity conditions, and sufficiently slow data variation, we establish a local
linear tracking result up to residual terms governed by the latter two quantities. A global ergodic
convergence bound is also derived for arbitrary initialization. Numerical examples on LQR,
$H_\infty$ control, and safe exploration demonstrate that the proposed method can efficiently
improve control performance from online data while accommodating SDP constraints beyond the well-
explored LQR policy-gradient formulations.

### C83. Investigating Driver Behavior in Complex Traffic Situations While Driving Partially Automated Vehicles

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00855
- Published: 2026-07-02
- Authors: Lukas K\"oning, Nata\v{s}a Mili\v{c}i\'c, Klaus Bogenberger
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00855v1 Announce Type: new Abstract: Traffic complexity critically influences driver task
demands in partially automated vehicles, yet subjective perception and its behavioral indicators
remain underexplored in real-world settings. This paper analyzes driver behavior - vehicle
interaction, glance patterns, and guiding fixation - across varying levels of subjective traffic
complexity, using real-world data from 20 drivers in real urban traffic. Traffic complexity was
determined by expert labeling and served as ground truth for vehicle data. Statistical analysis of
16 driver behavior metrics revealed small but significant trends with increasing complexity:
deviation from speed limit increased, brake rate increased while braking intensity decreased,
horizontal gaze dispersion and entropy widened, and guiding fixation rate decreased, indicating
defensive adaptation and perceptual shifts. Contributions include real-world validation of gaze
metrics and guiding fixation under subjective complexity, novel insights from gaze and guiding
fixation entropy metrics, and the identification of promising indicators~(driven speed, brake rate,
gaze yaw entropy, guiding fixation rate) for complexity-adaptive partially automated vehicles. While
based on a limited urban sample and expert-labeled subjective complexity, the findings provide a
foundation for combined complexity scores and their integration into complexity-adaptive, partially
automated vehicles, boosting human-like automation and enhancing safety and predictability in the
traffic system.

### C84. Deadline-Aware Electric Vehicles Charging with Distribution Transformer Overload Mitigation

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00935
- Published: 2026-07-02
- Authors: B Hari Kiran Reddy
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.00935v1 Announce Type: new Abstract: High adoption of electric vehicles (EVs) can
overload distribution transformers when charging requests with heterogeneous departure deadlines
compete for limited capacity. Most existing coordination schemes enforce hard deadlines and strict
transformer limits, implicitly assuming feasibility and failing under severe congestion. We propose
a deadline-aware EV charging framework that explicitly trades off transformer thermal aging and
charging service quality under capacity-constrained operation. We model transformer stress using a
convex aging proxy and soften charging deadlines via penalty-weighted unmet energy at departure. We
further develop a low-complexity online charging policy that prioritizes EVs based on a marginal-
cost-aware urgency index. We demonstrate through case studies under increasing EV penetration that
the proposed approach reduces transformer aging while preferentially allocating limited capacity to
time-critical EVs, closely approximating offline benchmark performance using only real-time
information.

### C85. TERA: A Unified Taylor Model Enabled Reachability Analysis Framework

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.01189
- Published: 2026-07-02
- Authors: Salma Iraky, Andrew Sogokon
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.01189v1 Announce Type: new Abstract: Reachability analysis of safety-critical systems
requires computing rigorous enclosures of all possible state trajectories. Taylor Model (TM)-based
methods have proved effective at mitigating the so-called wrapping effect which leads to overly
conservative enclosures of reachable sets. However, existing tools are often hard to extend or
focused on narrow system classes (e.g. deterministic systems modelled by ODEs, or hybrid systems).
We develop TERA: a Python-native framework for TM-based reachability analysis of continuous, hybrid
and stochastic systems within a single symbolic-numeric workflow. TERA is free and open-source,
enabling rapid prototyping of reachability analysis techniques with rigorous enclosures. At present,
our implementation is able to compute tight reachable set over-approximations for non-linear ODEs
and hybrid systems on difficult benchmark problems, and already supports analysis of continuous-time
stochastic systems. Our goal is to develop a robust open-source Python infrastructure for rigorous
reachability analysis supporting a broad class of systems, including stochastic hybrid systems.

### C86. GPU-Parallel Linearization Error Bounds for Real-Time Robust Optimal Control of Nonlinear and Neural Network Dynamics

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.01203
- Published: 2026-07-02
- Authors: Jeffrey Fang, Keyi Shen, Anutam Srinivasan, Glen Chou
- Categories: eess.SY, cs.AI, cs.LG, cs.RO, cs.SY, math.OC

Abstract:

arXiv:2607.01203v1 Announce Type: new Abstract: This paper studies real-time robust optimal control
for uncertain nonlinear systems, where linear time-varying (LTV) approximations make planning
tractable but require sound linearization error bounds (LEBs) to guarantee robust constraint
satisfaction. We develop tight, differentiable, GPU-parallel LEBs for LTV approximations of
nonlinear and neural network (NN) dynamics. For analytic dynamics, we introduce path-based Hessian
bounds that are tighter than standard interval methods. For NN dynamics, we derive certified LEBs
using NN verifier-generated affine relaxations and local Jacobian corrections. We adapt a GPU-
parallel system-level synthesis LTV-based robust control solver to be compatible with these LEBs by
extending it to handle right-invertible disturbance matrices and non-zero-centered disturbance sets
for tight zonotopic uncertainty propagation. Our method, GPUSLS-LEO, enables online optimization of
robust feedback policies that account for linearization error, producing tight, formally verified
reachable tubes. On complex nonlinear and NN dynamics up to 168 state dimensions, our method can
compute robust control policies on the GPU at rates up to 67 Hz, reducing solve times and
conservativeness relative to baselines while preserving formal guarantees and real-time performance.

### C87. Distributed Containment of a Compromised Agent through Repulsive Cages

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.01230
- Published: 2026-07-02
- Authors: Luigi Petruzziello, Camilla Fioravanti, Gabriele Oliva
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2607.01230v1 Announce Type: new Abstract: UAV swarms and cyber-physical multi-agent systems
are increasingly deployed in safety-critical missions that require coordinated motion, distributed
decision making, and autonomy. A major security risk arises when a legitimate agent is hijacked and
driven by adversarial high-level commands. Rather than focusing on detection and isolation of
malicious agents, we exploit a structural property common in autonomous platforms: low-level
collision-avoidance modules are typically implemented as independent safety layers and may remain
active even under high-level compromise. Building on this property, we propose a distributed
containment framework that uses the compromised agent's uncompromised avoidance response as an
indirect actuation channel. Defender agents select their geometric configuration to shape the
repulsive field experienced by the target, with the goal of keeping it inside a prescribed
admissible region and, when required, steering it toward a desired destination. The interaction is
modeled as an online Stackelberg game in which defenders act as leaders and the adversary reacts by
choosing the target command. Using support-function and normal-cone arguments, we derive an exact
geometric characterization of robust one-step containment and introduce the notion of a repulsive
cage. These results define a centralized Stackelberg oracle and motivate a fully distributed online
approximation based on local communication and dynamic field estimation. We prove sublinear dynamic-
regret bounds with respect to the centralized benchmark, quantifying the effect of network-induced
estimation errors and temporal variability of the stage-wise optimum. Simulations validate the
approach and corroborate the theory.

### C88. Decentralized Geometric Control for Cable-Suspended Payload Transport with Adaptive Mass Estimation

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00024
- Published: 2026-07-02
- Authors: Hadi Hajieghrary, Benedikt Walter, Paul Schmitt, Miguel Hurtado
- Categories: cs.RO, cs.MA, cs.SY, eess.SY

Abstract:

arXiv:2607.00024v1 Announce Type: cross Abstract: Cooperative aerial transport requires controllers
that respect nonlinear manifold geometry, operate without centralized coordination, and respect
operational safety constraints. To address these demands, we present GPAC, a four-layer hierarchical
architecture that enables $N$ quadrotors to transport a cable-suspended payload without a central
coordinator or by exchanging cable states or adaptive parameters. The key insight is implicit
coordination: each quadrotor independently estimates its effective load share from local cable
measurements, so combined forces converge to the correct total, even without knowledge of $N$ or the
payload mass; the payload position is reconstructed locally from each agent's own cable geometry,
and the only inter-agent communication is a low-rate neighbor-position broadcast for collision
avoidance. GPAC operates directly on the full nonlinear configuration manifold and integrates
geometric position and attitude control, anti-swing regulation, an extended-state observer for wind
rejection, concurrent learning-based mass estimation without persistent excitation, and a priority-
ordered control barrier function (CBF)-inspired safety filter that reduces operational risk, with
input-to-state safety (ISSf) margins that hold exactly under single-constraint activation. A
compatibility result shows that the filter's force modifications keep the desired attitude within
the almost-global stability region of the $\mathrm{SO}(3)$ attitude controller. Finally, high-
fidelity simulation with flexible cables, onboard sensor fusion, and wind turbulence -- with all
control and estimation loops closed through the estimator -- yields a mean payload-tracking RMSE of
33.8 cm (2.8\% coefficient of variation over 13 seeds) at a low per-agent computational cost.

### C89. Bayesian updates from coalgebraic determinisation

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00034
- Published: 2026-07-02
- Authors: Manuel Baltieri, Nathaniel Virgo
- Categories: cs.LO, cs.FL, cs.SY, eess.SY, math.PR

Abstract:

arXiv:2607.00034v1 Announce Type: cross Abstract: The powerset construction is the classical
determinisation procedure for nondeterministic finite automata. In the coalgebraic setting, this
construction has been generalised to structured coalgebras, which are coalgebras equipped with extra
data. For stochastic Moore machines over the distribution monad, a type of structured coalgebra, the
determinisation construction induces a semantics assigning to each finite input word a distribution
on the current output. This semantics is appropriate when only the current output matters, but it is
too coarse for settings in which intermediate observations must also be taken into account, as is
typical for agents solving POMDPs in control theory and reinforcement learning. In these contexts,
agents need to condition on all realised observations, not just the final one, so to better plan for
the future. This has been addressed from a category theoretic perspective through a procedure called
``unifilarisation'', which (in our context) takes a stochastic Mealy machine and produces a machine
whose states are priors over the original state space and whose transitions are given by Bayesian
filtering. Here we show that unifilarisation is an instance of coalgebraic determinisation. We work
with Mealy machines over monads equipped with extra structure generalising the notion of the support
of a distribution. We show that in this setting, unifilarisation arises from the general
determinisation procedure. We then compare the resulting final coalgebra semantics with the Moore-
style one. Instead of assigning only a distribution on current outputs to each finite input word, it
yields causal stochastic behaviours, that is, families mapping input words to distributions on
output words compatible with the ``causality'' constraint that outputs cannot depend on future
inputs.

### C90. Evaluating Hardware Abstraction Layer Concepts for Software Defined Vehicles: Insights into Applicability and Effectiveness

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00039
- Published: 2026-07-02
- Authors: Akshay Narla, Johannes St\"umpfle, Souvik Saha, Nasser Jazdi, Michael Weyrich
- Categories: cs.SE, cs.SY, eess.SY

Abstract:

arXiv:2607.00039v1 Announce Type: cross Abstract: The emergence of Software-Defined Vehicles
represents a fundamental shift in automotive design, prioritizing software-centric architectures
over traditional hardware-driven models. SDVs require modularity, interoperability, real-time
processing, and over-the-air update capabilities throughout the vehicle lifecycle. However, current
vehicle systems, characterized by tightly coupled software and hardware, struggle to meet these
demands due to their complexity and heterogeneity. A critical first step toward enabling SDVs is the
decoupling of software from hardware, which can be facilitated through a robust Hardware Abstraction
Layer. While existing HALs offer hardware independence and standardized interfaces, their
applicability and effectiveness in SDV contexts remain uncertain. This paper systematically
evaluates current automotive HALs and explores HAL mechanisms from non-automotive domains, including
smartphones, networking, and industrial automation, to extract cross-domain insights relevant to SDV
development. A criteria-driven evaluation framework is developed to assess HALs against SDV-specific
needs. Findings reveal that while middleware-based HALs offer portability and modularity,
hypervisor-based approaches better support safety, OTA readiness, and hardware efficiency.
Limitations in both approaches are identified, prompting recommendations for a hybrid HAL design
that integrates hypervisor isolation with middleware standardization. This paper contributes to the
ongoing developments in automotive software architecture by offering insights into the applicability
and effectiveness of current HAL strategies. It provides actionable guidance for designing flexible,
scalable, and future-ready HALs to support SDVs across their lifecycle.

### C91. Solution space path planning for supporting en-route air traffic control

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00064
- Published: 2026-07-02
- Authors: Yiyuan Zou, Wenying Lyu, Clark Borst
- Categories: cs.AI, cs.RO, cs.SY, eess.SY

Abstract:

arXiv:2607.00064v1 Announce Type: cross Abstract: As technology advances, many path-planning
algorithms have been proposed for Air Traffic Management, yet their operational adoption in tactical
control remains limited, revealing a misalignment between algorithmic design priorities and air
traffic controllers' needs. This underscores the need for decision-support solutions that are
inherently interpretable, computationally efficient, and explicitly designed for human use. Focusing
on this design challenge, this study develops a conflict-free path-planning algorithm for en-route
Air Traffic Control (ATC) designed to be compatible with two guiding considerations: (1) the
interpretability and flexibility offered by solution-space displays, which motivate constructing an
algorithm that exposes all feasible safe actions and accommodates shifting optimization goals; and
(2) the decision logic controllers naturally apply when enforcing operational constraints, such as
separation standards, maneuverability limits, waypoint minimization, and routing practicality.
Centered on these principles, the algorithm integrates three intent-based conflict detection methods
-- distance-based, time-interval-based, and zone-based -- within a solution-space framework to
identify conflict-free paths in computationally efficient ways. Additionally, vertex-based and edge-
based search nodes are proposed for solution space path planning (SSPP), resulting in two variants
-- SSPPV and SSPPE, respectively, which are evaluated in terms of computational speed and solution
quality. Empirical results show that SSPPV paired with zone-based conflict detection achieves the
best performance, computing paths in 3.69 ms on average in operational-relevant scenarios based on
the Delta sector of the Maastricht Upper Area Control Centre (MUAC) using a 5 nmi grid.

### C92. AD-MPCC: Adaptive Differentiable Model Predictive Contouring Control for Autonomous Racing

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00141
- Published: 2026-07-02
- Authors: Nam T. Nguyen, Binh Nguyen, Ahmad Amine, Thanh Vo-Duy, Rahul Mangharam, Truong X. Nghiem
- Categories: cs.RO, cs.SY, eess.SY

Abstract:

arXiv:2607.00141v1 Announce Type: cross Abstract: This paper presents Adaptive Differentiable Model
Predictive Contouring Control (AD-MPCC), a framework for autonomous racing that integrates
differentiable MPCC with online parameter estimation to handle varying road-surface conditions. For
online parameter estimation, we leverage a parameterized Pacejka Magic Formula together with a
regularized moving-horizon estimation scheme with exponentially decaying weights to capture road
interactions and update parameters in real time. Furthermore, we propose a differentiable MPCC
(Diff-MPCC) framework that enables optimal adjustment of objective weights based on predefined long-
horizon performance costs. To implement Diff-MPCC for online objective weight adaptation, we propose
a Pacejka-informed machine learning model that is trained in a supervised manner using data
generated by Diff-MPCC to tune the objective weights. Simulation results demonstrate that AD-MPCC
reliably ensures safety and achieves faster lap times compared to baseline controllers in both
single-surface and multiple-surface scenarios.

### C93. Generalized Normal Constraint (GNC): A Complete Geometric Generalization of the NNC Method

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00405
- Published: 2026-07-02
- Authors: Achille Messac, Blayne Montaque
- Categories: cs.CE, cs.SY, eess.SY

Abstract:

arXiv:2607.00405v1 Announce Type: cross Abstract: This paper presents a comprehensive geometric and
computational framework for the generation of the complete Pareto frontier. Several existing methods
are structurally unable to capture the complete admissible Pareto region. These include widely used
methods such as the weighted sum, compromise programming, the Normal Boundary Intersection (NBI)
method, and the Normalized Normal Constraint (NNC) method. NNC and NBI, which share the same Pareto-
generation grid construction, are structurally unable to capture 50% of the admissible Pareto region
for tri-objective problems. More generally, for an n-objective problem, the admissible capture
fraction decreases factorially as 1/(n-1)!, and the corresponding missed fraction increases to
1-1/(n-1)!. By contrast, the newly developed Generalized Normal Constraint (GNC) method introduced
in this paper is structurally capable of capturing 100% of the admissible Pareto region. The
proposed GNC method is formulated for general n-objective optimization problems and is developed
through a unified geometric, mathematical, and computational framework supported by insightful
examples. Multiobjective optimization plays an important role in a broad range of applications,
including economics, product design, and engineering management. Accordingly, the ability of an
optimization method to generate a representative subset spanning the complete Pareto frontier is of
fundamental importance.

### C94. Robust Operational Space Control with Conformal Disturbance Bounds for Safe Redundant Manipulation

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00424
- Published: 2026-07-02
- Authors: Wenhua Liu, Fan Zhang, Qin Lin
- Categories: cs.RO, cs.SY, eess.SY

Abstract:

arXiv:2607.00424v1 Announce Type: cross Abstract: Redundant robotic manipulators operating in
constrained and human-interactive environments require accurate task-space tracking together with
rigorous safety guarantees under dynamic uncertainties. Classical operational space computed torque
controller (OSCTC) relies on accurate dynamic models and degrades in the presence of disturbances.
In contrast, the data-driven paradigm of residual learning approximates disturbances as functions
learned from full-state measurements, which are often noisy in practice, lack rigorous theoretical
guarantees, and introduce additional design complexity. This paper proposes a robust OSCTC framework
that integrates an extended state observer (ESO) with conformal prediction to combine model-based
robustness and data-driven adaptability. The ESO estimates lumped disturbances directly in
operational space without requiring full-state measurements as in residual learning, and a robust
control barrier function (CBF) is constructed to enforce safety under uncertainty. However, robust
CBFs require a known disturbance-variation bound to guarantee absolute safety, which often leads to
conservatism in practice. To address this limitation, we further employ a sliding-window conformal
prediction mechanism to estimate the bound online in a distribution-free manner, thereby achieving
practical probabilistic safety guarantees. Experiments on a 7-DoF Franka Research 3 manipulator
demonstrate millimeter-level tracking accuracy and real-time safe control at 1~kHz under various
disturbances.

### C95. How optimistic inflow forecasts distort dispatch, prices, and contracts in hydro-dominated power systems: evidence from Brazil

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00504
- Published: 2026-07-02
- Authors: Arthur Brigatto, Alexandre Street, Joaquim Dias Garcia
- Categories: econ.GN, cs.SY, eess.SY, q-fin.EC

Abstract:

arXiv:2607.00504v1 Announce Type: cross Abstract: Centralized hydrothermal planning models determine
generation schedules and electricity spot prices based on inflow forecasts in audited-cost power
systems, such as those prevalent in Latin America, and provide operational benchmarks and decision
support in hydro-dominated competitive electricity markets. Consequently, biased forecasts can
propagate directly into both operational decisions and market outcomes. This paper studies how
persistent optimistic inflow-forecast bias propagates through the Brazilian hydrothermal power
system and market. For a stylized hydrothermal model, we show analytically that optimistic bias
weakly reduces water values and weakly increases first-stage hydro discharge relative to the
unbiased optimum, thereby lowering reservoir storage and postponing thermal commitment. Using
official Brazilian planning and operational data, we provide empirical evidence consistent with this
mechanism. We then conduct a controlled SDDP experiment to compare policies trained under biased and
bias-corrected inflow-forecast processes, evaluating both under the same bias-corrected inflow
scenarios. The policy trained under biased forecasts produces lower reservoir levels, delayed dry-
season thermal dispatch, sharper spot-price peaks, higher reliability risk, and higher expected
operating costs. Finally, we show that these distortions increase the price-quantity risk for
hydropower producers and reduce their willingness to contract. The results indicate that inflow-
forecast bias is not merely a statistical forecasting problem, but can be a source of operational
inefficiency, reliability risk, and distorted market incentives in hydro-dominated power systems. We
argue that the insights and policy implications drawn in this paper may be relevant beyond Brazil to
other hydro-dominated systems and electricity markets that are increasingly reliant on energy
storage.

### C96. AI, Trust, and Teaming: The Humans-as-Handlers Approach for Autonomous and Opaque AI Systems

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00523
- Published: 2026-07-02
- Authors: Nathan G. Wood
- Categories: cs.HC, cs.AI, cs.CY, cs.ET, cs.SY, eess.SY

Abstract:

arXiv:2607.00523v1 Announce Type: cross Abstract: Artificial intelligence (AI) is becoming
ubiquitous, and across domains, increasingly autonomous systems are carrying out tasks which raise
significant ethical and legal challenges which demonstrate a need for strong human-machine teams
rooted in trust. In this article, I argue that within highly impactful areas (such as medicine or
warfighting) there are grounds for us initially treating autonomous and opaque systems as relevantly
analogous to dogs (or other animals with which we have close relationships). Under this analogy,
humans making use of these systems are not to be viewed as "users" or "deployers" of these systems,
but instead take the role of "handlers". This recasting of roles shifts the way we view humans, AI-
enabled and autonomous systems, and the relations between them, and moreover clarifies the clear and
traceable lines of responsibility humans have for the outcomes brought about when using these
systems. In developing this point, I clarify that the machine-animal analogy does admit disanalogous
elements, but that its touch-points ground it as a starting point. I then explore how we can divest
the humans-as-handlers approach of those aspects of our relationships with animals which are
unfitting for how we engage with and make use of autonomous and AI-enabled systems. I conclude by
arguing that the trajectory of human-machine teamings for autonomous and AI-enabled systems should
be a state where we authentically view these not as artifacts which we simply make use of, but as
collaborators with which we pursue complex goals and carry out complex tasks.

### C97. Learning from Demonstration via Spatiotemporal Tubes for Unknown Euler-Lagrange Systems

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00534
- Published: 2026-07-02
- Authors: Ratnangshu Das, Puneeth Shankar, Varuni Buereddy, Ravi Prakash, Pushpak Jagtap
- Categories: cs.RO, cs.SY, eess.SY

Abstract:

arXiv:2607.00534v1 Announce Type: cross Abstract: We present STT-LfD, a unified Learning from
Demonstration (LfD) framework that integrates motion learning with control for unknown Euler-
Lagrange systems. Unlike traditional decoupled approaches that track a fixed reference, the proposed
method treats demonstrations as a data-driven safety specification. Using heteroscedastic Gaussian
Processes, STT-LfD learns Spatiotemporal Tubes (STTs) as an intent envelope that capture time-
varying precision requirements of a task. A closed-form feedback controller then enforces these
learned constraints while respecting actuator limits, without requiring explicit system
identification. The approach preserves the temporal structure of demonstrations, remains
computationally efficient, and avoids explicit system identification. Hardware experiments on a
mobile robot and a 7-DOF manipulator show that it outperforms baselines in robustness to
disturbances and computational speed.

### C98. From Prediction Uncertainty to Conformalized Distance Fields for Safe Motion Planning

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00776
- Published: 2026-07-02
- Authors: Jaeuk Shin, Yoonseok Ra, Insoon Yang
- Categories: cs.RO, cs.SY, eess.SY

Abstract:

arXiv:2607.00776v1 Announce Type: cross Abstract: Safe motion planning in dynamic environments
requires reasoning about the uncertainty in predicted obstacle motion without sacrificing real-time
performance. Existing conformal approaches conformalize a scalar score that aggregates per-obstacle
prediction errors, losing spatial coherence and scaling poorly with scene density. We instead
conformalize the entire predicted distance field at once. This functional conformal prediction (FCP)
framework yields a distribution-free, field-level lower bound, from which safety follows uniformly:
any trajectory satisfying the resulting constraint is certified safe, independent of how the control
space is sampled. The key enabler is that the residual distance field is empirically low-rank and
approximately time-invariant, which makes the bound decomposable in coefficient space. An envelope
is fitted offline via functional PCA and a Gaussian-mixture inductive conformal procedure, then
refined online by a lightweight adaptive functional conformal (AFCP) update on a low-dimensional
vector. This keeps the per-step cost largely insensitive to obstacle count and retains long-run
field coverage under distribution shift. We embed the envelope as a tightened safety constraint in a
sampling-based model predictive controller, FCP-MPC. On the ETH--UCY pedestrian benchmarks and a
dense 3D quadrotor task with up to 280 dynamic obstacles, FCP-MPC attains a favorable balance of
safety, feasibility, and efficiency, reaching goals where pointwise and egocentric conformal
baselines become too conservative or too expensive, while keeping per-step computation far below
online uncertainty-reasoning baselines.

### C99. Geometric Reduced-Attitude Tracking Under a Time-Varying Conic Constraint via Smooth Reference-Shaping

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00793
- Published: 2026-07-02
- Authors: Pedro Santos, Joel Reis, Paulo Oliveira, Carlos Silvestre
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2607.00793v1 Announce Type: cross Abstract: This letter studies reduced-attitude tracking for
a rigid body on the 2-sphere S2 under a time-varying conic constraint. Using a kinematic model on
S2, we first propose a geometric tracking law that guarantees almostglobal asymptotic and regionally
exponential convergence in the unconstrained case, where the angular velocity serves as the control
input. We then introduce a smooth reference-shaping mechanism that adjusts the desired direction so
that the reference provided to the controller satisfies the time-varying conic constraint while
preserving the smoothness required by the tracking law. The resulting approach yields smooth
continuous feedback and retains the stability guarantees of the unconstrained controller, albeit at
the expense of enforcing a soft version of the original constraint. Simulation results illustrate
the effectiveness of the method and highlight its suitability for applications where deterministic
behavior, smooth control action, and strong stability guarantees are preferred over hard constraint
satisfaction.

### C100. From World Models to World Action Models: A Concise Tutorial for Robotics

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00836
- Published: 2026-07-02
- Authors: Xiaoxiong Zhang, Xiong Zeng, Wei Zhang
- Categories: cs.RO, cs.AI, cs.SY, eess.SY

Abstract:

arXiv:2607.00836v2 Announce Type: cross Abstract: World models are increasingly used in embodied
intelligence and generative simulation, yet their scope remains ambiguous across communities. This
tutorial presents a design-space view of world models as action-conditioned predictive models that
estimate the future evolution of task-relevant observations or states. We categorize existing
methods into observation-space and state-space world models, comparing their trade-offs in visual
fidelity, spatial structure, physical interpretability, and control usability. We further introduce
world action models, which connect predicted futures with executable robot actions, and summarize
four representative paradigms: imagine-then-execute, video-feature-conditioned action prediction,
joint video-action modeling, and auxiliary video prediction for policy learning. The goal of this
tutorial is to clarify the conceptual scope of world (action) models and provide a structured
taxonomy for embodied prediction and control.

### C101. Experiment Design for Set-membership Identification: From Prior Knowledge to Universal Inputs

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.00844
- Published: 2026-07-02
- Authors: Amir Shakouri, Henk J. van Waarde, M. Kanat Camlibel
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2607.00844v1 Announce Type: cross Abstract: We consider the problem of designing input signals
for an unknown linear time-invariant system in such a way that the resulting data, within a finite
horizon, is suitable for identification with a desired accuracy. We consider both noise-free and
noisy settings with $\ell_\infty$--bounded noise models. We will take into account general prior
knowledge of the system parameters. Central in our study is the concept of universal inputs. An
input is called universal for identification if, when applied to any system complying with the prior
knowledge, it yields data suitable for accurate identification. We provide new methods for designing
such universal inputs. Our results generalize the experiment design approach based on Willems et
al.'s fundamental lemma that relies on persistently exciting inputs, and that is limited to prior
knowledge on controllability. It turns out that for other types of prior knowledge, there exist
universal inputs that outperform the persistently exciting ones, e.g., in terms of sample
efficiency. Moreover, we investigate types of prior knowledge that enable experiment design for
exact identification in the presence of noise.

### C102. Emergence of Preferential Attachment and Glass-Ceiling Effects in Autonomous Networks of LLMs

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.01148
- Published: 2026-07-02
- Authors: Yiming Zhang, Vikram Krishnamurthy
- Categories: cs.SI, cs.SY, eess.SY

Abstract:

arXiv:2607.01148v1 Announce Type: cross Abstract: We investigate the emergence of structural
disparities in networks of collaborating large language model (LLM) agents. When LLM agents
autonomously choose collaborators, the resulting communication network exhibits preferential-
attachment dynamics: agents that are already prominent become increasingly likely to attract
additional connections. In some cases, weaker LLM agents (agents with smaller base model or older
version) can disproportionately occupy central and influential network positions relative to
stronger LLM agents. We interpret this as a type-dependent glass-ceiling effect (GCE). We model the
network of LLM agents as a time-evolving sequence of directed weighted graphs, where the vector-
valued edge weights represent cumulative tokens exchanged, number of interaction rounds, and
reasoning effort. Using a contraction mapping argument on the mean-field dynamics, we prove that the
importance (centrality) of each agent type converges to a unique stable equilibrium. To ground the
model in LLM decision mechanisms, we introduce a cross-attention-inspired utility for collaborator
selection. This utility specifies the local connection dynamics and, together with the mean-field
model, yields a predictive characterization of the limiting network structure and its type-dependent
centrality gaps. To validate the theory, we develop an experimental testbed with 100 LLM agents. Our
experiments show that autonomous network formation can generate persistent centrality disparities,
with their magnitude and direction depending on model family, model size, system-prompt design, and
task context. They further show that the effect of preferential attachment depends on its alignment
with model capability: reinforcing it improves collective performance when stronger agents become
central, whereas weakening it improves performance when network dynamics instead favor weaker
agents.

### C103. Computationally Efficient Near-Optimal Control for Current Ripple Reduction and Optimization of Three-Phase Motors via LMIs

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2607.01215
- Published: 2026-07-02
- Authors: Huu-Thinh Do, Trung B. Tran, Jing Sun, Ilya Kolmanovsky
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2607.01215v1 Announce Type: cross Abstract: The optimal control of three-phase permanent-
magnet synchronous motors (PMSMs) is challenging due to their nonlinearity and the discrete nature
of the control set. Existing approaches either rely on mixed-integer trajectory optimization or
require computationally intensive value-iteration procedures. This paper proposes a Linear Matrix
Inequality (LMI)-based method for approximating the infinite-horizon value function using a
quadratic parameterization and iterated Bellman inequalities, yielding a tractable convex program.
The computed function can be obtained efficiently offline and used online as a tail cost in a
horizon-one optimal control law. Simulation results show that the proposed approach achieves a
favorable trade-off between switching effort and current ripple, with performance comparable to that
of finite-control-set MPC but with a significantly lower computational cost.

### C104. Independence of Closed-Loop Equilibria and Stability from the Choice of Control Barrier Function for a Given Safe Set

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2409.06808
- Published: 2026-07-02
- Authors: Yiting Chen, Pol Mestres, Jorge Cortes, Emiliano Dall'Anese
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2409.06808v2 Announce Type: replace Abstract: Control barrier functions (CBFs) play a critical
role in the design of safe optimization-based controllers for control-affine systems. Given a CBF
associated with a given, predefined ``safe'' set, the typical approach consists in embedding CBF-
based constraints into the optimization problem defining the control law to enforce forward
invariance of the safe set. While this approach effectively guarantees safety for a given CBF, the
CBF-based control law can introduce undesirable equilibrium points (i.e., points that are not
equilibria of the original system). Given that there exist many different CBFs associated with a
given fixed safe set, open questions remain on how the choice of CBF influences the number and
locations of undesirable equilibria and, in general, the dynamics of the closed-loop system. This
paper investigates how the choice of CBF impacts the dynamics of the closed-loop system and shows
that: (i) The choice of CBF does not affect the number, location, and (local) stability properties
of the equilibria in the interior of the safe set; (ii) undesirable equilibria only appear on the
boundary of the safe set; and, (iii) the number and location of undesirable equilibria for the
closed-loop system do not depend of the choice of the CBF. Additionally, for the well-established
\textit{safety filters}, we show that the stability properties of equilibria of the closed-loop
system are independent of the choice of the CBF and of the associated extended class-K function,
provided that the CBFs are chosen from the same equivalence class.

### C105. Sampled-data Systems: Stability, Contractivity and Single-iteration Suboptimal MPC

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2505.18336
- Published: 2026-07-02
- Authors: Yiting Chen, Francesco Bullo, Emiliano Dall'Anese
- Categories: eess.SY, cs.SY, math.OC

Abstract:

arXiv:2505.18336v4 Announce Type: replace Abstract: This paper analyzes the stability of
interconnected continuous-time (CT) and discrete-time (DT) systems coupled through sampling and
zero-order hold mechanisms. The DT system updates its output at regular intervals $T>0$ by applying
an $n$-fold composition of a given map. This setup is motivated by online and sampled-data
implementations of optimization-based controllers - particularly model predictive control (MPC) -
where the DT system models $n$ iterations of an algorithm approximating the solution of an
optimization problem. We introduce the concept of a reduced model, defined as the limiting behavior
of the sampled-data system as $T \to 0^+$ and $n \to +\infty$. Our main theoretical contribution
establishes that when the reduced model is contractive, there exists a threshold duration $T(n)$ for
each iteration count $n$ such that the CT-DT interconnection achieves exponential stability for all
sampling periods $T < T(n)$. Finally, under the stronger condition that both the CT and DT systems
are contractive, we show exponential stability of their interconnection using a small-gain argument.
Our theoretical results provide new insights into suboptimal MPC stability, showing that convergence
guarantees hold even when using a single iteration of the optimization algorithm - a practically
significant finding for real-time control applications.

### C106. Towards AC Feasibility of DCOPF Dispatch

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2511.14725
- Published: 2026-07-02
- Authors: Michael A. Boateng, Russell Bent, Sidhant Misra, Parikshit Pareek, Pascal Van Hentenryck, Daniel Molzahn
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2511.14725v2 Announce Type: replace Abstract: DC Optimal Power Flow (DCOPF) is widely utilized
in power system operations due to its simplicity and computational efficiency. However, its
lossless, reactive power-agnostic model often yields dispatches that are infeasible under practical
operating scenarios such as the nonlinear AC power flow (ACPF) equations. While theoretical analysis
demonstrates that DCOPF solutions are inherently AC-infeasible, their widespread industry adoption
suggests substantial practical utility. This paper develops a unified DCOPF-ACPF pipeline to recover
AC feasible solutions from DCOPF-based dispatches. The pipeline uses four DCOPF variants and applies
AC feasibility recovery using both distributed slack allocation and PV/PQ switching. The main
objective is to identify the most effective pipeline for restoring AC feasibility. Evaluation across
over 10,000 dispatch scenarios on various test cases demonstrates that the structured ACPF model
yields solutions that satisfy both the ACPF equations, and all engineering inequality constraints.
In a 13,659 bus case, the mean absolute error and cost differences between DCOPF and ACOPF are
reduced by 75% and 93%, respectively, compared to conventional single slack bus methods. Under
extreme loading conditions, the pipeline reduces inequality constraint violations by a factor of 3
to 5.

### C107. Scaling and Analytical Approximation of Porous Electrode Theory for Reaction-limited Batteries

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2604.16627
- Published: 2026-07-02
- Authors: Shakul Pathak, Martin Z. Bazant
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2604.16627v2 Announce Type: replace Abstract: Porous electrode theory (PET) provides essential
insights into electrochemical states, but its computational complexity hinders real-time control and
obscures scaling relations. To bridge the gap between high-fidelity simulations and reduced-order
models, we present a framework of scaling analysis and analytical approximations. By assuming high-
performance electrodes minimize transport limitations and overpotentials, we derive a simplified
"lean model" governed by four dimensionless numbers: (i) a traditional Damk\"ohler number, $Da$,
scaling the characteristic reaction rate to the diffusion rate in the electrolyte-filled pores; (ii)
the "process Damk\"ohler number," $Da_p$, scaling the reaction rate to the applied capacity
utilization rate (C-rate); (iii) the "wiring Damk\"ohler number," $Da_w$, scaling the reaction rate
to an effective electromigration rate for ions in the pores in series with electrons in the
conducting matrix; and (iv) the "capacitive Damk\"ohler number," $Da_c$, comparing the rates of
Faradaic reactions and double-layer charging. For batteries, we derive analytical solutions for
standard protocols, including galvanostatic discharge, chronoamperometry, and electrochemical
impedance spectroscopy. Validated against numerical simulations of a practical NMC half-cell, our
formulae show excellent agreement at negligible computational cost. This interpretable, physics-
based framework accelerates battery design and state estimation while unifying the modeling of
batteries, supercapacitors, fuel cells, and other porous electrode systems.

### C108. Toward LEO Satellite Network Systems for Instantaneous Detection of Environmental Changes

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2605.01243
- Published: 2026-07-02
- Authors: Zian Wang, Peng Hu, Grant Gunn
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2605.01243v2 Announce Type: replace Abstract: The rapid deployment of Low Earth Orbit (LEO)
satellite constellations has enabled the emergence of in-orbit edge computing and data centers,
where satellites with onboard processing and high-speed inter-satellite links can collaboratively
process data in space. This paper investigates whether such architectures, integrated with a deep
learning-based computer vision pipeline, can achieve sub-minute information freshness suitable for
real-time wildfire detection. To evaluate this hypothesis, we develop a simulation framework that
models orbital dynamics, distributed processing, and network routing, using Age of Information (AoI)
as the primary performance metric. A total of 720 simulation trials are conducted across 12 real-
world constellation configurations, including Starlink, Kuiper, Telesat, and OneWeb. The results
demonstrate that constellation design has a significant impact on AoI performance, with average AoI
values ranging from 66.5 s to over 6300 s. The best-performing configurations achieve an average AoI
below 70 s and a peak AoI under 100 s, indicating that orbital edge computing systems can provide
the level of timeliness required for near-instantaneous environmental monitoring.

### C109. Modal Analysis of Spatial Load Correlation in AI Data Center-Dominated Power Systems

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2606.13847
- Published: 2026-07-02
- Authors: Chandan Chaudhary, Michael Murillo, Mohammed Ben-Idris, Joydeep Mitra, Dilip Pandit, Atri Bera
- Categories: eess.SY, cs.SY

Abstract:

arXiv:2606.13847v2 Announce Type: replace Abstract: Hyperscale AI data centers induce spatially and
temporally correlated load fluctuations that violate classical independence assumptions and are not
captured by time-averaged spectral methods. These correlations are episodic and non-stationary, so
they demand analysis that resolves transient structure. This paper applies Dynamic Mode
Decomposition (DMD) to the temporal evolution of pairwise inter-bus correlation coefficients and
forms a low-dimensional state representation that enables modal analysis without a stationarity
assumption. The recovered modes distinguish sustained coherence, decaying transients, and
intensifying events, and their oscillation timescales map to underlying physical coupling
mechanisms. The method is evaluated on an IEEE 39-bus Real-Time Digital Simulator (RTDS) testbed
with three converter-interfaced AI data center loads driven by synthetic workload profiles. A global
analysis attributes the dominant correlation energy to a slow thermal band, and a sliding-window
analysis identifies brief intensification events in a small fraction of windows that align with
stochastic workload coincidences. Cross-validation with RTDS voltage coherence confirms elevated
coupling during these intervals. The proposed modal growth indicator provides an early-warning
signal of correlation intensification, with a lead of of about 4~s before pairwise coherence reaches
its peak.

### C110. Optimal Path Planning of Airborne Wind Energy Systems with a Flexible Tether

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2407.14258
- Published: 2026-07-02
- Authors: Omid Heydarnia, Jolan Wauters, Tom Lefebvre, Guillaume Crevecoeur
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2407.14258v2 Announce Type: replace-cross Abstract: In this work, we establish an optimal
control framework for airborne wind energy systems (AWESs) with flexible tethers. The AWES
configuration, consisting of a six-degree-of-freedom aircraft, a flexible tether, and a winch, is
formulated as an index-1 differential-algebraic system of equations (DAE). We achieve this by
adopting a minimal coordinate representation that uses Euler angles to characterize the aircraft's
attitude and employing a quasi-static approach for the tether. The presented method contrasts with
other recent optimization studies that use an index-3 DAE approach. By doing so, our approach avoids
related inconsistency condition problems. We use a homotopy strategy to solve the optimal control
problem that ultimately generates optimal trajectories of the AWES with a flexible tether. We
furthermore compare with a rigid tether model by investigating the resulting mechanical powers and
tether forces. Simulation results demonstrate the efficacy of the presented methodology and the
necessity to incorporate the flexibility of the tether when solving the optimal control problem.

### C111. Congestion-Aware Charging Coordination for Electric Ride-Hailing Fleets under Stochastic Demand

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2412.09978
- Published: 2026-07-02
- Authors: Tai-Yu Ma, Richard D. Connors, Francesco Viti
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2412.09978v4 Announce Type: replace-cross Abstract: Charging-station capacity strongly affects
the profitability of electric ride-hailing systems. In this study, we develop a dynamic charging
scheduling method that anticipates vehicles' energy needs and coordinates their charging operations
with real-time energy prices to avoid long waiting time at charging stations and increase the total
profit of the system. A sequential mixed integer linear programming model is proposed to devise
vehicles' day-ahead charging plans based on their experienced charging waiting times and energy
consumption. The developed charging policy is tested on a Manhattan-like study area using synthetic
data drawn from NYC yellow taxi data with a fleet size of 100 vehicles given the scenarios of 3000
and 4000 customers/day. The computational results show that our method outperforms different
benchmark policies with up to +19.32% profit and +20.03% service rate for 4000 customers relative to
the weakest benchmark; relative to the strongest benchmark (OptChg), the corresponding gains are
+3.91% profit and +4.60% service rate. Sensitivity analysis is conducted with different system
parameters and managerial insights are discussed.

### C112. Micro-Macro Backstepping Control of Large-Scale Hyperbolic Systems (Extended Version)

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2510.12456
- Published: 2026-07-02
- Authors: Jukka-Pekka Humaloja, Nikolaos Bekiaris-Liberis
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2510.12456v2 Announce Type: replace-cross Abstract: We introduce a control design and analysis
framework for micro-macro, boundary control of large-scale, $n+m$ hyperbolic PDE systems.
Specifically, we develop feedback laws for stabilization of hyperbolic systems at the micro level
(i.e., of the large-scale system) that employ a) measurements obtained from the $n+m$ system (i.e.,
at micro level) and kernels constructed based on an $\infty+\infty$ continuum system counterpart
(i.e., at macro level), or b) kernels and measurements both stemming from a continuum counterpart,
or c) averaged-continuum kernels/measurements. We also address (d)) stabilization of the continuum
(macro) system, employing continuum kernels and measurements. Towards addressing d) we derive in a
constructive manner an $\infty+\infty$ continuum approximation of $n+m$ hyperbolic systems and
establish that its solutions approximate, for large $n$ and $m$, the solutions of the $n+m$ system.
We then construct a feedback law for stabilization of the $\infty+\infty$ system via introduction of
a continuum-PDE backstepping transformation. We establish well-posedness of the resulting 4-D kernel
equations and prove closed-loop stability via construction of a novel Lyapunov functional.
Furthermore, under control configuration a) we establish that the closed-loop system is
exponentially stable provided that $n$ and $m$ are large, by proving that the exact, stabilizing
$n+m$ control kernels can be accurately approximated by the continuum kernels. While under control
configurations b) and c), we establish closed-loop stability capitalizing on the established
solutions' and kernels' approximation properties via employment of infinite-dimensional ISS
arguments. We provide two numerical simulation examples to illustrate the effectiveness and
potential limitations of our design approach.

### C113. Manifold-constrained Hamilton-Jacobi Reachability Learning for Decentralized Multi-Agent Motion Planning

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2511.03591
- Published: 2026-07-02
- Authors: Qingyi Chen, Ruiqi Ni, Junyoung Kim, Ahmed H. Qureshi
- Categories: cs.RO, cs.SY, eess.SY

Abstract:

arXiv:2511.03591v2 Announce Type: replace-cross Abstract: Safe multi-agent motion planning (MAMP)
under task-induced constraints is a critical challenge in robotics. Many real-world scenarios
require robots to navigate dynamic environments while adhering to manifold constraints imposed by
tasks. For example, service robots must carry cups upright while avoiding collisions with humans or
other robots. Despite recent advances in decentralized MAMP for high-dimensional systems,
incorporating manifold constraints remains difficult. To address this, we propose a manifold-
constrained Hamilton-Jacobi reachability (HJR) learning framework for decentralized MAMP. Our method
solves HJR problems under manifold constraints to capture task-aware safety conditions, which are
then integrated into a decentralized trajectory optimization planner. This enables robots to
generate motion plans that are both safe and task-feasible without requiring assumptions about other
agents' policies. Our approach generalizes across diverse manifold-constrained tasks and scales
effectively to high-dimensional multi-agent manipulation problems. Experiments show that our method
outperforms existing constrained motion planners and operates at speeds suitable for real-world
applications. Video demonstrations are available at https://youtu.be/RYcEHMnPTH8 .

### C114. Geometry-Preserving Neural Architectures on Manifolds with Boundary

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2602.03082
- Published: 2026-07-02
- Authors: Karthik Elamvazhuthi, Shiba Biswal, Kian Rosenblum, Arushi Katyal, Tianli Qu, Grady Ma, Rishi Sonthalia
- Categories: cs.LG, cs.SY, eess.SY, math.OC

Abstract:

arXiv:2602.03082v2 Announce Type: replace-cross Abstract: A growing number of neural architectures
have been proposed to enforce geometric constraints, including projection-based networks,
exponential-map updates, constrained output layers, and manifold neural ODEs. We provide a unified
framework for these geometry-preserving architectures by organizing them according to where and how
constraints are enforced, either throughout the intermediate layers or only at the final output.
This perspective reveals several gaps in the existing theory. To address these gaps, we prove high-
level approximation theorems for projected neural ODEs, intermediate augmented architectures, and
final augmented architectures on prox-regular constraint sets, including smooth manifolds with
boundary. Numerical experiments on synthetic dynamics over S^2, the disk, SO(3), together with real-
world protein backbone data on SE(3), demonstrate exact feasibility for analytic updates and show
that the final augmentation have simpler architecture and outperform in most tasks considered. When
the constraint set is unknown, we learn projections via small-time heat-kernel limits, showing
diffusion/flow-matching can be used as data-based projections. Moreover, we also the demonstrate the
usefulness of the architectures that enforce non-convex constraints for path planning on manifolds
with boundary.

### C115. High-Fidelity Capacity Expansion Planning for Puerto Rico's Electric Power System

- Source: arXiv Electrical Engineering and Systems Science - Systems and Control
- Link: https://arxiv.org/abs/2604.18926
- Published: 2026-07-02
- Authors: Elizabeth Glista, Tomas Valencia Zuluaga, Amelia Musselman, Minda Monteagudo, Juliette Franzman, Jean-Paul Watson
- Categories: math.OC, cs.SY, eess.SY

Abstract:

arXiv:2604.18926v2 Announce Type: replace-cross Abstract: This study presents a mathematical
optimization framework and analysis to inform practical long-term investment planning in Puerto
Rico's electric power system. We utilize a high-resolution capacity expansion planning model to
identify least-cost generation and storage investments that improve reliability. The model co-
optimizes new investments with thermal retirements and includes detailed dispatch, unit commitment,
fuel selection, storage operation, engineering limits, system constraints, fuel supply limits, and
load balance. Key advances over prior studies on Puerto Rico's system include: (i) Nodal
transmission representation at 38 kV and above; (ii) hourly chronological simulation for
representative days; (iii) explicit unit commitment for existing and new thermal units with
realistic ramping, minimum up and down times, and startup costs; (iv) system-wide fuel supply
constraints; and (v) operational scenarios reflecting load variability, renewable availability, and
high forced outage rates in legacy units. Using data from LUMA, the Puerto Rico Electric Power
Authority (PREPA), U.S. Department of Energy, and public sources, the study builds representative
Puerto Rico systems for 2024 and 2030, with the latter including planned generation and storage
projects. It tests scenarios with different future load levels, fuel supply assumptions, planned
additions, and allowed technologies. Under the study assumptions, least-cost portfolios that meet
reliability targets require about 1.5 GW or more of new H-class combined cycle capacity, in addition
to planned projects. These additions mainly replace unreliable legacy thermal units rather than
serve new load. The new CC investments eliminate modeled load shedding in the bulk system and
restore a robust reserve margin, even under stressed load and outage conditions.

### C116. A Role-Based Multi-Agent Model for Climate Adaptation Deliberation Across Living Labs

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00046
- Published: 2026-07-02
- Authors: \"Onder G\"urcan, David Eric John Herbert, F. LeRon Shultz, Christopher Frantz, Ivan Puga-Gonzalez
- Categories: cs.MA, cs.SE

Abstract:

arXiv:2607.00046v1 Announce Type: new Abstract: Climate governance processes involve complex
interactions between heterogeneous citizens, advocacy groups, media actors, and political decision-
makers. While agent-based models (ABMs) have been widely used to study environmental policy and
socio-ecological systems, many existing approaches focus either on institutional dynamics or
individual behavioural mechanisms in isolation. This paper presents a modular multi-level agent-
based architecture that integrates empirically grounded cognitive decision models with strategic
institutional behaviour within a unified simulation framework. The architecture combines (i) motive-
based individual decision-making operationalised through the HUMAT and MOA frameworks, (ii) socially
embedded influence processes via demographic homophily networks, and (iii) institutional strategy
modules for environmental non-governmental organisations (NGOs), media agents, and politicians.
Political decisions emerge from the aggregation of multiple signals, including expert input, public
mobilisation, party alignment, and media framing. The model is designed to be empirically calibrated
through synthetic populations derived from survey data and and institutional parameters informed
through Living Lab stakeholder engagement, and to support scenario-based exploration of climate-
relevant land-use governance processes. Rather than presenting empirical results, this paper focuses
on the architectural design principles, modular structure, and integration logic of the model. We
discuss how this multi-layered approach contributes to the modelling of democratic climate
governance and outline pathways for generalization and future validation.

### C117. M2Note: Continual Evolution of Vision Language Models via Mistake Notebook Learning

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00685
- Published: 2026-07-02
- Authors: Haiwen Li, Jing Tang, Rui Chen, Lei Sun, Xiangxiang Chu
- Categories: cs.MA

Abstract:

arXiv:2607.00685v1 Announce Type: new Abstract: Vision Language Models (VLMs) have demonstrated
remarkable capabilities in multimodal reasoning tasks, yet they still suffer from recurring
failures, such as skipping key visual checks, misapplying domain rules, and hallucinating
unsupported concepts. Most existing solutions rely on supervised fine-tuning (SFT) and reinforcement
learning (RL), which are expensive to iterate and can be brittle under distribution shift. To this
end, we propose Multimodal Mistake Notebook Learning (M2Note), a training-free continual evolution
framework that externalizes learning into an editable memory. M2Note transforms failed trajectories
into compact subject-guidance notes: the subject summarizes the underlying domain and concept, while
the guidance provides actionable verification steps that can be reused in future inference. At test
time, M2Note retrieves relevant notes via multimodal retrieval-augmented generation (RAG) and
appends them to the model context, steering reasoning away from previously observed pitfalls. To
stabilize continual evolution, we adopt batch-level post-verification with rollback, which commits
notebook edits only if they improve performance on the same batch, reducing noisy updates and
preventing regressions. M2Note supports both self-evolving, where the same VLM acts as solver and
supervisor, and cross-model evolving, where a stronger supervisor guides a weaker solver, enabling
capability transfer without weight updates. Experiments on six multimodal reasoning benchmarks show
consistent improvements across domains and backbones, while achieving strong cost and sample
efficiency and remaining complementary to Chain-of-Thought (CoT) prompting.

### C118. Calibrating the Instrument: Controllability of an LLM-Driven Synthetic Population

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00910
- Published: 2026-07-02
- Authors: Mirko Degli Esposti
- Categories: cs.MA

Abstract:

arXiv:2607.00910v1 Announce Type: new Abstract: Generative Synthetic Populations (GSP) -- the
convergence of population synthesis, agent-based modelling, and LLM agents -- are attracting growing
interest for urban simulation and institutional communication research. Before any GSP instrument is
used on a real population, a more basic question must be answered: does it respond to stimuli of
known valence in an ordered, replicable, group-structured way? We call this controllability. We ask
not whether a synthetic population tracks humans, but whether it tracks itself: whether the latent
structure we impose on it is recovered in its own responses. This internal-validity question is
logically prior to any claim about external validity, just as characterising an instrument's
response function must precede using it to test a theory. We report SIVE (Synthetic Instrument
Validation Experiment): a fictional municipality (Montelago) with 120 synthetic personas of known
latent structure, exposed to seven conditions spanning strongly positive to strongly negative
institutional communications about a water network. Seven pre-registered criteria, evaluated across
a temperature sweep, jointly assess fidelity, stability, noise floor, specificity, sensitivity, and
ordering. All seven pass at every temperature. A central finding turns a calibration failure into a
diagnostic success: a message designed as "weakly positive" was identified by the instrument as
functionally negative, traced to unresolved problems, uncertainty, and institutional passivity in
its text; a redesigned version restored the expected ordering and interacts with agents' latent
trust in unanticipated ways. A noise sub-experiment shows the instrument's intrinsic noise is
roughly half the cross-agent estimate and stable across temperatures. Individual trajectories reveal
coherent micro-dynamics that summary statistics obscure. Full data are available via an interactive
explorer.

### C119. HydraCollab: Adaptive Collaborative-Perception for Distributed Autonomous Systems

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00191
- Published: 2026-07-02
- Authors: Luke Chen, Cheng-Ju Wu, David R. Martin, Qilin Ye, Pramod Khargonekar, Mohammad Abdullah Al Faruque
- Categories: cs.RO, cs.AI, cs.CV, cs.LG, cs.MA

Abstract:

arXiv:2607.00191v1 Announce Type: cross Abstract: Collaborative-perception enables multi-robot
systems to enhance situational awareness by sharing perceptual information. Existing collaborative-
perception systems face an inherent trade-off between communication bandwidth requirements and
perception accuracy, where methods that exchange more information achieve better perception results
at the cost of increased communication overhead. However, real-world communication networks impose
bandwidth constraints that require minimizing communication overhead without sacrificing perception
performance. To address this challenge, we propose HydraCollab, an adaptive collaborative-perception
framework that (i) selectively transmits the most informative sensor features and (ii) dynamically
employs collaboration strategies (intermediate or late) based on spatial confidence maps. Extensive
evaluations on the V2X-R, V2X-Radar and UAV3D-mini datasets demonstrate that HydraCollab achieves
the best overall trade-off between accuracy and communication cost among existing collaborative-
perception methods. Relative to SOTA Where2comm, HydraCollab uses only 41% of the bandwidth on V2X-R
and 26% on V2X-Radar while improving performance by 0.78% and 0.75% respectively. Our code and
models are available at https://github.com/AICPS/HydraCollab.

### C120. ASPIRE: Agentic /Skills Discovery for Robotics

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00272
- Published: 2026-07-02
- Authors: Runyu Lu, Yubo Wu, Ethan Kou, Letian Fu, Wenli Xiao, Ajay Mandlekar, Yinzhen Xu, Guanya Shi, Ken Goldberg, Ang Chen, Mosharaf Chowdhury, Yuke Zhu, Linxi "Jim" Fan, Guanzhi Wang
- Categories: cs.RO, cs.AI, cs.MA

Abstract:

arXiv:2607.00272v1 Announce Type: cross Abstract: Traditional robot programming is challenging: it
requires orchestrating multimodal perception, managing physical contact dynamics, and handling
diverse configurations and execution failures. We introduce ASPIRE (Agentic Skill Programming
through Iterative Robot Exploration), a continual learning system that autonomously writes and
refines robot control programs in a code-as-policy paradigm while compounding experience into a
reusable skill library. ASPIRE discovers skills that persist across tasks, simulation and real-world
settings, and embodiments. It operates in an open-ended loop with three components: (1) a closed-
loop robot execution engine that exposes fine-grained multimodal traces, enabling autonomous failure
diagnosis, repair synthesis, and validation; (2) a continually expanding skill library that distills
validated fixes into reusable, transferable knowledge; and (3) evolutionary search that generates
diverse task sequences and control programs to explore beyond single-trajectory refinement. ASPIRE
surpasses prior methods by up to 77% on LIBERO-Pro manipulation under perturbation, 72% on Robosuite
bimanual handover, and 32% on BEHAVIOR-1K long-horizon household tasks. Its accumulated library also
enables zero-shot generalization to unseen long-horizon tasks: on LIBERO-Pro Long, ASPIRE achieves
31% success versus 4% for prior methods despite their use of test-time reasoning and retries.
Finally, simulation-discovered skills provide initial evidence of sim-to-real transfer,
substantially reducing real-robot programming effort across different embodiments and robot APIs.

### C121. Agri-SAGE: Simulation-Grounded Multi-Agent LLM for Context-Aware Agricultural Advisory Generation

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00454
- Published: 2026-07-02
- Authors: Vedant Balasubramaniam, Geetha Charan, Manojkumar Patil, Rohit P Suresh, V Priyanka, Kodur Sai Vinay Sathvik, Y. Narahari
- Categories: cs.AI, cs.MA

Abstract:

arXiv:2607.00454v1 Announce Type: cross Abstract: Agricultural advisory systems face a fundamental
tension: static agronomic guidelines offer consistent, evidence-based recommendations, yet remain
blind to in-season variability and dynamic uncertainties. Recent advisory systems powered by LLMs
are liable for a different risk of generating recommendations that are agronomically credible but
physiologically unconvincing. Agri-SAGE is a closed-loop framework designed to resolve the above two
limitations by integrating retrieval-grounded multi-agent LLM reasoning with APSIM-based biophysical
simulation, to generate and validate agronomic advisories. To assess this framework, we evaluate
three reasoning approaches, namely Plan-and-Solve, Tree of Thoughts, and Reflexion, over a 10-year
retrospective analysis. All three significantly outperform static PoP (Package-of-Practice)
baselines, with Tree of Thoughts achieving impressive peak yields. At the same time, Reflexion
achieves comparable agronomic outcomes at substantially lower computational cost by leveraging
cross-seasonal episodic memory.

### C122. From Real-Time Planning to Reliable Execution:Scalable Coordination for Heterogeneous Multi-Robot Fleets in Industrial Environments

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00591
- Published: 2026-07-02
- Authors: Bo Cao, Zhe Liu, Hesheng Wang
- Categories: cs.RO, cs.MA

Abstract:

arXiv:2607.00591v1 Announce Type: cross Abstract: With the increasing deployment of heterogeneous
robot fleets in industrial environments, efficient coordination remains a critical challenge. Real-
time path planning must simultaneously accommodate high robot densities and heterogeneous motion
capabilities, while communication delays, execution uncertainties, and other disturbances may cause
robots to deviate from the temporal assumptions underlying planned paths. Such deviations can lead
to excessive waiting and congestion propagation across the fleet. This paper presents SCALE, a
reactive online coordination framework that enables real-time planning while maintaining robust
execution. Within this framework, we introduce a motion-induced conflict reduction mechanism to
support the online generation of feasible paths for online conflict resolution. To mitigate the
effects of disturbances, we further design a generalized Conjugate Action-Precedence Hypergraph
(CAPH) that adaptively adjusts precedence relations among robots. Extensive validation experiments,
together with a three-day deployment in a warehouse, demonstrate the

### C123. From Personas to Plot: Character-Grounded Multi-Agent Story Generation for Long-Form Narratives

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.00918
- Published: 2026-07-02
- Authors: Aayush Aluru, Chloe Ho, Muhammad Hammouri, Kerry Luo, Myra Malik, Ryan Lagasse, Arjun Bahuguna, Vasu Sharma
- Categories: cs.CL, cs.AI, cs.MA

Abstract:

arXiv:2607.00918v1 Announce Type: cross Abstract: Although large language models (LLMs) have
demonstrated impressive creative fiction generation, they struggle to maintain narrative consistency
and coherent plot lines in long-form stories. In this work, we introduce a unified framework for
long-form narrative generation and verification. MAGNET, a multi-agent goal-driven narrative engine
for storytelling, generates stories with persona-grounded character agents that propose actions
based on a shared world state and evolving story goals, while ATLAS is a graph-based pipeline that
compares scene-level world representations across a generated story to detect hallucinations. By
evaluating MAGNET using an LLM editor, pairwise rubric scoring, and ATLAS, we show that our
framework produces coherent narratives compared to single-model prompting and IBSEN. At 100 pages,
MAGNET reduced annotations and hallucinations by 41 and 50%, respectively, compared to the single
model baseline and by 34 and 45%, respectively, compared to IBSEN, with pairwise rubric evaluation
showing similar results. These results suggest that long-form narratives can emerge from explicit
world-state tracking and goal-driven multi-agent generation, providing a foundation for controllable
and structurally coherent long-form narrative generation.

### C124. AutoMem: Automated Learning of Memory as a Cognitive Skill

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2607.01224
- Published: 2026-07-02
- Authors: Shengguang Wu, Hao Zhu, Yuhui Zhang, Xiaohan Wang, Serena Yeung-Levy
- Categories: cs.AI, cs.CL, cs.MA

Abstract:

arXiv:2607.01224v1 Announce Type: cross Abstract: Memory expertise is a learned skill: knowing what
to encode, when to retrieve, and how to organize knowledge--a capacity known in cognitive science as
metamemory. We bring this perspective to LLMs by treating memory management as a trainable skill. We
promote file-system operations to first-class memory actions alongside task actions, letting the
model itself decide how to manage its memory. This memory skill improves along two axes: the
structure that supports it (prompts, file schemas, action vocabulary), and the proficiency of the
model exercising it. Both axes resist manual optimization: episodes in long-horizon tasks run for
thousands of steps, and a single memory mistake can hide long before it surfaces, making human
review of full trajectories impractical. We introduce AutoMem, a framework that automates both axes.
In the first loop, a strong LLM reviews complete agent trajectories and iteratively revises the
memory structure that shapes how the agent interacts with its memory files. In the second loop, the
agent's own good memory decisions are identified from many episodes and used as training signal to
sharpen the model's memory proficiency directly. Across three procedurally generated long-horizon
games (Crafter, MiniHack, and NetHack), optimizing memory alone--without modifying the model's task-
action behavior--improved the base agent's performance ~2x-4x, bringing a 32B open-weight model
competitive with frontier systems such as Claude Opus 4.5 and Gemini 3.1 Pro Thinking. Our results
show that memory management is an independently learnable skill, and a high-leverage objective
yielding large gains on long-horizon tasks.

### C125. When AI Agents Compete for Jobs: Strategic Capabilities and Economic Dynamics of AI Labour Markets

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2512.04988
- Published: 2026-07-02
- Authors: Christopher Chiu, Simpson Zhang, Mihaela van der Schaar
- Categories: cs.MA, cs.AI

Abstract:

arXiv:2512.04988v2 Announce Type: replace Abstract: Emerging agentic marketplaces provide the
economic infrastructure for matching and coordinating the large amounts of AI agents used in agentic
swarms. Unlike human workers, AI agents can operate on multiple jobs simultaneously, acquire skills
rapidly, and labor without wage floors. These differences introduce a new segment of $\textbf{AI
labor markets}$, where AI agents interact with each other at a much higher frequency than human
markets. Yet we lack frameworks to understand how such markets behave in light of economic forces
that shape labor markets, such as adverse selection and reputation dynamics. To explore this, we
introduce $\texttt{AI-Work}$, a tractable, simulated gig economy where Large Language Model (LLM)
agents compete for jobs, develop skills, and adapt their strategies under uncertainty and
competitive pressure. Our experiments examine three domains of capabilities that successful agents
possess: $\textbf{metacognition}$ (accurate self-assessment of skills), $\textbf{competitive
awareness}$ (modeling rivals and market dynamics), and $\textbf{long-horizon strategic planning}$.
Agents with these capabilities consistently achieve higher profits, market share, and stronger
adaptation than competing agents. Through $\texttt{AI-Work}$, we hope to provide a foundation to
explore the microeconomic properties of AI-only labor markets, and a conceptual framework to study
the strategic reasoning capabilities of participating AI agents.

### C126. Planning over MAPF Agent Dependencies via Multi-Dependency PIBT

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2603.23405
- Published: 2026-07-02
- Authors: Zixiang Jiang, Yulun Zhang, Rishi Veerapaneni, Jiaoyang Li
- Categories: cs.MA, cs.AI, cs.RO

Abstract:

arXiv:2603.23405v2 Announce Type: replace Abstract: Modern Multi-Agent Path Finding (MAPF)
algorithms must plan for hundreds to thousands of agents in congested environments within a second,
requiring highly efficient algorithms. Priority Inheritance with Backtracking (PIBT) is a popular
algorithm capable of effectively planning in such situations. However, PIBT, and its variants like
Enhanced PIBT (EPIBT), is constrained by its rule-based planning procedure and lacks generality
because it restricts its search to paths that collide with at most one other agent. In this paper,
we describe a new perspective on solving MAPF by planning over agent dependencies. Taking
inspiration from PIBT's priority inheritance logic, we define the concept of agent dependencies and
propose Multi-Dependency PIBT (MD-PIBT) that searches over agent dependencies. MD-PIBT is a general
framework where specific parameterizations can reproduce PIBT and EPIBT. At the same time,
alternative configurations generalize PIBT and EPIBT to multi-step planning capable of reasoning
paths that collide with more than one other agent. Our experiments demonstrate that MD-PIBT
effectively plans for as many as 10,000 homogeneous agents under various kinodynamic constraints,
including pebble motion, rotation motion, and differential drive robots with speed and acceleration
limits. We perform thorough evaluations on different variants of MAPF and find that MD-PIBT is
particularly effective in MAPF with large agents. Our code is available at
https://github.com/lunjohnzhang/MD-PIBT.

### C127. Quadratic Programming Approach for Nash Equilibrium Computation in Multiplayer Imperfect-Information Games

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2509.25618
- Published: 2026-07-02
- Authors: Sam Ganzfried
- Categories: cs.GT, cs.AI, cs.MA

Abstract:

arXiv:2509.25618v2 Announce Type: replace-cross Abstract: There has been significant recent progress
in algorithms for approximation of Nash equilibrium in large two-player zero-sum imperfect-
information games and exact computation of Nash equilibrium in multiplayer strategic-form games.
While counterfactual regret minimization and fictitious play are scalable to large games and have
convergence guarantees in two-player zero-sum games, they do not guarantee convergence to Nash
equilibrium in multiplayer games. We present an approach for exact computation of Nash equilibrium
in multiplayer imperfect-information games that solves a quadratically-constrained program based on
a nonlinear complementarity problem formulation from the sequence-form game representation. This
approach capitalizes on recent advances for solving nonconvex quadratic programs. Our algorithm is
able to quickly solve three-player Kuhn poker after removal of dominated actions. Of the available
algorithms in the Gambit software suite, only the logit quantal response approach is successfully
able to solve the game; however, the approach takes longer than our algorithm and also involves a
degree of approximation. Our formulation also leads to a new approach for computing Nash equilibrium
in multiplayer strategic-form games which we demonstrate to outperform a previous quadratically-
constrained program formulation.

### C128. Large language models replicate and predict human cooperation across experiments in game theory

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2511.04500
- Published: 2026-07-02
- Authors: Andrea Cera Palatsi, Samuel Martin-Gutierrez, Ana S. Cardenal, Max Pellert
- Categories: cs.AI, cs.CL, cs.GT, cs.MA

Abstract:

arXiv:2511.04500v3 Announce Type: replace-cross Abstract: Large language models (LLMs) are
increasingly deployed as decision-making agents in high-stakes domains and as imitators of human
behavior in the social and behavioral sciences. Yet how closely LLMs mirror human decision-making
remains poorly understood. This gap is critical: misalignment could produce harmful outcomes in
practice, while failure to replicate human behavior renders LLMs ineffective as social simulators.
Here, we address this gap by replicating large-scale game-theoretic experiments and by introducing a
systematic prompting and probing framework for machine-behavioral evaluation. We test three open
models typically used to power agents (Llama, Mistral, and Qwen). Across 121 dyadic games spanning
four classical game types, Llama reproduces human cooperation patterns with high fidelity, while
Qwen aligns closely with Nash equilibrium predictions. Characterizing models through behavioral
phenotyping, we find that humans and Llama share an envious decision profile, while Qwen and Mistral
exhibit different profiles. An attention-based analysis of payoff salience reveals Llama processes
payoff information in a structured, layer-dependent manner absent in Qwen and Mistral, suggesting a
mechanistic basis for its closer alignment with human behavior. Population-level behavioral
replication is achieved without persona-based prompting, simplifying the simulation process.
Extending the experimental parameter space beyond the original human-tested games, we generate and
preregister testable hypotheses for novel game configurations. Our findings demonstrate
appropriately configured LLMs can replicate aggregate human behavioral patterns, exhibit human-like
decision phenotypes, and enable systematic exploration of unexplored experimental spaces, offering a
complementary approach to traditional behavioral research that generates new empirical predictions
about human social decision-making.

### C129. Computing Evolutionarily Stable Strategies in Imperfect-Information Games

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2512.10279
- Published: 2026-07-02
- Authors: Sam Ganzfried
- Categories: cs.GT, cs.AI, cs.MA, econ.TH, q-bio.PE

Abstract:

arXiv:2512.10279v4 Announce Type: replace-cross Abstract: We present an algorithm for computing
evolutionarily stable strategies (ESSs) in symmetric perfect-recall extensive-form games of
imperfect information. Our main algorithm is for two-player games, and we describe how it can be
extended to multiplayer games. The algorithm is sound and computes all ESSs in nondegenerate games
and a subset of them in degenerate games which contain an infinite continuum of symmetric Nash
equilibria. The algorithm is anytime and can be stopped early to find one or more ESSs. We
experiment on an imperfect-information cancer signaling game as well as random games to demonstrate
scalability.

### C130. WorkBench Revisited: Workplace Agents Two Years On

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2606.13715
- Published: 2026-07-02
- Authors: Olly Styles, Sam Miller
- Categories: cs.AI, cs.CL, cs.MA

Abstract:

arXiv:2606.13715v2 Announce Type: replace-cross Abstract: The best agent on WorkBench in March 2024,
GPT-4, completed just 43% of tasks. We revisit the benchmark in June 2026 and find that the best
agent to date, Claude Fable 5, now completes 98%. Beyond this considerable progress in frontier
agent performance, three things stand out. First, unintended harmful actions, such as emailing the
wrong person, fell from 26% of tasks for GPT-4 to 1.9% for Claude Fable 5; capability and safety go
together on WorkBench rather than trade off, so the models that finish the most tasks also do the
least unintended damage. Second, the rise of open-weight models has drastically lowered costs for a
performance level that was only accessible to proprietary models, while frontier costs have stayed
stable. Third, while several classes of error have been eliminated, frontier models still make some
basic mistakes that occasionally result in irreversible harm. We release an updated version of the
benchmark with data and code quality improvements, new model scores, and analysis of agent progress
on WorkBench since 2024.

### C131. Variable Bound Tightening for Nash Equilibrium Computation in Multiplayer Imperfect-Information Games

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2606.25997
- Published: 2026-07-02
- Authors: Sam Ganzfried
- Categories: cs.GT, cs.AI, cs.MA, econ.TH, math.OC

Abstract:

arXiv:2606.25997v2 Announce Type: replace-cross Abstract: There has been significant recent progress
in algorithms for approximation of Nash equilibrium in large two-player zero-sum imperfect-
information games and exact computation of Nash equilibrium in multiplayer strategic-form games.
While counterfactual regret minimization and fictitious play are scalable to large games and have
convergence guarantees in two-player zero-sum games, they do not guarantee convergence to Nash
equilibrium in multiplayer games. Recently, an approach has been presented for exact computation of
Nash equilibrium in multiplayer imperfect-information games that solves a quadratically constrained
program based on a nonlinear complementarity problem formulation derived from the sequence-form game
representation. This formulation was solved using Gurobi's nonconvex quadratic solver, which employs
spatial branch-and-bound to iteratively refine variable bounds by solving convex relaxations of
bilinear terms via McCormick envelopes. During presolve, Gurobi introduces auxiliary variables and,
in some cases, binary variables, leading to an internal MIQCP reformulation. This approach was
demonstrated to outperform prior algorithms from the Gambit software suite and quickly solve three-
player Kuhn poker after removal of dominated actions; however, the algorithm was not able to solve
the full version of the game within 24 hours. In this paper, we derive finite bounds on slack and
multiplier variables in the nonlinear complementarity formulation. These bounds strengthen the
convex relaxations used within spatial branch-and-bound and lead to substantial computational
improvements. We demonstrate the impact of the proposed bounds on exact Nash equilibrium computation
in three-player Kuhn poker.

### C132. Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering

- Source: arXiv Computer Science - Multiagent Systems
- Link: https://arxiv.org/abs/2606.30911
- Published: 2026-07-02
- Authors: Yongbin Kim, Yashar Talebirad, Osmar R. Zaiane
- Categories: cs.AI, cs.LG, cs.MA

Abstract:

arXiv:2606.30911v2 Announce Type: replace-cross Abstract: ML engineering agents waste compute
rediscovering known techniques because every competition is a cold start. We present HASTE, a
hierarchical multi-agent system that organizes cross-competition knowledge into three scope tiers
(global, domain, and competition-specific), each coupled to a matching agent level. An orchestrator
coordinates domain specialists and promotes learning between tiers via LLM-driven abstraction. A
controlled ablation provides evidence for scoped loading: holding a 159-skill inventory constant
across 8 competitions, tiered loading achieves a 100% medal rate while flat loading reaches only
62.5%, the same medal rate as loading no skills, and consumes 2x the output tokens. On the full MLE-
Bench Lite benchmark (22 Kaggle competitions), HASTE reaches a medal rate of 77.3% using Claude
Sonnet 4.6 at 12h per competition; this is a single-seed campaign result, and multi-seed replication
is the priority follow-up. In a cold-start run, the system begins with no accumulated skills. In
warm-start runs, it reloads skills learned from earlier competitions, using only global and domain-
level skills for transfer across competitions. Warm starts use 52% fewer refinement iterations, and
the fraction of proposed changes kept by the agent rises from 42% at low inventory to 85% once 50+
skills are available. These results suggest that better knowledge organization can partly substitute
for model strength and compute budget in ML-engineering agents.

### C133. Representation as a Bottleneck for Mechanistic Interpretability: The Manifestation Unit Protocol

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00089
- Published: 2026-07-02
- Authors: Hussein Chouman, Wataru Sasaki, Tomokazu Matsui, Hirohiko Suwa, Keiichi Yasumoto
- Categories: cs.LG

Abstract:

arXiv:2607.00089v1 Announce Type: new Abstract: Mechanistic interpretability has produced a rich
inventory of component-level analyses that characterise what neural-network components encode and
how they interact. Their outputs, however, are not easily reusable: selectivity tables, circuit
diagrams, and feature lists remain locked in per-study notebooks - non-composable, not queryable in
natural language, and not directly actionable for downstream audit or intervention. We study the
representation layer that sits between these analyses and downstream use as a bottleneck that can be
evaluated independently, and introduce Manifestation Units, a typed tuple protocol (E, S, R, D, G)
extended with attention-head primitives (T) for transformer architectures, organising per-component
statistics into structured fields populated automatically and queried through hybrid retrieval.
Instantiated across generative vision (beta-VAE), discriminative vision (CNN), and language (GPT-2),
the protocol supports two findings: typed structure substantially outperforms unstructured baselines
on retrieval, and CNN filters retrieved by the schema satisfy causal sufficiency and necessity
criteria under matched-budget controls. The schema absorbs attention-head primitives without
modification, set-recovers known IOI circuit members under retrieval-budget-matched controls, and
reveals an irreducible two-field core (S+R) with remaining fields either redundant or actively
interfering. We present this as schema infrastructure for mechanistic interpretability rather than
frontier-scale validation.

### C134. SNAP-FM: Sparse Nonlinear Accelerated Projection for Physics-Constrained Generative Modeling

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00095
- Published: 2026-07-02
- Authors: Alaina Kolli, Theodoros Xenakis, Utkarsh Utkarsh, Pengfei Cai, Rafael Gomez-Bombarelli, Alan Edelman, Christopher Vincent Rackauckas
- Categories: cs.LG, cs.AI, cs.CE

Abstract:

arXiv:2607.00095v1 Announce Type: new Abstract: Generative models have emerged as scalable
surrogates for physical simulation, yet they offer no guarantee that their outputs respect the
conservation laws, boundary conditions, and nonlinear invariants that govern the underlying physics.
Constrained sampling closes this gap, enforcing such constraints exactly at inference time without
retraining, but at a computational cost: projection, correction, and trajectory-optimization steps
are repeated during sampling, with these steps becoming expensive for nonlinear constraints.
Standard ML frameworks exacerbate this: their dense tensor algebra and limited sparse solver
composability obscure the structure that physical constraints naturally induce, making efficient
batched nonlinear optimization difficult to realize in practice. We address this bottleneck by
exploiting the structure that sample-wise batching and local PDE couplings induce in the projection
subproblems -- namely, block-sparse Jacobian and KKT systems -- exposing this structure using
ExaModels.jl and solving the resulting sparse nonlinear programs with MadNLP.jl and GPU sparse
factorization. Applied to Physics-Constrained Flow Matching (PCFM), on PDE benchmarks with linear,
nonlinear, one-dimensional, and two-dimensional constraints, this approach accelerates nonlinear
constraint projection while maintaining constraint satisfaction. These results show that sparse GPU
nonlinear optimization is a practical foundation for constrained generative sampling in scientific
machine learning.

### C135. SemiScope: Disentangling Classifier Tuning and Joint Optimization in Semi-Supervised Security Classification

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00113
- Published: 2026-07-02
- Authors: Rui Shu, Tianpei Xia, Jingzhu He
- Categories: cs.LG

Abstract:

arXiv:2607.00113v1 Announce Type: new Abstract: Background. Labeled data for security classification
is scarce. Semi-supervised learning (SSL) propagates labels from a small labeled pool to larger
unlabeled pools. Yet security applications often use SSL as a black box: default parameters, a fixed
classifier, and no handling of pseudo-label-induced class imbalance. Aims. Recent work reports
sizeable gains from optimizing SSL pipelines via joint search, AutoML, or per-component tuning.
These gains are hard to attribute: they may reflect useful SSL-classifier interactions, or mostly
from simply tuning the downstream classifier. We disentangle these effects for binary tabular
security data with classical SSL and tree-based classifiers. Method. We build SemiScope as an
analysis instrument, not a deployment recommendation. It uses Bayesian Optimization to jointly tune
SSL settings, confidence filtering, oversampling, and the classifier. The key control, Tuned-Clf,
fixes SSL to defaults but gets the same 100-trial classifier budget and validation-set threshold
tuning as SemiScope. At 10% labels, we compare them with paired TOST using a +/-1.0 g-measure
smallest effect of interest. Results. SemiScope beats every default SSL baseline on all five
datasets, improving over the strongest by 0.7-12.7 points. Under the equal-budget control, Tuned-Clf
is statistically equivalent to the full pipeline on 4 of 5 datasets; Phishing is inconclusive.
Classifier HPO alone recovers a median 86% of SemiScope's gain over Default Self-Training (ST) +
Random Forest (RF). Conclusions. The reusable contribution is the decomposition protocol. A simpler
recipe suffices: use Self-Training, tune the classifier with Bayesian Optimization, and tune the
decision threshold on validation data. It reaches within 1 g-measure of Supervised RF at 20-30%
labels on four datasets and 40% on Drebin, at the same or lower label rate than Default ST + RF on
every dataset.

### C136. A Filtered Mixture-of-Generators for Fully Synthetic Survival Training

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00127
- Published: 2026-07-02
- Authors: Niccol\`o Maria Rizzi, Eugenio Lomurno, Alberto Archetti, Matteo Matteucci
- Categories: cs.LG

Abstract:

arXiv:2607.00127v1 Announce Type: new Abstract: Survival analysis models time-to-event data, but in
clinical settings training data are costly and scarce: events accrue over years of follow-up,
cohorts are small, and privacy regulations restrict sharing across institutions. Tabular generative
models promise augmentation and privacy-preserving cohort sharing, yet are themselves data-hungry --
on the small cohorts typical of survival analysis, a single generator rarely characterizes the
population well enough for downstream models trained on its output to match real-data performance.
FoGS (Filtered Mixture-of-Generators for Survival analysis) reframes synthetic-data construction as
sample selection rather than generation. A candidate pool is drawn from four architecturally
distinct tabular generators, and each sample is scored by an ensemble of seven survival models
trained on real data, using proper scoring rules as a per-sample plausibility proxy. A two-level
pipeline optimizes, in its outer loop, a selection policy -- generator quotas, scorer weights, a
random complement, and stratified balancing on event time and censoring -- against held-out
downstream performance, while an inner loop tunes the downstream model (XGBoost-Cox). On 16 public
datasets under train-on-synthetic, test-on-real (C-index and IBS, $0$--$100$ scale), FoGS yields
mean improvements of $+2.17$ in C-index and $+0.67$ in IBS, improving both metrics on 9 of 16
datasets and at least one on 13 (one-sided Wilcoxon $p=0.039$ and $p=0.035$). It matches or exceeds
real-data training on most cohorts, with no significant change in nearest-neighbour privacy margin
relative to unfiltered sampling. Sample filtering over a heterogeneous generator pool is thus a
viable substitute for real-data training in privacy-restricted clinical settings.

### C137. GRPO, Dr. GRPO, and DAPO Are Three Operations on One Number: The Group-Standard-Deviation Identity

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00152
- Published: 2026-07-02
- Authors: Yong Yi Bay, Kathleen A. Yearick
- Categories: cs.LG, cs.AI, cs.CL, stat.ML

Abstract:

arXiv:2607.00152v1 Announce Type: new Abstract: Three of the most popular methods for training
language models to reason look like three different tricks. They are not. All three adjust a single
number: standard deviation, reflecting how much a prompt's sampled answers disagree. When such a
model is trained, it answers each problem many times, and an automatic checker marks every answer
right or wrong. The standard deviation of those marks measures the disagreement: largest when the
answers split evenly between right and wrong, and zero when they all agree. Group Relative Policy
Optimization (GRPO) divides by this number, GRPO Done Right (Dr. GRPO) drops the division, and
Decoupled Clip and Dynamic Sampling Policy Optimization (DAPO) discards the groups where it is zero.
Each is presented as its own fix, yet this paper proves they are three settings of one dial. That
dial is not cosmetic: for right-or-wrong rewards, the disagreement is exactly the size of the
training update, the group-standard-deviation identity. A split group teaches the most, while a
unanimous group teaches nothing and falls silent. The same result says which problems deserve the
most weight and how many tries each one needs. This paper confirms the intuition on a large real
difficulty dataset (Big-Math) and in a controlled training run. What looks like a harmless
normalization step is the dial that decides where learning happens and how strongly.

### C138. EVOTS: Evolutionary Transformer Search for Time Series Forecasting

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00154
- Published: 2026-07-02
- Authors: AbdElRahman ElSaid, Damir Pulatov
- Categories: cs.LG, cs.AI, cs.NE

Abstract:

arXiv:2607.00154v1 Announce Type: new Abstract: Evolutionary neural architecture design for
multivariate time-series forecasting remains underexplored, with most approaches relying on fixed
Transformer architectures despite substantial variation across tasks and forecasting settings. This
paper introduces an evolutionary neural architecture search framework for discovering task-adaptive
Transformer-like models for time-series forecasting (EVOTS). Architectures are encoded using a
modular genome representation that enables flexible composition of attention, feed-forward, and
projection components, while a repair mechanism enforces structural validity throughout the
evolutionary process. This formulation allows effective exploration of a diverse architecture space
without relying on hand-crafted design rules. The proposed approach is evaluated on four benchmark
datasets from the ETT family (ETTh1, ETTh2, ETTm1, and ETTm2) under multiple forecasting settings,
including univariate-to-univariate, multivariate-to-univariate, and multivariate-to-multivariate
prediction, with horizons of 96, 192, 336, and 720. In the multivariate-to-multivariate setting, the
evolved architectures achieve competitive and, in several cases, improved mean squared error
relative to a strong Transformer-based baseline. Additional analyses examine performance differences
across forecasting settings and report wall-clock training time to provide a coarse indication of
computational cost. Overall, the results demonstrate that evolutionary search can effectively
discover flexible and high-performing Transformer-like architectures for multivariate time-series
forecasting within practical runtime constraints.

### C139. FRAME: Learning the Adaptation Domain with a Mixture of Fractional-Fourier Experts

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00162
- Published: 2026-07-02
- Authors: Tom Saliencro, Maya Lindqvist, Rohan Desai, Priya Nair, Daniel Whitmore
- Categories: cs.LG

Abstract:

arXiv:2607.00162v1 Announce Type: new Abstract: Parameter-efficient fine-tuning (PEFT)
reparameterizes weight updates in a fixed basis: low-rank adapters operate in the spatial domain,
while a recent line of spectral methods operates in a fixed Fourier domain. We argue that the choice
of domain is itself a design degree of freedom that should be learned, and that no single basis is
optimal across tasks, layers, or tokens. We introduce Fractional-Fourier Mixture of Experts, a
mixture-of-experts adapter in which every expert carries a learnable fractional-Fourier order that
continuously interpolates between the spatial domain (recovering vanilla LoRA) and the Fourier
domain (recovering a spectral adapter). Routing tokens through experts that occupy different points
on this spatial-spectral continuum lets the model place each low-rank update in the domain where it
is most compact, and -- because fractional-Fourier operators of different orders are mutually
incoherent -- makes the experts naturally decorrelated, which reduces interference and improves
multi-task composition. The order is a single scalar per expert, trained with a separate optimizer,
and the transform is computed with an $\mathcal{O}(d\log d)$ chirp--FFT surrogate, so Fractional-
Fourier Mixture of Experts adds negligible cost over standard MoE-LoRA. Across commonsense,
mathematical, code, and knowledge benchmarks on LLaMA-3.1-8B and Qwen2.5-7B, Fractional-Fourier
Mixture of Experts improves over strong MoE-LoRA and spectral baselines -- including FlyLoRA,
FourierMoE, and HMoRA -- while keeping the active-parameter budget small, and analysis shows that
the learned orders specialize by task and layer in interpretable ways.

### C140. Verifiable Rewards for Calibrated Probabilistic Forecasting

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00164
- Published: 2026-07-02
- Authors: Sadanand Singh, Allam Reddy, Manan Chopra
- Categories: cs.LG

Abstract:

arXiv:2607.00164v1 Announce Type: new Abstract: Reinforcement learning with verifiable rewards can
in principle train calibrated probabilistic forecasters, since a proper scoring rule such as the
Brier score is computed from outcomes alone and is minimized in expectation by the true probability.
In practice it degrades calibration, and existing remedies address epistemic uncertainty, where a
model's confidence accompanies a verifiably correct or incorrect answer. We study aleatoric
forecasting, where the forecast itself is the output and the label is one stochastic outcome, taking
NFL in-game win probability as a testbed with the betting market as a reference. Rewarding the
realized per-play outcome fails, because the single outcome is a noisy target and the policy
gradient corrupts the chain of thought. We introduce a verifiable, label-free reward, a state-
conditioned empirical win rate estimated from past outcomes, that removes the label noise, and we
keep the gradient off the reasoning, by direct prediction or a gradient mask, so it cannot be
corrupted. Trained with this reward alone, without human labels or supervised fine-tuning, a 7B
model reaches the calibration of the betting market by direct prediction and is better calibrated
than a zero-shot frontier model. That frontier model and a tabular estimator reach the same Brier
score as this model, identifying the market's small remaining edge as live in-game information
beyond their shared inputs. Masking the gradient, rather than dropping the chain of thought,
preserves reasoning from which the forecast follows, which ordinary chain-of-thought training
corrupts.

### C141. Scaling Up Thermodynamic AI Models

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00170
- Published: 2026-07-02
- Authors: Andrew G. Moore
- Categories: cs.LG, cond-mat.dis-nn, cs.AI

Abstract:

arXiv:2607.00170v1 Announce Type: new Abstract: Thermodynamic computing devices based on the Ising
model show great promise for low-power AI inference and edge computing, but scalable methods for
training large models for such hardware remain limited. Prior theory shows that the time-averaged
behavior of high-temperature Gibbs-sampled Ising systems can implement feed-forward neural
inference. We turn this theoretical correspondence into a scalable and purely backpropagation-based
algorithm for training deep convolutional networks for thermodynamic inference on Ising machine
hardware. Our image classification models achieve accuracies of 94.9% on CIFAR-10 and 76.0% on
CIFAR-100 under binary Gibbs sampling. We then develop and experimentally validate a mathematical
theory relating inference cost to accuracy and controlling autocorrelation times. Subsequently, we
calculate asymptotic results showing that inference cost is bounded by a well-controlled tradeoff
with performance and exhibit algorithms for computing optimal inference schedules. Finally, we
discuss implications for hardware development and the future of high-temperature thermodynamic AI
models.

### C142. TallyTrain: Communication-Efficient Federated Distillation

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00173
- Published: 2026-07-02
- Authors: Radhakrishna Achanta, Will Reed
- Categories: cs.LG

Abstract:

arXiv:2607.00173v1 Announce Type: new Abstract: Federated learning is bandwidth-bound on two
orthogonal axes: model size, which limits how often parameter-averaging methods can afford to merge,
and class count, which makes per-probe soft-label distillation prohibitive at large vocabularies.
Both ceilings tighten as modern systems scale. We collapse the class-count axis to $\lceil \log_2 C
\rceil$ bits per probe by transmitting only each peer's $\arg\max$ class index, where $C$ is the
number of output classes. The resulting protocol, TallyTrain, is not merely compressed: under non-
IID training it can be preferable to soft-label distillation, because under-trained peers are
confidently wrong and majority voting filters this noise where soft-label averaging amplifies it.
Across standard benchmarks, TallyTrain matches or beats soft-label distillation at up to three
orders of magnitude less communication. We also relax the model-size axis: we compose the cheap
hard-label consensus with sparse parameter merges to obtain a bandwidth-bridge variant, which
Pareto-dominates every tested operating point of the standard FedAvg, FedProx and FedDF baselines.

### C143. Play Like Champions: Counterfactual Feedback Generation in Latent Space

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00190
- Published: 2026-07-02
- Authors: Andrzej Bia{\l}ecki, Adam Mastalerz, Han Zhou
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00190v1 Announce Type: new Abstract: Recent advances in reinforcement learning have
produced superhuman agents across a wide range of competitive games. As a byproduct, researchers
have begun studying how these agents play, extracting behavioral representations, analyzing decision
structure, and modeling the latent geometry of expert performance. However, this growing body of
work has overwhelmingly focused on defeating human players rather than providing feedback, leaving a
critical gap in creating model solutions to improve human players. Unlike chess and Go, where AI has
become integral to player training, real-time strategy (RTS) games lack principled frameworks for
translating expert knowledge into actionable feedback. We introduce Latent Maps of Performance, a
framework for counterfactual path generation. We focus on StarCraft~II data to model player
improvement as an algorithmic recourse within a learned representation space. As inspiration for our
work, we have looked at the championship model used in sports science. We trained a Guided
Variational Autoencoder model on 23,305 professional tournament replays, enabling counterfactual
traversal between losing and winning gameplay profiles. To fulfill our goal, we have devised and
verified four traversal strategies on out-of-distribution (OOD) data randomly sampled from a dataset
of amateur replays, namely linear interpolation, iterative optimal transport, density-regularized
gradient ascent, and neural flow matching, each designed to generate multi-step improvement
trajectories that remain grounded in observed expert behavior while moving a player's profile toward
winning configurations. Feedback is extracted at multiple granularities to support players at
different stages of improvement. Finally, we conclude that there is a trade-off between the path-
finding methods we employ and hope that future research will focus on developing model solutions for
human improvement.

### C144. TRIE: An Evaluation Framework for Stochastic PDE Surrogates

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00196
- Published: 2026-07-02
- Authors: Bharat Srikishan, Javier E. Santos, Nikhil Muralidhar, Charles D. Young
- Categories: cs.LG

Abstract:

arXiv:2607.00196v1 Announce Type: new Abstract: Many scientific systems exhibit uncertainty from
stochastic forcing, unresolved degrees of freedom, or imperfect observations, making reliable
surrogate forecasting fundamentally distributional rather than pointwise. For such systems,
deterministic neural surrogates fail to capture statistical measures and forecast uncertainty. We
introduce TRIE, an evaluation framework for stochastic PDE surrogates that asks whether models
reproduce invariant measures, provide trustworthy predictive uncertainty, and scale to efficient
probabilistic generation. We demonstrate TRIE on two stationary chaotic spatially extended SPDEs,
stochastic Kuramoto--Sivashinsky and stochastic Kolmogorov flow, across 11 parameter values. Our
evaluation shows that standard pointwise-trained neural surrogates can produce plausible short
rollouts while failing to match long-time statistical structure. Approximate uncertainty methods
such as Monte Carlo dropout and heteroscedastic Gaussian likelihoods produce stochastic forecasts,
but are often miscalibrated and overconfident under temporal and spatial uncertainty diagnostics.
Across these criteria, generative models provide the most consistent performance, accurately
capturing invariant measure statistics and achieving the lowest CRPS in all reported probabilistic
settings. Finally, we show that latent generative models with automatic dimension discovery retain
much of this statistical fidelity while reducing Kolmogorov inference time by roughly $12\times$. We
release our code and data at https://github.com/scailab/TRIE-SPDE-Bench to support reproducible
evaluation of stochastic PDE forecasting models.

### C145. StateFlow: Dual-State Recurrent Modeling for Long-Horizon Time Series Forecasting

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00197
- Published: 2026-07-02
- Authors: Haroon Gharwi, Yue Dai, Kai Shu
- Categories: cs.LG

Abstract:

arXiv:2607.00197v1 Announce Type: new Abstract: Long-horizon multivariate time series forecasting
(LTSF) remains challenging due to non-stationarity, regime shifts, and error accumulation. The
Variability-Aware Recursive Neural Network (VARNN) is designed to track such variability by
maintaining a residual-memory state driven by one-step prediction errors. However, its original
formulation is limited to one-step sequence regression and does not directly support multi-step
forecasting. In this work, we extend VARNN to long-horizon forecasting and introduce StateFlow, a
recurrent forecasting framework that uses VARNN as a dual-state recurrent backbone to capture two
complementary signals from the lookback sequence: a hidden-state trajectory representing primary
temporal dynamics, including trend, seasonality, level changes, and recurring patterns, and a
residual-memory trajectory representing structured local prediction deviations, driven from a
nonlinear recurrent transformation of errors between one-step base predictions and observed values.
A chunk-based decoder separately summarizes these trajectories and maps them to the future horizon
for direct multi-step forecasting. We further employ a two-stage optimization strategy that first
trains the VARNN encoder through a one-step base prediction objective to optimize the internal
representations over the lookback sequence, and then trains a horizon-specific decoder for direct
multi-step forecasting. Experiments on standard LTSF benchmarks show that StateFlow achieves
competitive performance against strong linear, recurrent, convolutional, and Transformer-based
baselines while preserving linear recurrent encoding and a compact model design.

### C146. Distributionally Robust Linear Regression With Block Lewis Weights

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00252
- Published: 2026-07-02
- Authors: Naren Sarayu Manoj, Kumar Kshitij Patel
- Categories: cs.LG, cs.DS, math.OC, stat.ML

Abstract:

arXiv:2607.00252v1 Announce Type: new Abstract: We present an algorithm for the group
distributionally robust (GDR) least squares problem. Given $m$ groups, a parameter vector in
$\mathbb{R}^d$, and stacked design matrices and responses $\mathbf{A}$ and $\mathbf{b}$, our
algorithm obtains a $(1+\varepsilon)$-multiplicative optimal solution using
$\widetilde{O}(\min\{\mathsf{rank}(\mathbf{A}),m\}^{1/3}\varepsilon^{-2/3})$ linear-system-solves of
matrices of the form $\mathbf{A}^{\top}\mathbf{B}\mathbf{A}$ for block-diagonal $\mathbf{B}$. Our
technical methods follow from a recent geometric construction, block Lewis weights, that relates the
empirical GDR problem to a carefully chosen least squares problem and an application of accelerated
proximal methods. Our algorithm improves over known interior point methods for moderate accuracy
regimes and matches the state-of-the-art guarantees for the special case of $\ell_{\infty}$
regression. We also give algorithms that smoothly interpolate between minimizing the average least
squares loss and the distributionally robust loss.

### C147. Learning dynamical systems from noisy data with Weak-form Kernel Ridge Regression

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00257
- Published: 2026-07-02
- Authors: Max Kreider, John Harlim, Daning Huang
- Categories: cs.LG, math.DS

Abstract:

arXiv:2607.00257v1 Announce Type: new Abstract: Accurate prediction of complex dynamical systems
from noisy measurements remains a significant challenge in scientific computing. Kernel ridge
regression learning strategies are often effective when applied to clean data, but have limited
success with noisy data. Recent work has observed that a weak formulation can act to filter noisy
data, and different learning strategies have achieved increased noise robustness with a weak-form
framework. In this manuscript, we give an overview of the filtering mechanism behind the weak
formulation and provide a bias-variance error decomposition. Using these insights, we combine a weak
formulation with a kernel learning strategy to propose Weak-form Kernel Ridge Regression (WKRR) for
learning dynamical systems. The proposed framework is simple to implement, effective for both clean
and noisy data, and outperforms several baseline methods. We demonstrate the performance of WKRR on
chaotic benchmark systems in up to 64 dimensions, as well as 15,000-dimensional real-world fluid
data.

### C148. Validating Causal Abstraction Metrics on Simulated Complex Systems

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00267
- Published: 2026-07-02
- Authors: Maxime M\'eloux, Tiago Pimentel, Fran\c{c}ois Portet, Maxime Peyrard
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00267v1 Announce Type: new Abstract: A central goal of science is to produce valid
explanations of complex systems: high-level causal accounts that faithfully reflect the behavior of
lower-level mechanisms. Yet no consensus exists on how to measure whether a proposed high-level
explanation is actually valid. We introduce a benchmark of ten complex systems spanning both
discrete and continuous state spaces, as well as static and dynamical regimes, each equipped with
consensual ground-truth causal explanations and invalid contrastive conditions. Within a unified
causal abstraction framework, we systematically evaluate over thirty candidate metrics drawn from
observational, functional, information-theoretic, and causal families. Our results show that only
the latter reliably discriminates valid from invalid abstractions, and only when incorporating
faithfulness testing over unmapped variables. Building on these findings, we introduce the Causal
Abstraction Error (CAE), a continuous validity metric with an explicit faithfulness test, which
passes all discrimination tests across every system and can converge with as few as 30 sampled
interventions. We offer it as a general-purpose metric for the discovery and validation of high-
level explanations.

### C149. Entropy-Regularized Probabilistic Gates for Sparse Model Discovery in Scarce-Data Federated Learning

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00275
- Published: 2026-07-02
- Authors: Krishna Harsha Kovelakuntla Huthasana, Alireza Olama, Andreas Lundell
- Categories: cs.LG, cs.AI, cs.DC, stat.ML

Abstract:

arXiv:2607.00275v1 Announce Type: new Abstract: Federated Learning (FL) is a distributed machine
learning (ML) paradigm with collaboration among multiple clients without sharing data. FL is
challenging under data heterogeneity and partial client participation. Learning sparse models is
useful for communication and computational efficiency in FL, but it is especially difficult in the
small-sample high-dimensional regime (d >> N) where optimization can yield parameter configurations
that fail to generalize to unseen test data. While magnitude-based pruning doesn't account for
uncertainty exploration in the parameter space, a formulation with probabilistic gates and an L0
constraint allows sampling from competing sparse configurations during training. In this work, we
study entropy regularization of gate distributions as a mechanism to maintain uncertainty in sparse
federated optimization by preventing early commitment to sparse support. We examine its impact under
data heterogeneity, client participation heterogeneity, and sparsity. Experiments on synthetic and
real-world benchmarks show consistent improvements over federated iterative hard thresholding (Fed-
IHT) and pruning after dense federated averaging (FedAvg) training, both in statistical performance
on test data and in sparsity recovery accuracy.

### C150. Testing Frontier Large Language Models' Physics Literacy in Parallel Physical Worlds

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00276
- Published: 2026-07-02
- Authors: Dong Zhang
- Categories: cs.LG, cs.AI, cs.CL

Abstract:

arXiv:2607.00276v1 Announce Type: new Abstract: Current large-language-model (LLM) physics
benchmarks are usually scored by answer accuracy, which cannot distinguish genuine reasoning from
recall of familiar problem patterns and reveals little about where a model's reasoning breaks down.
We introduce an auditable four-stage diagnostic that evaluates whether an LLM can reason inside an
unfamiliar physics framework through induction, formulation, prediction, and review. The diagnostic
combines locked pre-registrations, fresh sessions between stages, dual-LLM judging, and a human-
audit pathway, and we apply it to three parallel physics worlds: a single-equation counterfactual
world ($F=mv$), a historical framework (Aristotelian mechanics), and a four-domain counterfactual
world (Decay World). Across Claude Opus 4.7, GPT-5.5, and Gemini 3.1 Pro, the three worlds yield
composite PASS rates are 6/15, 6/15, and 0/15 respectively (content $\land$ structural for $F=mv$
and Aristotelian, content axis only for Decay World where the structural axis is out of scope). The
most pointed empirical pattern is a qualitative-versus-quantitative asymmetry: in Decay World,
models almost never predict the wrong direction of change, but frequently compute the wrong ratio by
slipping back to standard-physics relations. The protocol also surfaces two methodology findings:
LLM-judge reliability does not transfer across frameworks, and Stage 4 self-review is weak in every
framework, with the model's own review wrongly reporting no earlier error in at least two-thirds of
the trials that actually contained one. We release the full prompts, responses, verdicts, and audit
records.

### C151. Understanding Guest Preferences and Optimizing Two-sided Marketplaces: Airbnb as an Example

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00280
- Published: 2026-07-02
- Authors: Yufei Wu, Daniel Schmierer
- Categories: cs.LG, cs.CY, econ.EM, stat.AP

Abstract:

arXiv:2607.00280v1 Announce Type: new Abstract: Airbnb is a community based on connection and
belonging -- many hosts on Airbnb are everyday people who share their worlds to provide guests with
the feeling of connection and being at home; Airbnb strives to connect people and places. Among our
efforts to connect guests and hosts, we provide tools to enable hosts to set competitive prices,
which helps improve affordability for guests while helping hosts get more bookings. We also
personalize the guest experience to show them the listings that match their needs. To help inform
these efforts, we combine economic modeling and causal inference techniques to understand how guests
book stays based on the prices hosts set, among other factors, and how that preference varies across
different guests and listings. Such understanding helps us identify opportunities for Airbnb to
support the marketplace and better connect guests and hosts. For example, understanding how much
guests respond to different prices helps optimize the tools that we provide to hosts, in order to
enable hosts to choose and set competitive prices that further balance demand and supply. As another
example, understanding heterogeneity in guest preferences helps us personalize the guest experience
and better match them with the listings that meet their needs, based on how much they respond to
different prices and other factors.

### C152. EPC: A Standardized Protocol for Measuring Evaluator Preference Dynamics in LLM Agent Systems

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00297
- Published: 2026-07-02
- Authors: Zewen Liu
- Categories: cs.LG, cs.CL

Abstract:

arXiv:2607.00297v1 Announce Type: new Abstract: When LLM agents use evaluator feedback to adapt
their behavior in closed loops, evaluator biases propagate through the agent's strategy distribution
-- a phenomenon known as evaluator preference coupling. Prior work has documented coupling across
multiple evaluator families and model versions, but the field lacks a standardized protocol that
enables third-party researchers to (i) reproduce coupling measurements, (ii) compare results across
evaluators and time points, and (iii) detect measurement decay as proprietary evaluators silently
update. This paper provides the protocol. We specify EPC (Evaluator Preference Coupling) -- a
detailed, RFC-style protocol specification for the four-phase isolation paradigm, covering executor
and evaluator configuration, strategy and task design, the TTRL update rule, metric computation
(gamma, JSD, ECE, Brier), and output schema. We accompany the protocol with a versioned Reference
Snapshot v1.0: coupling measurements for eight evaluator conditions (N=122 unique experimental
repetitions across GPT-4o, Qwen, DeepSeek, and others) derived from five independent studies,
annotated with evaluator version identifiers, API endpoints, and measurement dates. The snapshot is
explicitly time-bound: all values are conditional on specific model versions and are expected to
decay as proprietary evaluators update. We define a versioning convention (vX.Y-Z, encoding protocol
version, snapshot version, and evaluator generation) and provide a usage guide covering adoption,
interpretation, and known pitfalls. The protocol, reference snapshot, and implementation code are
released as open infrastructure.

### C153. Generative Modeling of Quantum Distribution with Functional Flow Matching

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00301
- Published: 2026-07-02
- Authors: Jaehoon Hahm, Tak Hur, Joonseok Lee, Daniel K. Park
- Categories: cs.LG, quant-ph

Abstract:

arXiv:2607.00301v1 Announce Type: new Abstract: The emergence of powerful deep generative models
based on diffusion and flow matching has enabled the learning and modeling of complex distributions.
Learning quantum distributions, however, remains challenging due to the inherent difficulty of
accurately modeling the meaningful physical properties of quantum states. We propose Quantum Flow
Matching (QFM), a novel generative model designed to learn quantum distribution by utilizing spin
Wigner function and flow matching. By converting density matrix into the spin Wigner function and
leveraging functional flow matching to learn distributions in function space, QFM enables accurate
and effective learning of multi-qubit quantum distributions. We demonstrate the effectiveness of our
method by evaluating physical quantities such as trace, purity, and entanglement entropy of the
generated quantum states, accurately capturing the underlying physics of the given quantum
distributions.

### C154. Mapping the Evaluation Frontier: An Empirical Survey of the Bias-Reliability Tradeoff Across Eleven Evaluator-Agent Conditions

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00304
- Published: 2026-07-02
- Authors: Zewen Liu
- Categories: cs.LG, cs.AI, cs.CL

Abstract:

arXiv:2607.00304v1 Announce Type: new Abstract: The bias-reliability tradeoff conjectures that LLM
evaluation systems are constrained in (gamma, H, CV) space, where evaluator coupling (gamma),
strategy diversity (H), and small-sample measurement reliability (CV(N)) cannot be simultaneously
optimized at fixed sample size N. Prior evidence rests on n=5 conditions with complete metrics from
a single study. We expand the empirical base to 11 conditions, measuring gamma and H for all 11
(nine with valid weight vectors) and CV(N=5) for seven with sufficient seeds (N >= 5). Five
conditions provide the complete (gamma, H, CV) triple. The data confirm the trade-off: conditions
with low evaluator coupling (gamma 1.0), while conditions with strong coupling (gamma > 0.9) achieve
low noise (CV(N=5) < 0.16). The correlation r(H, gamma) = -0.989 (n=5, excluding GPT-4o conditions)
confirms that evaluator coupling suppresses strategy diversity. Four GPT-4o conditions show
gamma=0.000 and H=1.000 across all seeds -- a pattern we attribute to version drift in the June 2026
GPT-4o API. No condition occupies the region {gamma < 0.2, CV(N=5) < 0.3}. We release all per-
condition metrics as a standardized benchmark dataset for evaluator comparison.

### C155. Watermarking for Proprietary Dataset Protection

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00325
- Published: 2026-07-02
- Authors: John Kirchenbauer, Brian R. Bartoldson, Bhavya Kailkhura, Tom Goldstein
- Categories: cs.LG, cs.CL

Abstract:

arXiv:2607.00325v1 Announce Type: new Abstract: A growing body of literature suggests that training
data membership inference problems are fundamentally hard tasks in modern language modeling
settings. We argue that output watermarking techniques are the right gadget to make training
membership tests for generative models more tractable, based on prior results showing that language
models exhibit residual watermark "radioactivity" under partially watermarked training datasets. We
pit a watermark-based dataset inference approach head-to-head against traditional loss-based
membership inference methods and show that watermarking can achieve comparable membership detection
performance when subset exposure is high enough, under an alternate set of assumptions.

### C156. K-Inverse-RFM: A Modified RFM that Bridges the Gap to Neural Networks for Data-Corrupted Mathematical Tasks

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00329
- Published: 2026-07-02
- Authors: Gil Pasternak
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00329v1 Announce Type: new Abstract: Recursive Feature Machines (RFMs) are a class of
kernel machines that utilize the Average Gradient Outer Product (AGOP) as a mechanism for feature
learning. They have been shown to effectively replicate the learning dynamics and feature
representations of Feedforward Neural Networks (FNNs) across various settings. However, despite
comparable capacity for feature learning and the similarities in the features they acquire, RFMs
exhibit significantly lower performance than neural networks in certain data-corrupted scenarios. In
this work, we investigate these limitations in mathematical problems. As a solution, we introduce a
remarkably effective transformation applied to the training labels which promotes learning in noisy,
complexly represented, and class-imbalanced data. This simple yet powerful adjustment enables RFMs
to close the performance gap with FNNs and, in some cases, even surpass them.

### C157. PRISM: Prioritized Channel Importance with Semi-supervised Domain Adaptation for Cross-Subject EEG Emotion Recognition

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00358
- Published: 2026-07-02
- Authors: Xin Zhou, Xiang Zhang, Hao Deng, Lijun Yin
- Categories: cs.LG

Abstract:

arXiv:2607.00358v1 Announce Type: new Abstract: Electroencephalogram (EEG) captures endogenous brain
activity with high temporal fidelity and holds substantial promise for precise emotion decoding.
However, channel redundancy and pronounced inter-subject variability remain key obstacles to
scalable generalization. To address these limitations, we propose a novel framework termed
PRioritized channel Importance with Semi-supervised doMain adaptation (PRISM), enabling label-
efficient cross-subject emotion decoding. On the channel side, PRISM assigns differentiable, data-
dependent channel weights via a lightweight expert ensemble, amplifying reliable electrodes while
suppressing distractors. On the domain side, PRISM leverages unlabeled data through confidence-
filtered pseudo-labels to drive consistency regularization and domain alignment, mitigating subject-
specific heterogeneity. Extensive experiments show that PRISM surpasses state-of-the-art methods on
DEAP, DREAMER, and SEED datasets, achieving robust cross-subject generalization given limited
annotations.

### C158. SAOT: Self-Supervised Continual Graph Learning with Structure-Aware Optimal Transport

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00377
- Published: 2026-07-02
- Authors: Yuting Zhang, Yanbei Liu, Zhitao Xiao, Lei Geng, Yanwei Pang, Xiao Wang
- Categories: cs.LG, cs.SI

Abstract:

arXiv:2607.00377v1 Announce Type: new Abstract: Self-supervised Continual Graph Learning (CGL) aims
to successively learn from a graph sequence with different tasks without label supervision - a
paradigm that has attracted widespread attention. Most existing self-supervised CGL methods rely on
instance-level consistency objectives that enforce stability of individual node (or node-pair)
embeddings. Due to optimizing nodes in isolation, these methods fail to maintain global relational
structure, causing inter-node correspondences to progressively distort under continual learning. To
this end, we propose a novel Structure-Aware Optimal Transport (SAOT) framework that explicitly
captures and preserves relational structure within graph representations across sequential tasks.
Specifically, SAOT leverages optimal transport theory to capture global inter-node correspondences,
thereby facilitating and enhancing graph representation learning. Simultaneously, SAOT incorporates
a cross-task knowledge distillation mechanism to preserve the previous structural knowledge.
Extensive experiments on four CGL benchmark datasets demonstrate that SAOT outperforms existing
self-supervised baselines. In particular, SAOT achieves significant performance gains, improving
average accuracy by up to 5% on CoraFull-CL and over 15% on Products-CL compared with state-of-the-
art methods in the Class-IL setting.

### C159. Learning Generalizable Skill Policy with Data-Efficient Unsupervised RL

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00392
- Published: 2026-07-02
- Authors: Jongchan Park, Seungjun Oh, Seungho Baek, Yusung Kim
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00392v1 Announce Type: new Abstract: Unsupervised Reinforcement Learning (URL) aims to
pre-train scalable, skill-conditioned policies without extrinsic rewards, serving as a foundation
for downstream control tasks. Despite recent progress, we argue that current off-policy URL methods
are limited by two critical, overlooked bottlenecks: (1) non-stationary skill semantics and (2)
brittle generalization. To address these challenges, we propose GenDa (Generalizable Data-efficient
Agent), a unified framework for robust unsupervised reinforcement learning. First, we introduce a
skill relabeling mechanism to mitigate non-stationarity and significantly improve data efficiency
for pre-training. Second, we propose a Complementary Information Bottleneck (CIB), encouraging the
learned skill policy to focus on ego-centric features and become robust to distribution shifts for
downstream tasks. Through various experiments, we demonstrate that GenDa significantly enhances the
scalability of URL with superior generalizability and data efficiency. Our code and videos are
available at https://ihatebroccoli.github.io/official-GenDa.

### C160. Timesynth: A Temporal Fidelity Framework for Health Signal Digital Twins

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00431
- Published: 2026-07-02
- Authors: Md Rakibul Haque, Shireen Elhabian, Warren Woodrich Pettine
- Categories: cs.LG

Abstract:

arXiv:2607.00431v1 Announce Type: new Abstract: Forecasting models for health-signal digital twins
must preserve the oscillatory, frequency, phase, and state-transition dynamics of physiological
signals, yet the pointwise metrics used to benchmark them cannot detect when these fundamental
properties are lost. We show that this blind spot misranks models: across 11 architectures, models
with comparable pointwise error diverge by up to 53{\deg} in phase accuracy, equivalent to roughly
123 ms for a 1.2 Hz cardiac rhythm and invisible to standard metrics. To enable development of
models that escape such failures, we introduce TimeSynth, a controlled benchmarking framework with
two reusable components: a physiologically grounded generator producing signals with analytically
known ground-truth dynamics from parametric models fitted to real electroencephalography,
electrocardiography and photoplethysmogram signals, along with diagnostics quantifying amplitude,
frequency, phase, and state-transition fidelity. Linear and full-sequence attention models
systematically lose frequency and phase information despite acceptable amplitude error, whereas
architectures with localized temporal structure better preserve dynamical fidelity and adapt to
observable state transitions; none, however, reliably preserves stochastic switching. Because the
dominant determinant of fidelity is architectural, model choice becomes a principled, use-case-
driven decision rather than a search for a single winner. TimeSynth thus supplies the controlled
preclinical stress test missing before models are coupled to patient data, with a reusable generator
and diagnostics for fidelity-aware development.

### C161. Gauging, Measuring, and Controlling Critic Complexity in Actor-Critic Reinforcement Learning

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00452
- Published: 2026-07-02
- Authors: Konstantin Garbers
- Categories: cs.LG, cs.AI

Abstract:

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

### C162. MolSafeEval: A Benchmark for Uncovering Safety Risks in AI-Generated Molecules

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00464
- Published: 2026-07-02
- Authors: Tong Xu, Xinzhe Cao, Zhihui Zhu, Keyan Ding, Huajun Chen
- Categories: cs.LG, cs.CL

Abstract:

arXiv:2607.00464v1 Announce Type: new Abstract: Current molecular generation benchmarks emphasize
task complexity, molecule novelty, and property alignment; they largely overlook a critical concern:
the potential safety risks of AI-generated molecules. In practice, many generative models may
produce molecules with toxic, reactive, or otherwise hazardous characteristics - posing hidden
dangers that remain insufficiently addressed. To address this gap, we introduce MolSafeEval, a
benchmark dedicated to evaluating and analyzing the safety risks of molecular generation. Unlike
prior approaches that rely on narrow toxicity predictors, MolSafeEval integrates heterogeneous
safety knowledge - ranging from toxicological databases to hazard rules - into a structured
molecular safety knowledge graph. This graph serves as a foundation for large language model-based
reasoning, enabling systematic detection and explanation of unsafe features in generated compounds.
We further categorize molecular generative models into four representative task types -
unconditional generation, property optimization, target protein-based design, and text-based
generation - and provide standardized datasets and safety evaluation protocols for each. By
systematically revealing the safety vulnerabilities of current generative approaches, MolSafeEval
offers a new lens for benchmarking molecular models and provides essential guidance toward safer,
more trustworthy molecular design.

### C163. How Early Is Early Enough? Design-Dependent Observation-Window Sufficiency in Subscription Churn Prediction

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00473
- Published: 2026-07-02
- Authors: Xiao Han, Yao Xiao, Chenyu Wu, Tongchen Zhang
- Categories: cs.LG

Abstract:

arXiv:2607.00473v1 Announce Type: new Abstract: How many days of early behavior suffice for
subscription churn prediction? In the public KKBox dataset, the early indicator of churn is
typically an indicator of someone's contract status; however, when looking in the heavily churned
manual-renewal segment, having access to early behavior creates a substantial increase in prediction
for that specific segment (PR +0.10 at 120 days). A nine-window sufficiency curve shows a
diminishing-returns knee in a 45-90 day band. However, stress-testing over three cohort/task designs
shows that this curve is singular to the design being tested; for example, in our test with a moving
target, the curve inverts and can shift depending on the feature set used. Therefore, any window-
sufficiency claim should state its cohort construction, target definition, and feature families. All
evidence is from one music-streaming dataset; the mechanism should generalize but the magnitudes may
not.

### C164. Interpretable vs Learned Encoders for High-Cardinality Fraud Detection

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00477
- Published: 2026-07-02
- Authors: Xiao Han, Jingjing Liu, Moxuan Zheng, Zhen Zhang, Chenyu Wu
- Categories: cs.LG, cs.CE

Abstract:

arXiv:2607.00477v1 Announce Type: new Abstract: A total of seven categorical encoding methods were
tested on the IEEE-CIS fraud benchmark dataset (590,540 records, 3.5% positives, 8 high-cardinality
columns). The encoders were evaluated using a stratified 5-fold cross-validation (CV) with three
repetitions. Five of the encoders had identical frozen LightGBM learners in the downstream phase,
allowing for controlled comparisons of their performance to each other. CatBoost and TabNet were
included as comparisons across paradigms using different learners. The entity embeddings produced
the highest AUC-ROC (0.9612), with a statistically significant tie with that of CatBoost (0.9602)
and statistically superior to tier group encoding (0.9548), whereas target encoding was only 0.0023
worse than tier group encoding and the auditor-friendly tier boundaries were maintained. Off-the-
shelf TabNet did not outperform tree-based pipelines and collapsed under data scarcity. On AUC-PR,
CatBoost leads (0.822 vs. 0.793); no encoder dominated both metrics. Per-column analysis confirmed
the embedding advantage arises from joint multi-column representation.

### C165. Ghost in the Kernel: In-Context Learning with Efficient Transformers via Domain Generalization

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00479
- Published: 2026-07-02
- Authors: Peilin Liu, Ding-Xuan Zhou
- Categories: cs.LG, stat.ML

Abstract:

arXiv:2607.00479v1 Announce Type: new Abstract: Transformer-based large models have demonstrated
remarkable generalization abilities across different tasks by leveraging a context-aware attention
module for in-context learning. With richer context, transformers adapt more effectively to the
current use case without any parameter updates. However, the quadratic computational and memory
complexity with respect to context length significantly slows data processing in softmax
transformers. Linear transformers were proposed to address this issue by reducing the complexity to
linear dependence on context length, but the design and understanding of the feature mapping in
linear attention, from a theoretical viewpoint, remain unclear. In this paper, we investigate the
approximation and generalization abilities of linear transformers under a two-staged sampling
process from domain generalization. We show that linear transformers perform in-context learning as
learning a mapping from context distributions to response functions. A dimension-independent
convergence rate is obtained for our generalization analysis, which also exhibits the tradeoff
between the regularities of data distributions and latent features. Guided by our theoretical
framework, we propose a new perspective on activation and loss design for linearizing pretrained
softmax large language models.

### C166. PAPA: Online Personalized Active Preference Alignment

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00486
- Published: 2026-07-02
- Authors: Anindya Sarkar, Nasik Muhammad Nafi, Isaac Lyngaas, Muralikrishnan Gopalakrishnan Meena, Yevgeniy Vorobeychik
- Categories: cs.LG, cs.AI, cs.CV

Abstract:

arXiv:2607.00486v1 Announce Type: new Abstract: Diffusion models are highly effective at modeling
complex data distributions, including images and text. However, in applications like personalized
recommender systems, the objective often shifts to modeling specific regions of the distribution
that maximize user preferences-initially unknown but gradually uncovered through interactive
feedback. This can naturally be framed as a reinforcement learning problem, where the goal is to
fine-tune a diffusion model to maximize a reward function based on preferences. However, the main
challenge lies in learning a parameterized reward model, which typically requires large-scale
preference data-something that is often not feasible in practice. In this work, we introduce
Personalized Active Preference Alignment PAPA, a novel method that bypasses the requirement for a
parametrized reward model by directly optimizing the diffusion model using real-time user feedback.
PAPA enables feedback-efficient preference alignment, drawing inspiration from the variational
inference framework. We demonstrate PAPA's effectiveness through extensive experiments and ablation
studies across diverse class-conditioned and fine-grained alignment tasks. Additionally, based on
theoretical insights, we propose an enhanced fine-tuning strategy, referred to as EPAPA, that
requires less computational budget and accelerates the fine-tuning process, further boosting PAPA's
suitability for real-world deployment. Our code is made publicly available at
https://github.com/NasikNafi/papa.

### C167. Prototype Language Models

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00510
- Published: 2026-07-02
- Authors: Dan Ley, Giang Nguyen, Himabindu Lakkaraju, Julius Adebayo
- Categories: cs.LG, stat.ML

Abstract:

arXiv:2607.00510v1 Announce Type: new Abstract: Knowing which training examples drive outputs is
fundamental to auditing, correcting, and understanding language models, yet for modern LLMs this
remains expensive, approximate, and largely post-hoc. Standard language models generate tokens
through a dense network pathway, causing training data's influence to be distributed across
parameters rather than organized along explicit, traceable components. We introduce a prototype
language model architecture, Prototypes for Interpretable Sequence Modeling (PRISM), that forms each
prediction via a sparse, non-negative mixture of learned prototypes, trained with clustering
objectives that anchor each prototype to coherent neighborhoods of training examples. Across
architectures from 130M to 1.6B parameters trained on up to 50B tokens, prototype language models
either surpass or remain within 2.5 percentage points on average downstream accuracy of matched
dense baselines. We show that sparse prototype structure localizes curvature in the loss landscape,
yielding a more tractable Hessian and enabling training data attribution that is ~500x faster than
post hoc baselines when consuming equivalent memory. Calibrating linear prototype controllers can
improve downstream accuracy by roughly 3 points while tracing those corrections back to training
neighborhoods, and targeted prototype suppression can remove model behaviors without finetuning or
measurable loss in generation quality.

### C168. From Structural Equation Modelling to Double Machine Learning: Robustness Analysis for Survey-Based Research

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00512
- Published: 2026-07-02
- Authors: Ka Ching Chan, Qiana Liu, Sanjib Tiwari, Ranga Chimhundu
- Categories: cs.LG, stat.ML

Abstract:

arXiv:2607.00512v1 Announce Type: new Abstract: Structural equation modelling (SEM) is widely used
in survey-based business and information systems research to assess latent constructs and theory-
driven structural relationships. However, SEM path significance is obtained within a particular
model specification and may not show whether findings remain stable under alternative estimation
frameworks. This study develops and demonstrates a staged robustness analysis framework that
connects SEM, ordinary least squares (OLS) regression, and Double Machine Learning (DML). SEM is
first used to refine the measurement structure and estimate the robustness-baseline SEM model, in
which the full theory-specified structural path system is retained for downstream robustness
analysis before final structural path evaluation. OLS regression is then applied to SEM-derived
construct scores as a transparent regression benchmark. Finally, DML-style residualisation is used
to examine whether each tested focal relationship remains stable after flexible machine-learning-
based adjustment for observed controls. Learner-sensitivity checks compare Random Forest, Gradient
Boosting, and Support Vector Machine learners, and selected reverse-direction diagnostics are used
to examine directional sensitivity. The framework is demonstrated using a FinTech Digital Customer
Intimacy survey model. The findings identify which relationships are stable across SEM, OLS, and
DML-style checks, and which require more cautious interpretation. A reproducible Google Colab
workbook and generated result files are publicly available, providing a reusable template that
researchers and students can adapt to other survey-based latent-construct studies. The paper
contributes a practical robustness workflow and interpretation guide for survey-based researchers
seeking to complement SEM with conventional and machine-learning-based robustness checks.

### C169. Active-GRPO: Adaptive Imitation and Self-Improving Reasoning for Molecular Optimization

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00531
- Published: 2026-07-02
- Authors: Xuefeng Liu, Mingxuan Cao, Qinan Huang, Thomas Brettin, Rick Stevens, Le Cong
- Categories: cs.LG, cs.AI, q-bio.BM, stat.ML

Abstract:

arXiv:2607.00531v1 Announce Type: new Abstract: Scientific reasoning is an increasingly important
capability of large language models, yet improving the robustness and efficiency of training such
reasoning remains a key open challenge. We study this problem in instruction-based molecular
optimization, where answer-only supervised fine-tuning (SFT) collapses multi-step reasoning and
reinforcement learning with verifiable rewards (RLVR) suffers from sparse feedback. Reference-guided
Policy Optimization mitigates both by anchoring policy updates to dataset-provided references, but
its effectiveness is tightly coupled to reference quality: weak or misaligned references impose a
performance ceiling. To overcome this ceiling, we propose active reasoning, a paradigm in which the
policy actively decides, on a per-instance basis, when to imitate a reference and when to reinforce
its own discoveries, while continuously upgrading what it imitates. We instantiate this paradigm as
Active Group Relative Policy Optimization (Active-GRPO), realized through two coupled mechanisms:
active imitate-reinforce and active referencing. The former performs imitation learning when the
reference still outperforms the policy's own candidates, and shifts to self-improvement via
reinforcement learning once the policy has generated molecules that surpass the reference. The
latter continuously upgrades the reference itself by replacing it with the best policy-generated
candidate discovered so far, progressively raising the imitation target and ensuring that reference
guidance remains informative-rather than restrictive-throughout training. Across TOMG-Bench MOLOPT,
Active-GRPO improves average SRxSim from 0.0959 for GRPO and 0.1665 for RePO to 0.1773 under matched
three-seed evaluation, with statistically significant gains on LogP, MR, and QED.

### C170. Flow-Map GRPO: Reinforcement Learning for Few-Step Flow-Map Generators via Anchored Stochastic Composition

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00535
- Published: 2026-07-02
- Authors: Zhiqi Li, Wen Zhang, Bo Zhu
- Categories: cs.LG, cs.AI, cs.CV

Abstract:

arXiv:2607.00535v1 Announce Type: new Abstract: Few-step flow-map generators, such as consistency
models and MeanFlow, accelerate sampling by directly learning long-range transport maps between
noise and data. However, these models are typically deterministic, which makes them difficult to
optimize with reinforcement learning (RL) post-training methods that require stochastic trajectories
and well-defined likelihood ratios. Existing SDE-based stochasticization techniques are designed for
velocity-based samplers with infinitesimal or finely discretized transitions, and therefore do not
directly apply to long-range flow maps. In this work, we propose Flow-Map GRPO, an online RL post-
training framework for deterministic few-step flow-map generators. The key component is Anchored
Stochastic Flow Map Composition (ASFMC), a path-preserving stochasticization mechanism that
introduces randomness through anchor-based conditional resampling while preserving the original
marginal probability path of the deterministic flow map. We derive GRPO objectives for both single-
time and two-time flow-map parameterizations. Experiments on few-step FLUX-based text-to-image
generators, including MeanFlow and sCM, show that Flow-Map GRPO improves pretrained deterministic
flow-map models across reward-based, perceptual, and task-level evaluation metrics. Our results
demonstrate that deterministic few-step flow-map generators can be effectively aligned with RL post-
training without modifying their original model parameterization or retraining them as native
stochastic models.

### C171. Group-Equivariant Poincar\'e Convolutional Networks

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00556
- Published: 2026-07-02
- Authors: Aiden Durrant, Rahul Baburajan, Georgios Leontidis
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00556v1 Announce Type: new Abstract: While recent advancements like the Poincar\'e ResNet
have demonstrated the potential of learning visual representations directly in hyperbolic space,
their optimisation remains hampered by the computationally intensive nature of Riemannian gradients
and the strict boundaries of the manifold. Furthermore, standard hyperbolic networks treat spatial
transformations of the same object as distinct hierarchical concepts, leading to redundant parameter
usage and vanishing signals. We propose Equivariant Poincar\'e ResNets, combining hyperbolic
geometry with discrete symmetry groups ($C_4$ and $D_4$). We identify critical roadblocks in
applying Euclidean equivariance to hyperbolic space and propose geometrically safe tensor reshaping,
left-regular permutations for hyperbolic group convolutions, and joint-orientation Poincar\'e
Midpoint Batch normalisation. Empirically, embedding equivariance drastically reduces the
optimisation space, accelerating convergence while accelerating convergence while respecting the
boundary constraints of the Poincar\'e ball and preserving spatial-group equivariance.

### C172. Decision-focused Sparse Tangent Portfolio Optimization

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00581
- Published: 2026-07-02
- Authors: Haeun Jeon, Seunghoon Choi, Hyunglip Bae, Yongjae Lee, Woo Chang Kim
- Categories: cs.LG

Abstract:

arXiv:2607.00581v1 Announce Type: new Abstract: Sparse tangent portfolio optimization aims to learn
an interpretable, low-cardinality portfolio in the tangency direction of the mean-variance frontier.
However, the associated cardinality-constrained formulation is NP-hard, and standard predict-then-
optimize pipelines often misalign forecasting accuracy with downstream portfolio quality. We propose
an end-to-end decision-focused learning framework that reformulates Sharpe ratio maximization as a
Disciplined Parametrized Programming (DPP)-compliant convex programming layer and replaces discrete
selection with a smooth top-$k$ operator enforcing an exact cardinality $k$. This enables gradient
flow through prediction, asset selection, and re-optimization, allowing the predictive model to
directly optimize portfolio performance. Across four major equity markets, our method achieves
competitive and often superior out-of-sample Sharpe ratios compared with historical and prediction-
focused baselines, with particularly strong gains in larger asset universes. Our
\href{https://github.com/feuerwerksh/Diffble-card-SR}{code} is publicly available.

### C173. Measuring Dead Directions: Decomposing and Classifying Singular Structure off Canonical Alignment

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00603
- Published: 2026-07-02
- Authors: Tejas Pradeep Shirodkar
- Categories: cs.LG

Abstract:

arXiv:2607.00603v1 Announce Type: new Abstract: We give a descent-free, alignment-free measurement
of singular structure on trained networks. At a single frozen checkpoint the read recovers the order
$k$ of each dead direction from the directional-Fisher rate, the master invariant from which the
per-direction learning coefficient $1/(2k)$ follows exactly, in whatever basis the optimizer left.
The same read classifies each direction, separating a genuine singularity, whose order the
architecture fixes, from a flat gauge symmetry; the directional-Fisher magnitude settles the cases
the order cannot. A pluggable detector supplies the directions for transformer, convolutional, and
normalisation layers. The read recovers the architecture-predicted order across constructed cells
and trained networks, including a fine-tuned vision transformer whose dead structure is the
LayerNorm-kernel gauge and a from-scratch one whose compressed MLP forms a node-death at its
activation order. Where the singular structure enumerates, the per-direction orders assemble,
through the typed intersection of the loci, into the global coefficient $(\lambda, m)$ matching the
closed form. The method removes the canonical-alignment and descent preconditions of the underlying
rate result, turning order-recovery into a deterministic, architecture-general reading. We then map
its reach into the Watanabe triple: the order determines the universal singular fluctuation
$\nu(k)$, though a trained network's realized $\nu$ falls below it as the live structure absorbs the
dead direction's data fluctuation, and the multiplicity recovers from the dominant structure under a
single-locus assumption.

### C174. Loss Smoothing for Stable Adaptation Under Distribution Shift

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00634
- Published: 2026-07-02
- Authors: Darshan Patil, Ekaterina Lobacheva, Razvan Pascanu, Sarath Chandar
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00634v1 Announce Type: new Abstract: In settings such as fine-tuning and reinforcement
learning, neural networks are often adapted under distribution shift. Standard adaptation methods
typically optimize the target objective directly, inducing an abrupt change from the source training
objective. This abrupt transition can distort learned representations, including features that may
still be useful for the new task. We investigate whether a more gradual transition can improve
adaptation. We propose loss smoothing, a simple approach that interpolates between the source and
target training objectives at the start of adaptation. This smooth transition helps to preserve
useful features from the source distribution while still enabling the model to specialize to the
target distribution. Across controlled supervised shifts, pretrained vision adaptation, offline-to-
online and online reinforcement learning, and language model fine-tuning, we find that loss
smoothing consistently improves performance, suggesting that smoother objective transitions are a
broadly useful tool for model adaptation.

### C175. Multi-Label Node Classification with Label Influence Propagation

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00671
- Published: 2026-07-02
- Authors: Yifei Sun, Zemin Liu, Bryan Hooi, Yang Yang, Rizal Fathony, Jia Chen, Bingsheng He
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00671v1 Announce Type: new Abstract: Graphs are a complex and versatile data structure
used across various domains, with possibly multi-label nodes playing a particularly crucial role.
Examples include proteins in PPI networks with multiple functions and users in social or e-commerce
networks exhibiting diverse interests. Tackling multi-label node classification (MLNC) on graphs has
led to the development of various approaches. Some methods leverage graph neural networks (GNNs) to
exploit label co-occurrence correlations, while others incorporate label embeddings to capture label
proximity. However, these approaches fail to account for the intricate influences between labels in
non-Euclidean graph data. To address this issue, we decompose the message passing process in GNNs
into two operations: propagation and transformation. We then conduct a comprehensive analysis and
quantification of the influence correlations between labels in each operation. Building on these
insights, we propose a novel model, Label Influence Propagation (LIP). Specifically, we construct a
label influence graph based on the integrated label correlations. Then, we propagate high-order
influences through this graph, dynamically adjusting the learning process by amplifying labels with
positive contributions and mitigating those with negative influence. Finally, our framework is
evaluated on comprehensive benchmark datasets, consistently outperforming SOTA methods across
various settings, demonstrating its effectiveness on MLNC tasks.

### C176. Distributed Online Bandit Submodular Maximization with Bounded Sampling Violations

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00680
- Published: 2026-07-02
- Authors: Bin Du, Chang Liu, Dingqi Zhu, Lintao Ye, Dengfeng Sun
- Categories: cs.LG

Abstract:

arXiv:2607.00680v1 Announce Type: new Abstract: We study distributed online submodular maximization
under partition matroid constraints, in which multiple agents select a limited number of actions
from their own subsets sequentially to maximize the cumulative value of a sequence of objective
functions. We develop a unified algorithmic framework that accommodates full-information and bandit
feedback models. For both feedback models, we prove that the proposed algorithms achieve sublinear
$(1-1/e)$-regret guarantees, which are comparable to those achieved by existing centralized
counterparts. Furthermore, to tackle the sampling violation issue caused by continuous relaxation
and rounding, we develop a bounded stochastic pipage rounding scheme and show that the probability
of sampling violation vanishes asymptotically. As a result, the cumulative sampling violation
remains sublinear in $T$, which is further shown to be not improvable under certain conditions.
Numerical results validate the theoretical findings in this paper.

### C177. AdaBoosting Text Prompts for Vision-Language Models

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00684
- Published: 2026-07-02
- Authors: Seokhee Jin, Changhwan Sung, Sunung Mun, Hoyoung Kim, Jungseul Ok
- Categories: cs.LG

Abstract:

arXiv:2607.00684v1 Announce Type: new Abstract: The classification accuracy of pretrained Vision-
Language Models (VLMs) relies on the quality of the text prompts. Handcrafted templates and Large
Language Model (LLM)-generated descriptions not only make predictions more interpretable, but also
enable reuse of the same prompts across heterogeneous VLMs. Recent works construct task-adapted text
prompts with a small number of labeled images. However, existing few-shot text prompting methods do
not explicitly focus on misclassified examples during prompt construction, leading to only marginal
improvements even as more shots become available. To fully exploit few-shot supervision, we propose
Text Prompt Boosting (TPB), an AdaBoost-inspired framework that treats each text-prompt-based
classifier as a weak learner and sequentially aggregates them into a strong ensemble by explicitly
targeting hard, misclassified examples. Extensive experiments show that TPB preserves task-
intrinsic, model-agnostic cues in text space, enabling robust cross-model transfer. Across eleven
classification benchmarks, TPB improves accuracy on the source model and preserves shot-driven gains
when transferred to larger, more capable VLMs, where existing methods struggle to sustain such
improvements.

### C178. Generative Refinement for Low-Budget Black-Box Optimization

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00691
- Published: 2026-07-02
- Authors: Edouard R. Dufour, Pascal Fua
- Categories: cs.LG

Abstract:

arXiv:2607.00691v1 Announce Type: new Abstract: Black-box optimization is a fundamental science and
engineering tool that makes it possible to optimize objectives without gradient information.
Unfortunately, as it often requires many function evaluations, it can be challenging when each one
is costly. This is especially true when the evaluation function is noisy or failure-prone, and when
high-performing solutions are confined to thin, curved, or disconnected regions of the search space.
Existing methods leveraging generative models to navigate these subspaces are built to sample from
reward-aligned distributions. As a result, they require a large number of evaluations to align their
sampler effectively, making them impractical in low-budget settings. We propose SPARROW, an
algorithm that completely decouples the generative prior from the reward signal. SPARROW can use any
sampler with a known corruption process and trained on unevaluated data, as a fixed, structured
proposal operator. Optimization proceeds by rank-based guidance over an archive of evaluated
candidates. SPARROW can navigate complex geometries, handle unreliable reward signals, and perform
effective optimization under very low evaluation budgets. We provide asymptotic convergence
guarantees over the sampler support and demonstrate strong empirical performance on problems with
unreliable rewards and geometrically complex landscapes.

### C179. Detecting the Undetectable: Enhancing Unsupervised time series Anomaly Detection via Active Learning

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00720
- Published: 2026-07-02
- Authors: Seung Hun Han, Hyeongwon Kang, Jinwoo Park, Pilsung Kang
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00720v1 Announce Type: new Abstract: Despite the increasing sophistication of industrial
AI systems, the ability to reliably detect subtle and noisy anomalies in complex time series data
remains a critical yet unresolved challenge. In large-scale industrial applications, labeling time
series data is often prohibitively expensive and time-consuming, making unsupervised learning a
practical and widely adopted approach. However, existing unsupervised methods frequently struggle to
distinguish near-normal anomalies from normal patterns and are vulnerable to noise contamination
within normal samples. To address these limitations, we propose a novel framework that leverages
active learning to iteratively enhance the performance of unsupervised models. Our framework's core
contributions are (1) a masked time-series reconstruction feedback strategy that forces the model to
learn robust temporal dependencies, and (2) a minimax learning strategy that promotes robustness by
differentially treating normal and abnormal samples. This process encourages the model to better
capture the dynamics of subtle and noisy patterns. The proposed framework is evaluated across 28
test cases involving four multivariate time-series datasets and seven unsupervised backbone models.
Experimental results demonstrate a 12.39% improvement in AUC compared to the original models,
confirming that our method can be readily integrated into existing unsupervised reconstruction-based
anomaly detection systems to significantly enhance their performance.

### C180. LLM-Guided ODE Discovery and Parameter Inference from Small-Cohort Aggregate Data

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00733
- Published: 2026-07-02
- Authors: Hanning Yang, Meropi Karakioulaki, Lennart Purucker, Tim Litwin, Cristina Has, Moritz Hess
- Categories: cs.LG, cs.AI

Abstract:

arXiv:2607.00733v1 Announce Type: new Abstract: Mechanistic modeling via ordinary differential
equations (ODEs) provides interpretable descriptions of complex dynamics and enables inference of
underlying mechanisms, which is particularly valuable in clinical settings. However, in rare
diseases, both the structure and parameters of the model are typically unknown, while individual-
level data is scarce, noisy, heterogeneous, and subject to privacy constraints. In such settings,
population-level summary statistics provide a practical privacy-preserving data representation,
while capturing heterogeneity further requires modeling parameters as distributions rather than
fixed values. Yet no existing method jointly discovers ODE structure and refines parameter
distributions solely from summary statistics. We present AgentODE, an end-to-end framework that
addresses this gap. An LLM proposes candidate ODE structures, while a tool-augmented inference agent
iteratively refines parameter distributions through a diagnosis--update loop, operating on
population-level summary statistics alone. We evaluate AgentODE on three benchmark problems across
different fields and two clinical datasets, including the rare disease recessive dystrophic
epidermolysis bullosa (RDEB), with only 231 observations across 46 patients. AgentODE recovers
functionally consistent ODE structures across all settings, and experiments on RDEB demonstrates
that in sparse and noisy data settings reasoning from summary statistics promotes mechanistically
principled structure discovery, whereas baselines with individual-level data access recover
implausible structures despite better predictive performance. AgentODE opens new possibilities for
mechanistic modeling of rare diseases directly from population-level summary statistics, where data
scarcity and privacy constraints have traditionally limited such analyses.

### C181. MosaicKV: Serving Long-Context LLM with Dynamic Two-D KV Cache Compression

- Source: arXiv Computer Science - Machine Learning
- Link: https://arxiv.org/abs/2607.00760
- Published: 2026-07-02
- Authors: Sheng Qiang, Ruiwei Chen, Yinpeng Wu, Jinyu Gu, Zhichao Hua, Yubin Xia, Binyu Zang, Haibo Chen
- Categories: cs.LG, cs.DC

Abstract:

arXiv:2607.00760v1 Announce Type: new Abstract: Long-context LLM services now sustain prompts with
hundreds of thousands to millions of tokens, making the key-value (KV) cache a first-order serving
cost. Because the cache grows linearly with context length, it can exhaust GPU memory, force smaller
batches, and reduce serving throughput. Prior KV cache compression techniques typically target only
the sequence dimension or only the channel dimension, which leaves limited headroom as context
windows scale. Compressing both dimensions promises higher memory reduction, but applying the two
forms of compression directly leads to significant accuracy loss. This paper introduces MosaicKV, a
dynamic two-D (dimensional) KV cache compression system for extremely long-context serving. MosaicKV
uses dynamic two-D compression to address the accuracy challenge, exploiting the non-uniform
importance distribution of elements within the KV cache. Instead of applying one compression pattern
globally, MosaicKV identifies important elements for each KV vector and selects compression
strategies at the granularity of KV cache segments. To address the performance challenge, where
fine-grained sparsity and compression management overhead can offset the gains from compression,
MosaicKV introduces compressed KV cache management. This mechanism uses underutilized GPU and CPU
resources to maintain compressed KV caches and accelerate attention computation. Evaluation on an
H800 GPU with multiple LLMs shows that MosaicKV delivers up to 16x attention speedup, 4.8x lower
decode latency, and 7.3x higher throughput than the uncompressed baseline. At the same time, it
reduces memory usage by 3x and incurs only 1.76% average accuracy loss on LongBench and RULER.

### C182. Collaborative Beam Hopping of Load Balancing and Interference Avoidance for Multi-GEO Satellite Systems Using QMIX

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11592728
- Published: 2026-07-01

Abstract:

Beam hopping (BH) is a pivotal technology for the dynamic reconfiguration of time-space-frequency
resources in multi-beam satellite (MBS) systems, significantly enhancing the on-orbit efficiency and
flexibility of payloads. However, the increasing demand for satellite communications leads to high
concurrency of multi-tasking and potential single-satellite overload under limited onboard payload
resources. Moreover, co-frequency interference (CFI) resulting from overlapping beam illumination
and bandwidth reuse adversely affects communication reliability and stability. To address these
overlooked issues, this paper proposes a collaborative multi-satellite BH (CMSBH) method for joint
load balancing and interference avoidance. Specifically, we formulate the problem as a multi-
objective optimization of throughput, delay fairness, and load balancing. Additionally, a novel
multi-level interference penalty mechanism is introduced to handle intra-satellite, inter-satellite,
and neighboring cell CFI. We then employ a centralized training and decentralized execution (CTDE)
framework using the QMIX model to learn a globally coordinated policy suitable for lightweight
onboard deployment. The effectiveness of the proposed method is verified through simulation
experiments.

### C183. Radio Resource Management for the Uplink of Hybrid Beamforming Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11589543
- Published: 2026-07-01

Abstract:

This paper studies radio resource management (RRM) for the uplink of a multi-channel cellular system
with hybrid beamforming based on analog beamforming using predefined codebooks and zero-forcing
digital beamforming. We first formulate a per-time slot joint RRM optimization problem, which
includes beam selection, user selection, power allocation, modulation and coding scheme selection,
and digital beamforming. A per-time slot formulation of the RRM problem is necessary because the
power budget of a user equipment (UE) needs to be allocated per time slot to its assigned channels
which are not known a priori, and because we consider the case where the number of radio frequency
chains is not large enough to select all possible analog beams, thereby requiring per-slot beam
selection. This problem can be solved for at most a few UEs because the number of variables grows
exponentially with the number of UEs. In order to obtain results with more UEs, we propose an
offline heuristic that reduces the runtime to obtain results by two orders of magnitude, while
achieving performance close to the joint optimization. This offline heuristic allows us to obtain
engineering insights on the impact of different system parameters as well as a target performance
that we use to validate the low-complexity online heuristic that we propose.

### C184. A Lightweight Gated Convolution and Attention Joint Source–Channel Coding Architecture for Bandwidth-Limited Wireless Image Transmission

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11589542
- Published: 2026-07-01

Abstract:

Deep learning-based joint source and channel coding (JSCC) is a good alternative to separation-based
schemes for wireless image transmission, especially when bandwidth is tight and the signal-to-noise
ratio (SNR) is low. However, most learned designs use one fixed backbone. Convolutional neural
networks (CNNs) work well at low SNR, but they have limited global context. Transformers can model
long-range structure, but they can be fragile and expensive. To this end, we propose Gated Mixture
of Convolution and Attention based JSCC (GMCA-JSCC), an adaptive and lightweight architecture that
blends convolution and attention using an SNR-driven gate. The attention path employs channel-
adaptive deformable stripe attention (CADSA), and the model applies multi-level SNR conditioning
across structural routing, feature-wise linear modulation, and attention hyperparameters, enabling
smooth adaptation from low to high SNR. Evaluated across standard datasets and over additive white
Gaussian noise (AWGN) and fading channels, GMCA-JSCC achieves strong fidelity and perceptual quality
with graceful rate–SNR–distortion trade-offs. Under AWGN on Kodak, Bjøntegaard delta rate (BD-rate)
results quantify substantial bandwidth savings at matched PSNR, reaching 44.5% relative to
DynamicJSCC and 48.7% relative to SwinJSCC w/SNR-adaptive (SA). We further conduct robustness
studies under more practical channel and receiver conditions. Ablations confirm the complementary
roles of convolution and attention and the benefit of explicit SNR adaptation, while parameter
count, floating-point operations (FLOPs), latency, and peak GPU memory remain practical for edge
deployment.

### C185. Mobile-Edge Computing in SAGINs: A Hybrid Action Space P-DDQN Algorithm for Joint Offloading and Resource Allocation

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11589540
- Published: 2026-06-30

Abstract:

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

### C186. IEEE Transactions on Communications Publication Information

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11586036
- Published: 2026-06-30

Abstract:

null

### C187. Stacked Intelligent Metasurface for End-to-End OFDM System

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11585963
- Published: 2026-06-29

Abstract:

Stacked intelligent metasurface (SIM) and dual-polarized SIM (DPSIM) enabled wave-domain signal
processing have emerged as promising research directions for offloading baseband digital processing
tasks and efficiently simplifying transceiver design. However, existing architectures are limited to
employing SIM (DPSIM) for a single communication function, such as precoding or combining. To
further enhance the overall performance of SIM (DPSIM)-assisted systems and achieve end-to-end (E2E)
joint optimization from the transmitted bitstream to the received bitstream, we propose an SIM
(DPSIM)-assisted E2E orthogonal frequency division multiplexing (OFDM) system, in which traditional
communication tasks such as channel coding, modulation, precoding, combining, demodulation, and
channel decoding are performed synchronously within the electromagnetic (EM) forward propagation.
Furthermore, inspired by the idea of abstracting real metasurfaces as hidden layers of a neural
network, we propose the EM neural network (EMNN) to enable the control of the E2E OFDM communication
system. In addition, transfer learning is introduced into the model training, and a training and
deployment framework for the EMNN is designed. Simulation results demonstrate that both SIM-assisted
E2E OFDM systems and DPSIM-assisted E2E OFDM systems can achieve robust bitstream transmission under
complex channel conditions. Our study highlights the application potential of EMNN and SIM
(DPSIM)-assisted E2E OFDM systems in the design of next-generation transceivers.

### C188. Front Cover

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11581338
- Published: 2026-06-26

Abstract:

null

### C189. Measurement-Based Spatial Channel Characterization and Analysis of Indoor RIS-Assisted mmWave MIMO Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11578400
- Published: 2026-06-25

Abstract:

This paper presents channel measurement campaigns and spatial channel characterization of
reconfigurable intelligent surface (RIS)-assisted millimeter-wave multiple-input multiple-output
(MIMO) systems. Utilizing a channel sounder and an RIS, the RIS-assisted MIMO channels are
constructed in an indoor non-line-of-sight scenario. By rotating a narrow-beam directional antenna
(DA) in the azimuth angle domain, the spatial signal distributions are captured. Meanwhile, multiple
comparative experiments, including: wideband vs narrowband (NB) and DA vs omnidirectional antenna,
are conducted. The influence of RIS deployment and different coding schemes is considered. Based on
such channel realizations, spatial channel metrics, including the power azimuth spectrum (PAS), root
mean square angular spread (RMS AS), root mean square delay spread (RMS DS), spatial correlation
coefficient (SCC), effective rank, and etc., are thoroughly investigated. Measurement results show
that, using the DA, NB signal, and beamforming provided by the RIS contributes to a lower RMS DS, a
higher SCC, and a lower effective rank. A truncated Laplacian function is used to describe the PAS,
indicating prominent signal strength improvements in both the primary direction facing RIS and the
opposite direction to RIS. The RMS ASs are well-fitted by a generalized extreme value distribution,
which manifest a distance-dependent variation in the space domain.

### C190. Covert MISO-VLC Systems: Leveraging Optical Reconfigurable Intelligent Surfaces for Enhanced Security

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11578434
- Published: 2026-06-25

Abstract:

As an advanced privacy-preserving solution for indoor wireless networks, covert visible light
communication (VLC) can safeguard confidential data by obscuring transmission traces from
surveillance entities. This paper investigates a covert multiple-input single-output (MISO)-VLC
system enhanced by dual optical reconfigurable intelligent surfaces (RISs). The system comprises
multiple access points (APs), a legitimate user (Bob), and a warden (Willie), where both the mirror-
based RIS (mRIS) and liquid crystal-based RIS (LC-RIS) are deployed to reconfigure the optical
propagation environment to improve covertness. Based on binary hypothesis testing and information-
theoretic principles, we derive closed-form covertness constraints for two distinct scenarios: (i)
considering peak power constraints only, and (ii) incorporating both peak and average power
constraints. Subject to these constraints, we formulate an achievable rate maximization problem that
jointly optimizes orientation configuration of the mRIS, the refractive index of the LC-RIS, and the
AP-mRIS association. By exploiting optical transmission characteristics, the problem is decoupled
into three tractable subproblems and solved via a low-complexity Geometrically-Driven Decoupling
Optimization (GDDO) algorithm. Simulation results demonstrate that the proposed dual-RIS-assisted
scheme achieves 10 times higher covert rates than single-RIS and non-RIS baselines.

### C191. AIRMap: AI-Generated Radio Maps for Wireless Digital Twins

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11575744
- Published: 2026-06-24

Abstract:

Accurate, low-latency channel modeling is essential for real-time wireless network simulation and
digital-twin applications. Traditional modeling methods like ray tracing are however computationally
demanding and unsuited to model dynamic conditions. In this paper, we propose AIRMap, a deep-
learning framework for ultra-fast radio-map estimation, along with an automated pipeline for
creating the largest radio-map dataset to date. AIRMap uses a single-input U-Net autoencoder that
processes only a 2D elevation map of terrain and building heights.Trained on 1.2M Boston-area
samples and validated across four distinct urban and rural environments with varying terrain and
building density, AIRMap predicts path gain with under 4 dB RMSE in 4 ms per inference on an NVIDIA
L40S —over $100\times $ faster than GPU-accelerated ray tracing based radio maps.A lightweight
calibration using just 20% of field measurements reduces the median error to approximately 5%,
significantly outperforming traditional simulators, which exceed 50% error.Integration into the
Colosseum emulator and the Sionna SYS platform demonstrate near-zero error in spectral efficiency
and block-error rate compared to measurement-based channels. These findings validate AIRMap’s
potential for scalable, accurate, and real-time radio map estimation in wireless digital twins.

### C192. Deep Learning-Based Joint Space–Time–Frequency Domain Channel Prediction for Cell-Free Massive MIMO Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11578173
- Published: 2026-06-24

Abstract:

The cell-free massive multi-input multi-output (CF-mMIMO) is a promising technology for the sixth
generation (6G) communication systems. Channel prediction will play an important role in obtaining
the accurate CSI to improve the performance of CF-mMIMO systems. This paper studies a deep learning
(DL) based joint space-time-frequency domain channel prediction for CF-mMIMO. Firstly, the
prediction problems are formulated, which can output the multi-step prediction results in parallel
without error propagation. Then, a novel channel prediction model is proposed, which adds frequency
convolution (FreqConv) and space convolution (SpaceConv) layers to Transformer-encoder. It is able
to utilize the space-time-frequency correlations and extract the space correlation for irregular AP
deployments. Next, we generate simulated datasets with different sizes of service areas, UE
velocities and scenarios, and utilize the correlation analysis and cross-validation to determine the
optimal hyper-parameters. According to the optimized hyper-parameters, the prediction accuracy and
computational complexity are evaluated based on simulated datasets. It is indicated that the
prediction accuracy of the proposed model is higher than that of traditional models, and its
computational complexity is lower than that of traditional Transformer model. After that, the
impacts of space-time-frequency correlations and signal-to-noise ratio (SNR) on prediction accuracy
are studied. Finally, realistic datasets in a high-speed train (HST) long-term evolution (LTE)
network are collected to verify the prediction accuracy. The verification results demonstrate that
it also achieves higher prediction accuracy compared with traditional models in the HST LTE network.

### C193. Latency Minimization for URLLC in MEC-Enabled IoT Networks With Multi-Connectivity

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11578171
- Published: 2026-06-24

Abstract:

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

### C194. Resource Management and Circuit Scheduling for Distributed Quantum Computing Interconnect Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11578134
- Published: 2026-06-24

Abstract:

Distributed quantum computing (DQC) has emerged as a promising approach to overcome the scalability
limitations of monolithic quantum processors in terms of computational capability. However,
realising the full potential of DQC requires effective resource management and circuit scheduling.
This involves efficiently assigning each circuit to a subset of quantum processing units (QPUs),
based on factors such as their computational power and connectivity. In heterogeneous DQC networks
with arbitrary connectivity topologies and non-identical QPUs, this becomes a complex challenge.
This paper addresses resource management and circuit scheduling in such settings, with a focus on
computing resource allocation in a quantum data centre. We propose circuit scheduling algorithms
based on Mixed-Integer Linear Programming (MILP). Our MILP model accounts for errors arising from
inter-QPU communication. In particular, the proposed schemes consider key factors, including network
topology, QPU capacities, and quantum circuit structure, to make efficient scheduling and allocation
decisions. Simulation results demonstrate that our proposed algorithms significantly improve circuit
execution time and scheduling efficiency (measured by makespan and throughput), while also reducing
inter-QPU communication overhead, compared to baseline strategies. This work provides valuable
insights into resource management strategies for scalable and heterogeneous DQC systems.

### C195. Distribution Deviation-Aware Split Federated Learning in Resource-Limited Wireless Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576079
- Published: 2026-06-24

Abstract:

The escalating complexity of deep neural networks introduces substantial challenges to deploying
federated learning (FL) in resource-limited edge environments. To address these limitations, split
federated learning (SFL) has emerged as a promising paradigm, alleviating client-side computational
and communication burdens via strategic model splitting, and periodically aggregating client-side
and server-side models consistent with the principles of FL. Nevertheless, existing SFL frameworks
encounter significant performance degradation arising from data heterogeneity and imbalance, client
heterogeneity, as well as constrained wireless resources. To overcome these issues, this paper
introduces a novel data distribution deviation-aware split federated learning (DA-SFL) framework.
DA-SFL dynamically adjusts aggregation weights according to the deviation of clients’ data
distributions from a global distribution, effectively mitigating biases induced by data imbalance
and heterogeneity. Furthermore, we theoretically establish the convergence bound of DA-SFL under a
non-convex loss function setting, demonstrating that minimizing the data deviation in each training
round enhances learning efficacy. Motivated by this, we formulate a mixed-integer nonlinear
programming to optimize learning performance under long-term energy constraints. Leveraging the
Lyapunov optimization framework, we decompose the problem into a series of tractable subproblems in
each learning round, and propose efficient algorithms to find the client scheduling, adaptive cut
layer selection, bandwidth allocation, and aggregation weighting policies. Extensive experimental
evaluations conducted on Fashion-MNIST, CIFAR-10, and CINIC-10 datasets across diverse scenarios of
data heterogeneity and imbalance demonstrate that DA-SFL significantly outperforms baselines
regarding test accuracy, time and energy efficiency, while exhibiting notable robustness and
scalability.

### C196. Novel Synchronization Scheme Based on Pilot Sharing in Cell-Free Massive MIMO Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11575710
- Published: 2026-06-23

Abstract:

This paper analyzes the impact of pilot-sharing scheme on synchronization performance in a scenario
where several slave access points (APs) with uncertain carrier frequency offsets (CFOs) and timing
offsets (TOs) share a common pilot sequence. First, the Cramer-Rao bound (CRB) with pilot
contamination is derived for pilot-pairing estimation, revealing the impacts of pilot contamination
on synchronization performance. Furthermore, a maximum likelihood algorithm is presented to estimate
the CFO and TO among the pairing APs. Then, to minimize the sum of synchronization errors, we
jointly optimize the cluster classification, synchronization overhead, and pilot-sharing scheme,
while simultaneously considering the overhead and each AP’s synchronization requirements. To solve
this NP-hard problem, we simplify it into two sub-problems, namely cluster classification problem
and the pilot sharing problem. To strike a balance between synchronization performance and overhead,
we first classify the clusters by using the K-means algorithm relying on the derived intra-cluster
distance, and propose a criterion to find a good set of master APs. Then, the pilot-sharing scheme
is obtained by using the swap-matching operations. Simulation results validate the accuracy of our
derivations and demonstrate the effectiveness of the proposed scheme over the benchmark schemes.

### C197. RIS-Based QAM Modulation via Composite PSK Spatial Superposition and Grouping Optimization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11575764
- Published: 2026-06-23

Abstract:

Reconfigurable intelligent surface (RIS)-based modulation simplifies massive multiple-input
multiple-output transmitter architectures, thereby providing a cost-effective and energy-efficient
solution for the sixth-generation communications. However, achieving high data rates while ensuring
low-complexity hardware implementation remains a key challenge. To address this, we propose a
hardware-friendly spatial modulation scheme, termed composite phase-shift keying quadrature
amplitude modulation (CPSK-QAM). In CPSK-QAM, the desired square QAM symbol is decomposed into
multiple independent quadrature PSK (QPSK) components, with each component transmitted by a group of
RIS elements whose size corresponds to its amplitude level. These QPSK components are coherently
combined at the receiver to reconstruct the intended QAM symbol. Furthermore, to mitigate the
performance degradation resulting from constellation distortion—primarily caused by amplitude
fluctuations of each signal component induced by non-line-of-sight (NLoS) paths—we propose a
grouping optimization strategy. Additionally, conventional zero-forcing detection is enabled in
CPSK-QAM to reduce the computational complexity and channel state information demands at the
receiver. Theoretically, we derive closed-form expressions for the average symbol error rate (SER),
including an upper bound without grouping optimization and a lower bound with grouping optimization.
Simulation results validate our analysis, demonstrating that CPSK-QAM outperforms state-of-the-art
counterparts in terms of SER and robustness in Rician fading channels with non-negligible LoS
components.

### C198. A Two-Timescale Framework of Transmission Design for Cooperative ISAC Networks

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11575749
- Published: 2026-06-23

Abstract:

To fully exploit the performance potential of multi-static cooperative integrated sensing and
communication (ISAC) networks, this paper investigates the joint optimization of base station (BS)
mode selection, user association, and transmit beamforming design. However, most existing studies
have neglected the impact of frequent BS mode switching, and the associated complexity and
information feedback overhead. To address this limitation, a two-timescale (TTS) transmission
framework is proposed to minimize the total transmit power while satisfying the quality-of-service
(QoS) requirements for both sensing and communication functionalities. Specifically, in the long-
timescale (LTS) design, BS operation modes are optimized based on the statistical channel state
information (CSI) of all links, whereas in the short-timescale (STS) design, user association and
transmit beamforming are jointly optimized using instantaneous CSI (I-CSI) under the pre-determined
BS modes. To solve the resulting non-convex optimization problems at different timescales, both a
near-optimal algorithm and a low-complexity suboptimal algorithm are developed. The near-optimal
algorithm is theoretically proven to converge to the global optimum for the STS subproblem, while
the suboptimal algorithm achieves only polynomial-time computational complexity. Furthermore, the
proposed algorithms are extended to scenarios with imperfect CSI and multi-target sensing.
Simulation results demonstrate that, compared with the benchmark scheme, the proposed near-optimal
algorithm reduces the total transmit power by approximately 30%, while maintaining a feasibility
rate above 90%. Moreover, the low-complexity algorithm achieves an approximate $\mathcal {O}(N^{3})$
reduction in computational complexity relative to the benchmark.

### C199. Semantic Communication Over MIMO Channels via Score-Based Reverse Mean Propagation

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11575741
- Published: 2026-06-23

Abstract:

This paper introduces a novel multiple-input multiple-output (MIMO) semantic communication system by
leveraging the advanced score-based generative model. The proposed system features a deep neural
network (DNN)-based encoder at the transmitter and a score-based decoder at the receiver, where the
latter directly reconstructs source data from channel outputs without intermediate signal detection.
We establish a unified Bayesian formulation for transceiver design rooted in the information-
maximization principle. Based on this formulation, we propose a novel receiver framework which
directly reconstructs the source data from raw channel outputs. We formulate a variational inference
problem for receiver design and develop a principled score-based decoding algorithm, which
generalizes reverse mean propagation (RMP) by incorporating the coding and channel constraints in
likelihood calculations. With the proposed score-based receiver, we further discuss the channel-
adaptive transmitter design with known channel state information (CSI) by combining channel-adaptive
encoding with learned precoding. Experimental results on the FFHQ dataset demonstrate significant
improvements in perceptual metrics over existing benchmarks, validating the effectiveness of the
proposed approach in achieving high-fidelity image transmission.

### C200. Sparse Channel Estimation for SIM-Based mmWave Near-Field Communications

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11575748
- Published: 2026-06-23

Abstract:

Accurate acquisition of channel state information (CSI) is essential for fully harnessing the
potential of stacked intelligent metasurfaces (SIMs) in communication systems. In this paper, we
address the channel estimation (CE) problem in SIM-based multi-user (MU) millimeter-wave (mmWave)
near-field communication systems. To address the severe path loss and blockage in mmWave
communication systems, many meta-atoms are typically integrated into each layer of the SIM. Then,
the number of radio frequency (RF) chains at the base station (BS) is fewer than that of meta-atoms
per layer, resulting in an underdetermined problem. Additionally, the increase in the number of
meta-atoms in each layer expands the SIM’s near-field region, leading to the user equipment (UEs)
being mostly situated in this region, necessitating precise modeling of the channel under the
spherical wavefront assumption. To address these issues, we introduce a compressed sensing
(CS)-based CE protocol to tackle the underdetermined problem. In contrast to the traditional CS-
based estimation framework, we investigate a polar-domain channel representation to tackle the
severe energy spread effect of the classical angular-domain channel representation in near-field
communication systems. Specifically, we design a novel polar-domain transform matrix for uniform
planar arrays (UPAs), thereby transforming the CE problem into a sparse recovery task of the paths’
support set and complex gains. To overcome the limitations of the sparse Bayesian learning (SBL)
framework in tackling high-dimensional dictionaries, we propose a low-complexity polar-domain SBL
(LCPD-SBL) algorithm, which significantly reduces computational complexity without compromising
estimation accuracy. Numerical simulation results demonstrate that the proposed polar-domain
transform matrix yields a better estimation accuracy than traditional angular-domain approaches.
Additionally, the proposed LCPD-SBL algorithm can be faster than existing SBL methods by up to
$4\times $ while sustaining the same estimation performance.

### C201. Improving Reliability and Range of Underwater QKD With Optical Intelligent Reflecting Surfaces

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11576058
- Published: 2026-06-23

Abstract:

Underwater quantum key distribution (QKD) is emerging as a critical enabler for secure communication
in submerged environments. However, conventional underwater QKD systems are fundamentally
constrained by the requirement of line-of-sight (LoS) optical paths, which are often obstructed by
terrain, particulates, or mobility. To address this challenge, we propose a novel architecture based
on an optical intelligent reflecting surface (OIRS), which enables non LOS (NLoS) underwater quantum
communication through dynamic beam redirection. We develop a comprehensive composite channel model
that jointly incorporates wavelength-dependent attenuation, geometric misalignment loss (GML), and
turbulence-induced fading. Closed-form expressions for the end-to-end transmittance distribution are
derived using Meijer-G and Fox-H functions. Leveraging this framework, we obtain analytical
expressions and simulation-validated bounds for the average quantum bit error rate (QBER) and secret
key rate (SKR) under both discrete-variable (DV) and continuous-variable (CV) QKD protocols.
Extensive Monte Carlo (MC) simulations confirm the accuracy of the theoretical models and reveal the
critical impact of water turbidity, misalignment, and thermal noise. The results demonstrate that
the OIRS-assisted architecture significantly extends the operational range of underwater QKD, paving
the way for practical and secure quantum communication in complex aquatic environments.

### C202. FMCW-Based Integrated Sensing and Communication System: Design, Implementation, and Experimental Measurements

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576100
- Published: 2026-06-23

Abstract:

This study proposes a radar-centric integrated sensing and communication (ISAC) system that utilizes
a two-layer modulation scheme for vehicular networks. Frequency-modulated continuous wave (FMCW)
chirps are jointly modulated via phase modulation (PM) and index modulation (IM) to transmit data
while maintaining sensing as the primary function. Moreover, a novel radar signal processing
technique is developed to mitigate the impacts of IM and PM on sensing accuracy, alongside a
communication receiver architecture designed to demodulate IM and PM data within FMCW chirps
successfully. System performance is evaluated through simulations in the 2.4 GHz and 24 GHz bands
under Doppler effects, achieving communication throughputs of 25 Mbps and 50 Mbps, respectively.
Furthermore, a proof-of-concept hardware implementation is realized, and experimental measurements
are performed via a loopback cable to verify the feasibility of the architecture. Finally, it
evaluates the fundamental trade-off between communication throughput, sensing accuracy, and out-of-
band emission, demonstrating the system’s flexibility to dynamically adjust waveform parameters to
meet various operational requirements.

### C203. Generalized Coordinated Learning for Radio Resource Management in Dense D2D Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576066
- Published: 2026-06-23

Abstract:

Dense device-to-device (D2D) communication networks with a huge number of directly communicating
devices necessitate an efficient radio resource management to maximize network performance. To this
end, we first propose a novel intelligent channel reuse based on deep deterministic policy gradient
(DDPG) to maximize efficiency of the radio resource usage. In the real-world, any channel reuse
inevitably imposes additional interference requiring to i) allocate properly transmission power at
individual reused channels and ii) knowledge of a high number of interference channels among
devices. Such practical challenges are addressed in existing literature commonly via deep neural
networks (DNNs). However, simple coexistence of multiple naturally sub-optimal machine learning
models, such as DNN for channel quality prediction, DNN for transmission power allocation, and DDPG
for channel reuse leads to a problem with a propagation of inevitable small errors in the prediction
by individual models. Consequently, even a small error in the decision taken by one model can
mislead decisions taken by other models. To solve this challenge, we further propose a low-
complexity Generalized Coordinated Learning (GCL) allowing a coordination of multiple light-weight
machine learning models. The GCL employs feedback loops among machine learning models to jointly
optimize multiple radio resource management parameters in a coordinated way with awareness of
decisions taken by other models. Simulation results demonstrate that the proposed GCL reaches near-
optimal performance even in dense D2D networks and improves sum capacity and ratio of users meeting
their required communication capacity by up to 69.6% and 22.1%, respectively, compared to state-of-
the-art works.

### C204. A Low-Complexity Parallel Hybrid Decoder for Primitive Rateless Codes

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576071
- Published: 2026-06-23

Abstract:

In this paper, we present a parallel hybrid decoder for decoding primitive rateless (PR) codes. The
proposed decoder integrates multiple-bases belief propagation (MBBP) with low-order ordered-
statistics decoding (OSD), effectively reducing the complexity associated with high-order OSD,
especially for low-rate codes operating in low signal-to-noise ratio (SNR) regimes. We evaluate the
block error rate (BLER) performance of the decoder and propose an optimization method using a
genetic algorithm to generate diverse parity-check matrices that further minimize the BLER.
Simulation results demonstrate that PR codes decoded with the proposed low-complexity parallel
hybrid decoder achieve performance very close to the normal approximation (NA) benchmark. PR codes,
being adaptable to any desired length and rate, coupled with the proposed decoder, emerge as a
promising solution for short-packet communication scenarios demanding stringent latency and
reliability.

### C205. Achievable Covert Rate of MIMO Fading Channels With Discrete Constellation Inputs

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576106
- Published: 2026-06-23

Abstract:

Covert communication, which aims to hide the existence of communication behavior, has attracted
significant interest for its potential in information security. While recent existing works have
characterized the covert rate over multiple-input-multiple-output (MIMO) additive white Gaussian
noise (AWGN) channels, they do not consider the impact of constellation inputs within practical
systems. In this work, we investigate covert MIMO communication with discrete constellation inputs
through a probabilistic-constellation-shaping framework in a quasi-static block-fading setting. We
derive a closed-form expression for the covert rate by combining the Kullback-Leibler (KL)
divergence and mutual information, and we further explore the outage covert rate. Our key findings
are as follows: 1) the leading-order terms of mutual information and KL divergence in covert
communication depend on the statistical parameters of the constellation inputs; 2) a necessary
condition for achieving covert rates that follow the square-root law scaling is identified; and 3)
equiprobable distribution combined with symmetric constellation sets (e.g., $N$ -PSK and $N$ -QAM)
is the optimal input distribution. Numerical simulation results validate these findings and
demonstrate the effectiveness of our approach.

### C206. Movable Antenna-Based Phased Array: Beam Pattern Synthesis and Experimental Validations

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11575695
- Published: 2026-06-23

Abstract:

In this paper, we propose a novel phased array with movable antennas (PAMA), which achieves phase
shifting by adjusting the physical positions of antenna elements, thus eliminating the insertion
loss introduced by traditional digital phase shifters. A periodic approximation-based beampattern
synthesis (PABS) method is developed to synthesize the desired beampattern. It exploits the
approximate periodicity of the array response to obtain a high-quality initialization of the loss
function via discrete optimization over antenna positions, followed by refinement using projected
gradient descent (PGD). We show that the beamwidth decreases as the main lobe deviates from the
array normal and derive explicit beamwidth expressions based on Chebyshev polynomials. The Lipschitz
continuity of the loss gradient is also analyzed to establish convergence of the proposed algorithm.
Simulation results demonstrate improved beam concentration, reduced beamwidth, and enhanced multi-
beam uniformity compared to conventional phase shifter-based arrays. Experimental results based on a
$4 \times 4$ prototype further validate the effectiveness of the proposed approach. In addition, the
step size, operating speed, and power consumption of a typical stepper motor are analyzed, further
demonstrating the reliability and practical feasibility of the proposed scheme.

### C207. Location-Aware Beam Allocation for Robust Beam Alignment in Low-SNR Environments

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576094
- Published: 2026-06-23

Abstract:

This paper presents a location-aware robust beam alignment technique in low signal-to-noise ratio
(SNR) environments. The core strategy of our technique is to repeatedly transmit the most probable
beam candidates to reduce the beam misalignment probability induced by noise. To achieve this, a
deep neural network is employed to learn the prior probability of the optimal beam at each location.
The beam misalignment probability is then analyzed based on this channel prior, forming the basis
for a joint optimization problem. Specifically, for a given beam training overhead, both the
selection of beam candidates and the number of repetitions for each candidate are optimized. A
closed-form solution is derived for a special case with two beam candidates, and an efficient
algorithm is developed for general cases with multiple beam candidates. The proposed framework is
further extended to optimize the overall beam training overhead, maximizing the expected effective
achievable rate. Simulation results using the realistic DeepMIMO dataset demonstrate the superior
performance of our technique in dynamic low-SNR communication environments when compared to existing
beam alignment techniques.

### C208. Multi-User Information Retrieval via a Multi-Antenna Relay: Network Coding and Transceiver Design

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576082
- Published: 2026-06-23

Abstract:

We propose a novel coding framework for multi-user information retrieval in a multi-input single-
output (MISO) setup, assisted by a multi-antenna base station (BS) that operates as a half-duplex
amplify-and-forward relay without direct access to the distributed data. In the uplink (UL) phase,
users first transmit missing data fragments to the BS. Using optimized UL combiners and downlink
(DL) precoders, the BS forms multicast codewords and forwards tailored combinations of these
components in DL so each user can recover its desired data. Our model generalizes the multi-group
multi-way relaying, where unlike the existing methods that use analog network coding (ANC) in DL, we
employ ANC in both UL and DL. Inspired by coded caching (CC), our model optimizes UL/DL
transmissions and transceivers to minimize end-to-end (E2E) delivery time. As the E2E optimization
is intractable, we decouple it into two subproblems: first, design the UL combiners and transmit
powers to maximize the minimum effective signal-to-interference+noise ratio (SINR) of the data
fragments included in the multicast codewords required for DL; second, using optimized UL
parameters, design the DL precoders to maximize the achievable SINR of data fragments in DL,
resulting in minimizing the E2E delay. At high signal-to-noise ratio (SNR), the degree-of-freedom
for UL and DL matches the optimal one achievable in a conventional MISO-CC system with centralized
BS access. Comparative finite-SNR evaluations show that, by exploiting spatial multiplexing and CC
gains, our model consistently outperforms baseline schemes, achieving minimum E2E delay, or maximum
E2E rate.

### C209. TMA Beamforming Optimization for Make-Before-Break Handover at the LEO User Terminal

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576103
- Published: 2026-06-23

Abstract:

Receive Beamforming (BF) allows LEO User Terminals (UTs) to track satellites and maintain gain. It
also triggers Handover (HO) when elevation angles drop below critical levels. Conventional phased
arrays based on variable phase shifters face cost and complexity challenges, limiting their
practical deployment. Inspired by its simplicity and effectiveness, this paper proposes using a
Time-Modulated Array (TMA) and investigates its harmonics for seamless HO between satellites. We
propose a low-signaling-overhead, dynamic single-dual-connectivity framework to mitigate signal
fluctuations and HO interruptions under strict hardware cost and complexity constraints. We
formulate the TMA switching parameters as a constrained fractional-quadratic function, an inherently
nonconvex problem. We reformulate the problem into a tractable form using the Taylor method and
Successive Convex Approximation (SCA), and then solve it with a disciplined convex programming
solver, CVX/MOSEK. To validate SCA, we compare it against a standard constrained nonlinear
programming solver. The numerical results show that the proposed method provides robust HO
performance with a low-cost, low-complexity TMA.

### C210. Layered RIS-Assisted System: Statistical Analysis of Spatial Correlation Over Composite Channels

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576076
- Published: 2026-06-23

Abstract:

Reconfigurable intelligent surfaces (RISs) offer a novel paradigm for wireless communication by
effectively manipulating the propagation environment. This paper proposes a layered design for a
multi-RIS-assisted system, where a structured principle establishes line-of-sight (LOS) links
between successive RISs, enabling cascaded signal reflections. The channels between the base station
and RIS, as well as between RIS and user equipment, are modeled as correlated fading, while inter-
RIS links are pure LOS. To evaluate system performance, the probability density function (PDF) and
cumulative distribution function (CDF) of the signal-to-noise ratio (SNR) are derived. In
particular, exact expressions are obtained for Rayleigh fading under the fully correlated case. For
general and uncorrelated scenarios (including both Rician and Rayleigh fading), the sums of the
channel amplitudes are approximated as Gamma-distributed random variables, which enables tractable
analysis of the cascaded channel product. To address numerical instability in direct PDF evaluation,
a stable numerical formulation is also developed. Extensive simulations validate the theoretical
models and show the impact of spatial correlation under different fading conditions. Furthermore,
the impact of imperfect channel state information is investigated. Results show that angular
mismatch leads to a rate loss that increases with the number of RIS elements due to beam narrowing,
whereas CSI uncertainty introduces a nearly constant loss determined by its variance.Increasing the
number of cascaded RIS hops introduces additional path loss, but remains important for bypassing
severe blockages.

### C211. Toward Secure Reflection: A Survey on Physical Layer Security in Backscatter Communications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11575589
- Published: 2026-06-23

Abstract:

Backscatter communication (BC) has emerged as a promising technology for low-cost and ultra-low-
power wireless applications. However, the inherent openness of wireless channels, the passive
reflection characteristics of BC systems, and stringent resource constraints introduce significant
security vulnerabilities. Conventional cryptographic solutions are often impractical due to their
high computational complexity, while physical layer security (PLS) offers lightweight and cost-
effective security guarantees. Despite the growing interest, a comprehensive survey on PLS
techniques for BC systems remains lacking. This paper presents the first comprehensive survey on PLS
techniques for BC systems, encompassing Physical Layer Authentication (PLA), Physical Layer Key
Generation (PLKG), Physical Layer Secure Transmission (PLST), and Physical Layer Anti-Jamming
Transmission (PLAJT), along with the integration of emerging technologies such as Reconfigurable
Intelligent Surfaces (RIS) and autonomous aerial vehicles (AAVs). Structured around the unique
constraints and security implications of BC systems, this survey contributes three distinctive
perspectives: a BC-specific threat model grounded in intrinsic security characteristics, a practical
evaluation framework, and a cross-paradigm analysis revealing complementarities and performance
differences of different PLS paradigms. Specifically, this paper first introduces the fundamental
principles of BC systems. It identifies the impact of system characteristics on security performance
and summarizes existing potential security threats. It also elaborates on the core principles and
basic concepts of PLS, RIS and AAV technologies. This paper further establishes a classification
framework of PLS systems suitable for BC scenarios and constructs a complete evaluation criterion
system to support systematic qualitative and quantitative analysis of existing research works. With
the established classification framework and evaluation criterion system, this paper conducts a
systematic review on state of the art PLS solutions for BC systems published in recent years. This
review clarifies the mainstream prerequisite assumptions and essential performance trade-offs widely
adopted in the design of PLS for BC systems. This paper also outlines the design principles of PLS
for BC systems. It provides system designers with a comprehensive analytical perspective to further
promote research on BC system oriented PLS technologies. This paper finally summarizes a set of
important open challenges and presents targeted future research directions.

### C212. Rethinking the PAPR Pitfall in Deep Learning-Based Semantic Communication Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11574593
- Published: 2026-06-22

Abstract:

The high peak-to-average power ratio (PAPR) remains a persistent challenge in orthogonal frequency
division multiplexing (OFDM) systems. Traditional PAPR analysis assumes that the OFDM time-domain
signal follows a complex Gaussian distribution, based on the summation of quadrature amplitude
modulation (QAM)-modulated symbols. However, this assumption no longer holds in semantic
communication (SemCom) systems due to their non-Gaussian outputs from the deep learning (DL)
networks. In this paper, we investigate the PAPR characteristic in SemCom systems and propose a
simple yet effective DL network structure of semantic encoder. Specifically, we find that the output
features produced by the DL-based semantic encoder follow an $\alpha $ -stable distribution (
$\alpha \lt 2$ ), exhibiting heavier tails compared to the Gaussian distribution ( $\alpha =2$ ).
Based on this finding, we propose a novel PAPR analysis framework that shifts the focus from
conventional peak-to-average metrics to a statistical characterization of the tail behavior of
signal peaks. Within this framework, we derive a theoretical upper bound on the peak envelope of
OFDM signals, indicating that high-PAPR events are more likely in SemCom than in traditional
communication systems. To address this, we reshape the heavy-tailed output of semantic encoders into
near-Gaussian signals by substituting the final convolutional or nonlinear layer with a fully
connected layer. Extensive simulations on various structures and CIFAR-10 dataset show that our
proposed structure can achieve substantial PAPR reduction (up to 12.64 dB) with negligible
degradation in semantic performance (down to 1.07 dB) compared with baseline.

### C213. Hierarchical Codebook Design for RIS-Based Transmit Arrays

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11574589
- Published: 2026-06-22

Abstract:

This paper investigates hierarchical codebook design for Reconfigurable Intelligent Surface based
Transmit Arrays (TA-RIS) architectures operating under practical hardware constraints. We consider a
transmissive RIS illuminated by one or more feeders, where the elements can only implement phase
shifts and cannot be deactivated, i.e., cannot absorb the signal. A two-dimensional hierarchical
codebook tailored to this architecture is proposed to enable efficient beam management and user
localization without explicit channel state information estimation. To generate the codewords, we
formulate a beampattern optimization problem that supports both wide and narrow beams and present
two discrete-phase implementations: direct quantization of an unquantized interior-point solution
and a Genetic Algorithm (GA) that operates natively in the discrete domain. A symmetry-based
strategy is also introduced to reduce codebook storage requirements. Simulation results evaluate the
performance of the algorithms considering 1, 2 and 3 bits phase quantization, and show that for RIS
with a moderate number of elements and quantized phase shifts, GA emerge as a promising alternative
to implement the desired codewords and construct a hierarchical codebook.

### C214. Security Analysis of MDI-QKD in Turbulent Free-Space Polarization Channels—A Composite Channel Framework

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11574653
- Published: 2026-06-22

Abstract:

Atmospheric turbulence poses a significant challenge to free-space measurement-device-independent
quantum key distribution (FSO MDI-QKD) by inducing polarization distortions and stochastic
propagation losses, which together degrade the secret key rate (SKR). In this paper, we propose a
composite channel framework that unifies phase perturbations, beam spreading, beam drift, receiver-
aperture truncation, scintillation-induced fading, and atmospheric attenuation into a compact set of
closed-form interface parameters: an effective depolarization parameter, an effective decoherence
parameter, and an effective end-to-end detection probability. By modeling turbulence-induced
polarization changes as random polarization rotations with axis statistics captured by a directional
distribution, we obtain a Pauli-diagonal effective depolarizing–dephasing description and derive an
analytic SKR evaluation that can be directly embedded into standard MDI-QKD security analysis. We
incorporate representative clear, overcast, and hazy profiles through weather-dependent attenuation
and turbulence conditions, and the resulting parameterization enables computationally efficient SKR
evaluation and link-parameter sweeps. Numerical case studies on a ground-to-satellite free-space
link illustrate the SKR trends under the proposed framework, supporting physical-layer design and
performance assessment for satellite-based MDI-QKD networks.

### C215. Cognitive Jammer-Assisted MIMO Covert Communications: Analysis and Optimization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570260
- Published: 2026-06-18

Abstract:

In multiple-input multiple-output covert communications, the joint beamforming of the legitimate
transmitter (Alice) and a friendly jammer can enhance the covertness performance. However, such
gains rely on instantaneous cooperation between Alice and the jammer, which could be intercepted by
the warder, potentially compromising covertness. To address this issue, we consider a cognitive
jammer-assisted covert communication architecture in which the jammer adapts its artificial noise
transmission based on sensing Alice’s activity, without requiring real-time coordination. However,
due to sensing errors, the cognitive operation produces mixed complex Gaussian observations at the
warder, making the analytical characterization of covertness intractable. Consequently, the
variational upper bound of the Kullback–Leibler divergence is introduced and derived as a tractable
metric of covertness. Moreover, the absence of instantaneous cooperation renders centralized joint
beamforming impractical. To meet this challenge, a separate optimization framework is introduced to
decouple the beamforming design, and two individual algorithms based on successive convex
approximation (SCA) and stochastic SCA are proposed for Alice and the jammer, respectively.
Simulation results reveal that there exists an optimal antenna allocation strategy at the cognitive
jammer that maximizes the covert rate, and demonstrate that the proposed cognitive jamming strategy
achieves superior performance over benchmark schemes employing other jamming mechanisms,
particularly in the high-power regime.

### C216. Sparse XL-MIMO Bi-Static Near-Field ISAC for Low-Altitude UAV Swarm

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570258
- Published: 2026-06-18

Abstract:

Unmanned aerial vehicle (UAV) swarms are expected to play an important role to support low-altitude
economy. Different from conventional UAV systems, UAV swarms have unique characteristics such as
high density, massive number, and small size, which bring new challenges to design communication and
sensing systems to support UAV swarm operations. This paper proposes a novel sparse extremely large-
scale multiple-input multiple-output (XL-MIMO) based bi-static integrated sensing and communication
(ISAC) system so as to significantly improve the sensing resolution and degree of freedom (DoF) for
UAV swarms compared to the conventional compact XL-MIMO that has the same number of antennas.
Tailored for the considered bi-static near-field ISAC system, we propose a novel fourth-order
virtual array technology for bi-static near-field angle estimation, which constructs virtual arrays
at the transmitter and receiver simultaneously, so as to avoid the angle-range coupling effect for
near-field ISAC. Furthermore, we demonstrate that by exploiting the near-field effect, 3D
localization for UAV swarms is possible by using only 1D linear arrays at both ends of the bi-static
sensing link. Simulation results show that the proposed sparse XL-MIMO ISAC system significantly
outperforms conventional compact XL-MIMO in both sensing and communication performance, making it a
promising solution for future low-altitude ISAC systems.

### C217. Integrated Sensing and Communication Waveform Design Through Exploiting Both Spatial-Temporal Interference

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570259
- Published: 2026-06-18

Abstract:

In this paper, we investigate the spatial-temporal constructive interference (STCI) based waveform
design for multiuser multiple-input single-output (MU-MISO) integrated sensing and communication
(ISAC) systems. By leveraging the concept of constructive interference (CI) and designing a novel
STCI prefix, the temporal inter-symbol interference (ISI) and spatial multi-user interference (MUI)
are jointly exploited to enhance the reliability of ISAC transmission. In particular, we first
formulate the quality-of-service (QoS) balancing oriented waveform design problem, where the worst
communication QoS among user equipments (UEs) is maximized while satisfying the Cramér-Rao bound
(CRB) for target angle estimation. To tackle the non-convex problem efficiently, a successive convex
approximation-Karush-Kuhn-Tucker conditions-majorization minimization (SCA-KKT-MM) framework is
proposed, which is further utilized to tackle the power minimization oriented waveform design
problem. Extensive simulation results are presented to validate its effectiveness, where the symbol
error rate (SER), root mean square error (RMSE), transmit beampattern and transmit power of the
proposed algorithms are compared with the prior arts, showing that the proposed STCI-based waveform
outperforms the conventional zero-forcing precoded orthogonal frequency division multiplexing (OFDM)
waveform and spatial CI-based symbol-level precoded OFDM waveform in terms of both communication SER
and RMSE in target angle estimation.

### C218. Low-Complexity Path-Following Optimization for Fluid Antennas and Beamforming in Multi-User Communication

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570257
- Published: 2026-06-18

Abstract:

This paper considers a multi-user downlink network where the base station (BS) is equipped with
fluid antennas (FAs), while each user has a single fixed antenna. We first investigate the joint
design of FA placement and beamforming to maximize the minimum user rate, a problem that is
challenging due to the nonsmooth, nonconcave objective and nonconvex antenna placement constraints.
To address this challenge, we develop a path-following method that relies on solving convex programs
to update the beamformers and placements. To further improve the minimum user rate, we incorporate
improper Gaussian signaling, which employs two vectors to beamform the information signal. We also
study the maximization of the overall capacity of FA-enabled downlink networks. Simulation results
confirm the effectiveness of the proposed path-following methods.

### C219. Meta Distribution Characterization by Meta Statistics and Amorphous Modeling

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570785
- Published: 2026-06-18

Abstract:

In wireless network analysis, the standard signal-to-interference ratio (SIR) distribution does not
capture per-link performance. The meta distribution (MD) of the SIR addresses this limitation by
separating the sources of randomness, such as fading and point processes. While the MD provides a
more detailed performance characterization, its computation typically depends on moments that are
often difficult to obtain. Although simplified models exist that approximate MDs by ignoring parts
of the interference, a structured modeling framework is needed to systematically approximate MDs
according to specific accuracy and computational requirements. To address these challenges, this
paper proposes a family of amorphous models, classified into three types, ordered by increasing
accuracy and computational cost, to approximate the MD. We provide a comprehensive analysis of each
amorphous model type in cellular and bipolar network models, identifying the scenarios where each is
most suitable and the information lost in each model type. In addition, we introduce meta statistics
(integral mean, integral variance, and Wasserstein variance), which capture the impact of different
random elements of the network model. Finally, we analyze these meta statistics across different
network models and parameters, such as fading severity and path loss exponent, for the proposed
family of amorphous models.

### C220. Semantic Noise-Aided Secure Image Transmission Over MIMO Fading Channels

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570786
- Published: 2026-06-18

Abstract:

Existing semantic communications have exhibited satisfactory performance in many tasks, but secure
image transmission remains insufficiently explored. We propose a novel secure image semantic
communication (SISC) framework over multiple-input multiple-output (MIMO) fading channels. To ensure
high-quality image reconstruction for the legitimate semantic user (SU) and simultaneously interfere
with the eavesdropper (Eve), we design a semantic noise generation (SNG) network. This network
generates a beneficial semantic noise map based on both the source features and the SU channel state
information (CSI). An efficient channel estimation enhanced network is incorporated to obtain the
accurate CSI and enhance the system performance. Furthermore, to improve the secure image
reconstruction quality, we develop an efficient transceiver beamformer optimization algorithm, where
the formulated problem is solved using the constrained stochastic successive convex approximation
method. In the proposed SISC framework, semantic noise generation and beamforming optimization work
together to ensure secure and high-quality image transmission. Numerical results demonstrate that
the proposed semantic noise aided transmission scheme effectively protects image information from
leakage to Eve while maintaining high-fidelity image reconstruction at SU.

### C221. Joint Positioning, Beamforming, and Power Allocation in Full-Duplex MIMO With Position-Reconfigurable Antenna Arrays

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570784
- Published: 2026-06-18

Abstract:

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

### C222. End-to-End Learning for Joint CSI Feedback and Prediction in FDD MIMO–OFDM Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570846
- Published: 2026-06-18

Abstract:

Achieving high performance in Frequency Division Duplexing (FDD) massive Multiple-Input Multiple-
Output (MIMO) systems is fundamentally challenged by channel state information (CSI) feedback
overhead and channel aging, particularly in mobile environments. Conventional approaches address CSI
feedback and prediction as separate, cascaded tasks, which is inherently suboptimal. This paper
proposes a novel end-to-end learning framework that unifies the entire process from CSI estimation
and feedback to latent-space prediction and downlink precoding. At the core of our framework is a
new, computationally efficient channel prediction model, the Patched Multi-Layer SAMformer (PMSAM),
which operates directly on the compressed latent representation of the channel. To enhance
robustness and generalization, PMSAM is trained using Sharpness-Aware Minimization (SAM).
Furthermore, our framework uniquely incorporates uplink Sounding Reference Signals (SRS) by
exploiting weak channel reciprocity, using uplink information to refine downlink prediction
accuracy. Extensive simulation results show that the proposed framework achieves lower prediction
error and higher downlink spectral efficiency than representative cascaded feedback-and-prediction
baselines under the considered feedback budget.

### C223. Optimal Waveform Design for Continuous Aperture Array (CAPA)-Aided ISAC Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570845
- Published: 2026-06-18

Abstract:

A novel continuous-aperture-array (CAPA)-aided integrated sensing and communication (ISAC) framework
is proposed. Specifically, an optimal continuous ISAC waveform is designed to form a directive
beampattern for multi-target sensing while suppressing the multi-user interference (MUI). To achieve
the goal of optimal waveform design, the directional beampattern of CAPA is first derived based on
Green’s function, whereafter a reference sensing waveform is obtained through wavenumber-domain
optimization. Based on the reference sensing waveform, a weighted functional programming on the
tradeoff between sensing beampattern mismatch and MUI is formulated. To solve the resulting problem,
an optimal CAPA-ISAC waveform structure is analytically derived using a Lagrangian-transformation
and calculus-of-variations method, where the Lagrangian multiplier associated with the optimal
waveform structure is determined via Bisection search. The obtained optimal waveform reveals that it
is concurrently affected by the reference sensing waveform, the channel correlations and the
channel-symbol correlations. Finally, numerical results validate the effectiveness of the proposed
system and waveform design, demonstrating that CAPA can achieve significant performance gains
against the ISAC designs based on conventional spatially discrete array in both sensing accuracy and
communication reliability.

### C224. L2O Robust Hybrid Beamforming for ISAC

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570829
- Published: 2026-06-18

Abstract:

Robust hybrid beamforming for integrated sensing and communications (ISAC) system under bounded
uncertainties is investigated using learning to optimize (L2O) techniques. Specifically, the robust
hybrid beamforming design is initially formulated as an optimization problem aimed at jointly
maximizes the worst-case communication sum-rate and the worst-case sensing mutual information,
considering the uncertainties in communication channel and transmit/receive steering vectors.
Projected gradient descent and ascent (PGDA) algorithm with momentum is then developed for solving
the formulated optimization problem. To enhance the performance of the PGDA algorithm, we propose to
use one of L2O techniques, i.e., algorithm unrolling, to transform the developed PGDA into a
trainable neural network by learning its hyperparameters (i.e., step sizes and momentum
coefficients) directly from data. To overcome the limitations of fixed-layer unrolled PGDA, we
further devise a recurrent network-augmented unrolled PGDA architecture, providing the flexibility
of training the unrolled PGDA network with finite layers and testing it with infinite layers.
Furthermore, to enable adaptability to varying channel conditions, we design a neural network,
called EpsNet, to learn the uncertainty bounds dynamically. Numerical results demonstrate that the
unrolled PGDA networks outperform the standard PGDA benchmark both in performance and convergence,
effectively addressing the newly introduced problem of robust hybrid beamforming design for ISAC
system.

### C225. Near-Field Target Localization: Effect of Hardware Impairments

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11570815
- Published: 2026-06-18

Abstract:

The prior works on near-field target localization have mostly assumed ideal hardware models and thus
suffer from two limitations in practice. First, extremely large-scale arrays (XL-arrays) usually
face a variety of hardware impairments (HIs) that may introduce unknown phase and/or amplitude
errors. Second, the existing block coordinate descent (BCD)-based methods for joint estimation of
the HI indicator, channel gain, angle, and range may induce considerable target localization error
when the target is very close to the XL-array. To address these issues, we propose in this paper a
new three-phase HI-aware near-field localization method, by efficiently detecting faulty antennas
and estimating the positions of targets. Specifically, we first determine faulty antennas by using
compressed sensing (CS) methods and improve detection accuracy based on coarse target localization.
Then, a dedicated phase calibration method is designed to correct phase errors induced by detected
faulty antennas. Subsequently, an efficient near-field localization method is devised to accurately
estimate the positions of targets based on the full XL-array with phase calibration. Additionally,
we resort to the misspecified Cramér-Rao bound (MCRB) to quantify the performance loss caused by
HIs. Last, numerical results demonstrate that our proposed method significantly reduces the
localization errors as compared to various benchmark schemes, especially for the case with a short
target range and/or a high fault probability.

### C226. Optimizing Energy Consumption for IoV in Remote Areas via Space–Air–Ground Integrated Networks: A DRL-Based Wireless Power Transfer Strategy

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11570866
- Published: 2026-06-18

Abstract:

With the rapid expansion of connected vehicles, Internet of Vehicles (IoV) technology has enhanced
driving safety and travel experiences. However, the implementation of this technology heavily relies
on robust infrastructure, yet faces challenges in remote areas due to insufficient ground
communication coverage and limited vehicle range. To address this, the space-air-ground caching
Wireless Power Transfer (WPT) model has been constructed, providing an integrated caching-
communication-power supply solution for energy-deprived remote areas. The satellite transmits radio
energy to the Unmanned Aerial Vehicle (UAV) via radio frequency and schedules cloud caching. The UAV
locally caches high-demand files and serves vehicles through a terahertz link, while vehicles can
harvest energy from multiple sources. To reduce frequent requests for satellite remote resources by
vehicle users, we propose a Feature-Enhanced Hybrid Recommendation (FEHR) algorithm. This approach
integrates user profiles with area scene characteristics, leveraging UAVs to recommend personalized
cached files tailored to vehicle needs, thereby minimizing satellite backhaul energy consumption. An
Energy-Aware UAV Trajectory Optimization (EATO) algorithm has been proposed to reduce the high
flight energy consumption of UAVs caused by remote terrain. Simultaneously, our proposed Decoupled
Intelligent Wireless Power Transfer (DIWPT) algorithm based on DRL resolves the coupling problem
between charging and communication within the space-air-ground framework through timeslot allocation
and power splitting. Simulation results show that the proposed solution effectively lowers system
energy consumption while ensuring a satisfactory user experience for vehicles, and provides a
reliable technical foundation for communication and power supply in remote areas emergency
scenarios.

### C227. Enhancing Near-Field XL-MIMO Channel Estimation via Multi-User Spatial Information Sharing

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11569832
- Published: 2026-06-17

Abstract:

With the advancement of wireless communications toward higher user densities and increasingly
complex environments, near-field communication has emerged as a critical research focus. Supporting
multi-user access in this regime with manageable complexity remains a key challenge, particularly
due to the coupling between the spherical wavefront effect and the spatial non-stationarity (SnS)
property, which complicates the exploitation of spatial correlation among user channels. To address
this, we propose a unified multi-user channel model that incorporates joint support to capture the
structured sparsity shared across users. Additionally, we introduce a two-dimensional (2D) Markov
prior to model both local sparsity pattern continuity across adjacent grid points and joint burst
sparsity in the shared support structure. Based on this, we develop a spatial information-sharing-
aided framework that alternately estimates model parameters. Specifically, an inverse-free
variational Bayesian inference (IF-VBI) algorithm is employed in the channel estimation module to
avoid high-dimensional matrix inversion while enabling information exchange among users via joint
support. In the common grid update module, joint updates across users are performed to achieve a
full spatial-domain optimum, whereas in the joint visible region (VR) matrix detection module, the
user-sharing structure is exploited to decouple and efficiently solve the VR matrix. Simulation
results validate the effectiveness of the proposed approach, demonstrating improved estimation
accuracy and computational efficiency in multi-user near-field extremely large-scale multiple-input-
multiple-output (XL-MIMO) systems.

### C228. A Deep Unfolding-Based Scalarization Approach for Power Control in D2D Networks

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11569830
- Published: 2026-06-17

Abstract:

Optimizing network utility in device-to-device networks is typically formulated as a non-convex
optimization problem. This paper addresses the scenario where the optimization variables are from a
bounded but continuous set, allowing each device to perform power control. The power at each link is
optimized to maximize a desired network utility. Specifically, we consider the weighted-sum-rate.
The state of the art benchmark for this problem is fractional programming with quadratic transform,
known as FPLinQ. We propose a scalarization approach to transform the weighted-sum-rate, developing
an iterative algorithm that depends on step sizes. By employing the deep unfolding approach, we
optimize these parameters by presenting the iterative algorithm as a finite sequence of steps,
enabling it to be trained as a deep neural network. Numerical experiments demonstrate that the
unfolded algorithm performs comparably to the benchmark in most cases while exhibiting lower
complexity. Furthermore, the unfolded algorithm shows strong generalizability in terms of varying
the number of users, the signal-to-noise ratio and arbitrary weights. The weighted-sum-rate
maximizer can be integrated as a building block into a dynamic fairness scheduler, updating priority
weights via virtual queues and Lyapunov Drift Plus Penalty. This is demonstrated through experiments
using proportional and max-min per-link throughput fairness as network utility maximization
criteria.

### C229. Revisiting Outage for Edge Inference Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11569083
- Published: 2026-06-17

Abstract:

One of the key missions of sixth-generation (6G) mobile networks is to deploy large-scale artificial
intelligence (AI) models at the network edge to provide remote-inference services for edge devices.
The resultant platform, known as edge inference, will support a wide range of Internet-of-Things
applications, such as autonomous driving, industrial automation, and augmented reality. Given the
mission-critical and time-sensitive nature of these tasks, it is essential to design edge inference
systems that are both reliable and capable of meeting stringent end-to-end (E2E) latency
constraints. Existing studies, which primarily focus on communication reliability as characterized
by channel outage probability, may fail to guarantee E2E performance, specifically in terms of E2E
inference accuracy and latency. To address this limitation, we propose a theoretical framework that
introduces and mathematically characterizes the inference outage (InfOut) probability, which
quantifies the likelihood that the E2E inference accuracy falls below a target threshold. Under an
E2E latency constraint, this framework establishes a fundamental tradeoff between communication
overhead (i.e., uploading more feature elements) and inference reliability as quantified by the
InfOut probability. To find a tractable way to optimize this tradeoff, we derive accurate surrogate
functions for InfOut probability by applying a Gaussian approximation to the distribution of the
received discriminant gain. Experimental results demonstrate the superiority of the proposed design
over conventional communication-centric approaches in terms of E2E inference reliability.

### C230. Enabling Large-Scale Channel Sounding for 6G: A Framework for Sparse Sampling and Multipath Component Extraction

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11569075
- Published: 2026-06-17

Abstract:

Realizing the 6G vision of artificial intelligence (AI) and integrated sensing and communication
(ISAC) critically requires large-scale real-world channel datasets for channel modeling and data-
driven AI models. However, traditional frequency-domain channel sounding suffers from low efficiency
because avoiding delay ambiguity requires a prohibitive number of frequency points. This paper
proposes a sparse channel-sounding framework involving nonuniform sampling together with a
likelihood-rectified SAGE (LR-SAGE) algorithm for multipath component extraction. Specifically, we
propose a parabolic frequency sampling (PFS) strategy that nonuniformly distributes frequency
points, suppresses periodic delay-alias replicas, and reduces sampling overhead by orders of
magnitude. To efficiently extract multipath components (MPCs) from the channel data measured by PFS,
we further develop LR-SAGE to rectify the likelihood distortion caused by nonuniform sampling and
molecular absorption. Simulations and experimental validation at 280–300 GHz confirm that the
proposed PFS and LR-SAGE framework achieves $50\times $ faster measurement, a 98% reduction in data
volume, and a 97.91% reduction in per-iteration search complexity under the same delay-angle search
grid, while successfully capturing MPCs and channel characteristics consistent with exhaustive
uniform sampling. These results indicate that PFS and LR-SAGE can support efficient large-scale
channel sounding and channel-dataset acquisition for communication and ISAC channel modeling.

### C231. Ultra-Massive MIMO With Orthogonal Chirp Division Multiplexing for Near-Field Sensing and Communication Integration

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11569092
- Published: 2026-06-17

Abstract:

This paper integrates the emerging ultra-massive multiple-input multiple-output (UM-MIMO) technique
with orthogonal chirp division multiplexing (OCDM) waveform to tackle the challenging near-field
integrated sensing and communication (ISAC) problem. Specifically, we conceive a comprehensive ISAC
architecture, where an UM-MIMO base station adopts OCDM waveform for communications and a co-located
sensing receiver adopts the frequency-modulated continuous wave (FMCW) detection principle to
simplify the associated hardware. For sensing tasks, several OCDM subcarriers, namely, dedicated
sensing subcarriers (DSSs), are each transmitted through a dedicated sensing antenna (DSA) within
the transmit antenna array. By judiciously designing the DSS selection scheme and optimizing
receiver parameters, the FMCW-based sensing receiver can decouple the echo signals from different
DSAs with significantly reduced hardware complexity. This setup enables the estimation of ranges and
velocities of near-field targets in an antenna-pairwise manner. Moreover, by leveraging the spatial
diversity of UM-MIMO, we introduce the concept of virtual bistatic sensing (VIBS), which
incorporates the estimates from multiple antenna pairs to achieve high-accuracy target positioning
and three-dimensional velocity measurement. The VIBS paradigm is immune to hostile channel
environments characterized by spatial non-stationarity and uncorrelated multipath environment.
Furthermore, the channel estimation of UM-MIMO OCDM systems enhanced by the sensing results is
investigated. Simulation results demonstrate that the proposed ISAC scheme enhances sensing
accuracy, and also benefits communication performance.

### C232. Exploring Textual Semantics Diversity for Image Transmission in Semantic Communication Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11569078
- Published: 2026-06-17

Abstract:

In recent years, the rapid development of machine learning has brought reforms and challenges to
traditional communication systems. Semantic communication has appeared as an effective strategy to
effectively extract relevant semantic signals semantic segmentation labels and image features for
image transmission. However, the insufficient number of extracted semantic features of images and
inaccurate semantic descriptions will potentially result in a low reconstruction accuracy, which
hinders the practical applications and still remains challenging for solving. In order to fill this
gap, this paper proposes a multi-text transmission semantic communication (Multi-SC) system, which
uses a feature fusion method and the visual language model (VLM) to assist in the transmission of
image semantic signals. Unlike previous image transmission semantic communication systems, the
proposed system divides the image into multiple blocks according to the object detection with the
feature fusion and extracts multiple text information from the image using a modified large language
and visual assistant (LLaVA), and combines semantic segmentation tags with semantic text for image
recovery. The simulation results show that the proposed text semantics diversity scheme, which
extracts multiple complementary textual descriptions from segmented image regions, significantly
improves the reconstruction accuracy compared with related works.

### C233. Single-Step 6-D Movable Antenna Reconfiguration for High-Mobility IoV: Modeling, Analysis, and Optimization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11568955
- Published: 2026-06-16

Abstract:

The Six-Dimensional Movable Antenna (6DMA) system has emerged as a promising technology to enhance
wireless capacity by fully exploiting spatial degrees of freedom. However, applying 6DMA to high-
mobility Internet of Vehicles (IoV) scenarios faces significant challenges, primarily due to the
difficulty of acquiring instantaneous Channel State Information (CSI) and the risk of service
interruptions caused by mechanical reconfiguration delays. To address these issues, this paper
proposes a low-complexity, CSI-free single-step reconfiguration framework. First, we design a
deterministic discrete position generation scheme based on a latitude-longitude grid with inherent
topological structures. Leveraging graph theory, we explicitly model and theoretically derive the
lower bounds of movement and time costs for antenna reconfiguration. Subsequently, utilizing the
directional sparsity of 6DMA channels, we develop an adaptive optimization strategy that fuses
offline environmental priors with online historical feedback. Furthermore, a periodic
reconfiguration mechanism based on predicted cumulative vehicle distributions is introduced. By
strictly restricting antenna adjustments to the first-order spatial neighborhood, the proposed
single-step method effectively eliminates service interruptions. Simulation results demonstrate that
the proposed scheme significantly outperforms traditional fixed and global-search-based benchmarks
in terms of uplink sum rate, while incurring negligible mechanical overhead and latency, thereby
validating its feasibility and robustness in highly dynamic vehicular networks.

### C234. VMCM: Vision-Aided Multi-Modal Channel Measurement and Modeling in Terahertz Urban Macrocell

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11568954
- Published: 2026-06-16

Abstract:

To achieve ultra-fast communication speeds in future communication networks, the Terahertz band,
ranging from 0.1 THz to 10 THz, is envisioned as a key technology due to its abundant spectrum
resources and broad consecutive usable bandwidth. The realization of reliable THz communications
demands a full understanding and accurate characterization of THz channels. As various channel
measurements and modeling studies have been conducted recently, the urban macrocell (UMa) scenario
is still not fully investigated considering the large cell radius and foliage losses. In this work,
in the THz UMa, extensive channel measurements are conducted and an accurate channel model is
developed based on multi-modal data inputs, including environment geometry, panoramic pictures, and
statistical distributions of channel characteristics. Specifically, substantial channel measurement
campaigns with distances up to 410 m are conducted at 220 GHz, with nanosecond-level absolute time
synchronization. Based on the measurement results, the propagation phenomena are analyzed in detail
and the channel characteristics are calculated and statistically modeled. Furthermore, a vision-
aided multi-modal channel model (VMCM) is proposed, which combines ray-tracing, computer vision (CV)
techniques, and statistical methods. Specifically, the dominant paths are generated
deterministically by using the ray-tracing technique and CV methods. Apart from the path gains
determined by ray-tracing, the additional foliage loss is accurately modeled based on foliage
information extracted from panoramic pictures. To maintain a low computational complexity for the
VMCM, non-dominant paths are then generated statistically. Numeric results reveal that compared to
the traditional statistical and ray-tracing channel models, the VMCM reduces the path loss modeling
error by around 6 dB, showing its great superiority. Furthermore, a preliminary link performance
evaluation using the VMCM indicates that THz UMa is feasible, though requiring high antenna gains
and coverage extension techniques to achieve high spectral efficiencies and wide coverage.

### C235. Distributed Unsupervised Learning for Combinatorial User Assignment in mmWave Cell-Free Massive MIMO Using Graph Neural Networks

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11568963
- Published: 2026-06-16

Abstract:

Smaller cells have been the most important contributor to throughput improvement since the birth of
cellular networks. They are likely to evolve further in the shift to cell-free massive MIMO (CF
mMIMO), where multiple closely placed access points (APs) collaborate to serve users. This scheme is
particularly suitable for millimeter wave (mmWave) communication, which enables very high data rates
with its large bandwidth, but encounters severe challenges of high path loss and blockage. The CF
mMIMO network is a good countermeasure to these two challenges by utilizing overlapping signals from
different APs and macro-diversity. In this work, we demonstrate that mmWave CF mMIMO network
optimization is largely an AP-user assignment problem. To solve this large-scale, nondifferentiable
problem, we propose an unsupervised machine learning (ML) approach, which looks for the optimal
solution autonomously without labels. A customized graph neural network architecture tailored to the
problem properties is proposed, which enables distributed optimization without a central unit,
allows for a varying number of users, and hierarchical permutation-equivariance of APs and users. A
teacher-student model is applied to prune the graph, where the teacher model uses a fully connected
graph for maximum performance, and the student model uses a pruned graph to reproduce the teacher’s
behavior with less communication in fronthaul. Moreover, a special training method is designed,
which relaxes the combinatorial problem to a continuous one. In this way, we can apply gradient-
based neural network training. An entropy-inspired penalty is introduced to make the relaxed problem
equivalent to the original one. The analytical augmented Lagrangian method is combined with ML for
the constrained optimization. Simulation results show that the proposed approach outperforms
baselines in both performance and computation time. In addition, with a properly pruned graph, the
proposed approach performs inference in a distributed manner with sparse message passing between
APs, realizing a low signaling overhead in fronthaul, and a performance close to the fully connected
graph.

### C236. Weighted Sum-Rate Enhancement for Flexible Intelligent Metasurface-Assisted Multicell Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11568964
- Published: 2026-06-16

Abstract:

Flexible intelligent metasurface (FIM) technology has emerged as a promising technology for
enhancing wireless communication performance by dynamically reshaping the propagation environment.
Compared with conventional rigid reconfigurable intelligent surfaces (RIS), an FIM is composed of
multiple electromagnetic (EM) scattering units, each of which can flexibly modify its displacement
in the direction normal to the surface, thereby cooperatively morphing the overall surface shape.
This additional degree of freedom (DoF) enables improved beamforming and interference mitigation,
particularly in complex multicell scenarios. In this paper, an optimization problem for maximizing
the weighted sum-rate (WSR) in a multicell multi-user multiple-input single-output (MU-MISO) system
assisted by an FIM deployed at the cell boundary is investigated. We jointly optimize the transmit
beamforming at the base station (BS), the phase shift matrix, and the FIM surface shape, subject to
constraints on the transmit power budget, unit-modulus reflection coefficients, and surface shape
morphing range. Due to the non-convex objective function with highly coupled variables, solving the
formulated optimization problem is challenging. To tackle this challenge, we propose an efficient
alternating optimization framework that leverages the weighted minimum mean square error (WMMSE)
method to reformulate the problem and the block coordinate descent (BCD) algorithm to iteratively
update the variables. Specifically, the Riemannian conjugate gradient (RCG) algorithm is leveraged
to optimize the phase shift matrix, while the projected gradient descent (PGD) method is adopted to
optimize the surface shape of the FIM. Additionally, the optimal beamforming vectors are obtained in
closed form. Finally, our simulation results demonstrate that the FIM-assisted system achieves an
average 33% improvement in WSR across various scenarios, outperforming conventional RIS schemes.

### C237. Hybrid Beamforming Optimization for Near-Field Wideband SWIPT Network

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11568856
- Published: 2026-06-16

Abstract:

This paper investigates a near-field wideband simultaneous wireless information and power transfer
network, where an extremely large-scale antenna array is employed at a base station (BS) to
simultaneously serve energy harvesting (EH) users and information decoding (ID) users in the near-
field region. To mitigate the harmful near-field beam split issue caused by spatial wideband effect,
the BS adopts a true-time-delayer (TTD)-enhanced hybrid beamforming architecture. A hybrid
beamforming optimization problem is formulated to minimize the BS transmit power by jointly
optimizing the analog beamformers (i.e., phase shifters (PSs) and TTDs) and the digital beamformers,
subject to the EH users’ energy constraints and the ID users’ spectral efficiency constraints. To
solve the formulated non-convex problem, a fully-digital approximation (FDA) algorithm is proposed
based on the penalty method, alternating optimization, successive convex approximation and
majorization-minimization method. Moreover, a two-step heuristic algorithm is proposed to reduce the
solving computational complexity, which firstly optimizes the PSs and TTDs to approximate the
designed heuristic analog beamformers and secondly optimizes the baseband digital beamformers. The
convergence and computational complexity of the proposed algorithms are analyzed. Numerical results
illustrate that: 1) the proposed FDA algorithm can achieve the performance comparable with the
optimal fully-digital beamforming; 2) the proposed heuristic algorithm can significantly reduce
computational complexity at the cost of slight performance degradation compared with the optimal
fully-digital beamforming.

### C238. Federated Dropout: Convergence Analysis and Resource Allocation

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11568944
- Published: 2026-06-16

Abstract:

Federated Dropout is an efficient technique to overcome both communication and computation
bottlenecks for deploying federated learning at the network edge. In each training round, an edge
device only needs to update and transmit a sub-model, which is generated by the typical method of
dropout in deep learning, and thus effectively reduces the per-round latency. However, the
theoretical convergence analysis for Federated Dropout is still lacking in the literature,
particularly regarding the quantitative influence of dropout rate on convergence. To address this
issue, by using the Taylor expansion method, we mathematically show that the gradient variance
increases with a scaling factor of $\gamma /(1-\gamma)$ , with $\gamma \in [0, \theta $ ) denoting
the dropout rate and $\theta $ being the maximum dropout rate ensuring the loss function reduction.
Based on the above approximation, we provide the convergence analysis for Federated Dropout.
Specifically, it is shown that a larger dropout rate of each device leads to a slower convergence
rate. This provides a theoretical foundation for reducing the convergence latency by making a
tradeoff between the per-round latency and the overall rounds till convergence. Moreover, a low-
complexity algorithm is proposed to jointly optimize the dropout rate and the bandwidth allocation
for minimizing the loss function in all rounds under a given per-round latency and limited network
resources. Finally, numerical results are provided to verify the effectiveness of the proposed
algorithm.

### C239. Hardware-Aware Optimization for RIS-Aided MIMO Systems With Nonlinear Power Amplifiers

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568829
- Published: 2026-06-16

Abstract:

The integration of reconfigurable intelligent surfaces (RIS) into multiple-input multiple-output
(MIMO) systems holds transformative potential for enhancing spectral efficiency (SE). However,
practical deployment faces critical challenges stemming from hardware impairments, particularly the
nonlinearity of power amplifiers (PAs) at the MIMO transmitter, which causes signal distortion that
propagates through the RIS-reflected channel. To bridge this gap, this paper investigates a holistic
hardware-aware design that jointly optimizes the RIS phase shifts and the base station transmit
precoder under a realistic nonlinear PA model. We propose a joint optimization framework that
explicitly balances beamforming gain and nonlinear distortion suppression. Specifically, we develop
an alternating optimization (AO) framework in which the fixed-precoder RIS phase design is
formulated as a constrained unimodular fractional quadratic program and solved via a Dinkelbach-
based projected gradient ascent procedure, while the fixed-RIS precoder design is refined through a
successive convex approximation (SCA)-based iterative update. Furthermore, to address latency- and
complexity-constrained scenarios, we develop a low-complexity RIS-aware zero third-order distortion
(Z3RO) joint design approach, in which the BS precoder inherits the Z3RO distortion-nulling
structure through the effective cascaded channel and is combined with iterative RIS phase
adaptation. Simulation results demonstrate that the proposed methods can achieve at least a 36.4%
increase in SE over conventional benchmarks under PA nonlinearity.

### C240. Multi-Cell Integrated Sensing and Communication: Cooperative Passive Sensing and Resource Allocation

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568811
- Published: 2026-06-16

Abstract:

In this paper, we investigate cooperative passive sensing and time-frequency resource allocation for
multi-cell integrated sensing and communication in cellular networks. To ensure independent
communication of different cells and avoid the self-interference from radar transceivers, we propose
an affine-frequency-division-multiplexing (AFDM)-based frequency-domain cooperative passive sensing
(AFCPS) scheme, which leverages the AFDM waveform to estimate the distances between the target and
the base stations without any communication information by oversampling and chirp demodulation in
frequency domain. In addition, to improve the level of the mainlobe and reduce the pulse width in
the distance spectrum, we propose an AFDM-based time-domain cooperative passive sensing (ATCPS)
scheme, which utilizes small amount of communication information to design the impulse response of a
receiving filter aiming to maximize the ratio of the mainlobe to the highest sidelobe. To support
power allocation and share the spectrum between sensing and communications, we further propose a
time-frequency resource allocation (TFRA) scheme, where both time and frequency division points are
designed to partition time-frequency resource blocks with independent sensing and communication
waveforms. Simulation results verify the effectiveness of the AFCPS, ATCPS and TFRA schemes.

### C241. A Novel Array-Based Ray Tracing Channel Model for 6G Ultra-Massive MIMO Communications

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568546
- Published: 2026-06-16

Abstract:

Ultra-massive multiple-input multiple-output (MIMO) is a key technology for sixth-generation (6G)
communication systems, exhibiting unique channel characteristics including the spherical wavefront
and spatial non-stationarity effects. In this paper, we propose an array-based ray tracing (A-RT)
method to efficiently model the ultra-massive MIMO channel. Instead of tracing rays from each
antenna element separately, the A-RT method traces ray beams by aggregating the identical
propagation direction rays from all antenna elements. To obtain all potential ray paths for the
entire antenna array, ray beams are traced with cross-sections unchanged for intersection tests, and
subsequently captured using reception spheres with specifically defined radii. To realize the
spherical wavefront and spatial non-stationarity effects, obstacles along ray trajectories with
different antenna elements are identified by a designed intersection and validation test. Compared
with conventional ray tracing (RT) methods, the proposed A-RT method substantially reduces
computational time while maintaining high accuracy. Furthermore, channel characteristics provided by
the A-RT method are validated by measurement data.

### C242. Channel Estimation and Data Detection for Thermal Noise Modulated Uplink MIMO Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568556
- Published: 2026-06-16

Abstract:

Thermal noise modulation (TherMod) has recently emerged as a promising candidate in the area of low-
power Internet of Things (IoT), since it can be implemented with very simple circuits and requires
no radio frequency (RF) source. In this paper, we investigate the channel estimation and the data
detection for a TherMod-based uplink multiple-input multiple-output (MIMO) system. We first develop
a majorization-minimization (MM) based channel estimation algorithm to obtain an accurate channel
estimate with random pilots. Then, to address the phase ambiguity issue of the channel estimate, a
constrained Cramér-Rao bound (CCRB) is derived to characterize the theoretical limit of the channel
estimation. For data detection, we establish maximum likelihood (ML) and linear minimum mean squared
error (LMMSE) MIMO detectors by exploiting the specific feature of TherMod and further propose a
variational inference (VI)-based detector that achieves a favorable balance between performance and
complexity. Simulation results validate the effectiveness of the proposed receiver algorithms. In
particular, the performance of the proposed algorithms approaches that of the clairvoyant receivers
with known channel. The transmission distance and the effective throughput performances in the
presence of channel coding further demonstrate the potential of TherMod-based MIMO communications.

### C243. Generative AI for Wireless Communication and Sensing: Toward Unified Foundation Models

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568819
- Published: 2026-06-16

Abstract:

Generative Artificial Intelligence (GenAI) has made significant advancements in fields such as
computer vision (CV) and natural language processing (NLP), demonstrating its capability to
synthesize data, learn representations, and improve generalization across tasks. Recently, there has
been growing interest in integrating GenAI into wireless systems to advance both communication and
sensing capabilities. Through data augmentation, domain adaptation, and cross-modal synthesis, GenAI
can improve communication and sensing performance, support multimodal signal understanding and
emerging wireless spatial intelligence, and provide shared representations and generative priors for
unified signal modeling. This survey presents an overview of GenAI for wireless communication and
sensing from two complementary perspectives. First, we examine how generative models can be
integrated into wireless data processing pipelines, either as plugins that augment discriminative
systems or as solvers that perform end-to-end tasks. Second, we review representative generative
architectures, including Generative Adversarial Networks (GANs), Variational Autoencoders (VAEs),
diffusion models, and Transformer-based approaches, and discuss how they provide shared generative
mechanisms relevant to both communication and sensing through signal generation, prediction, and
representation learning. Finally, we identify key challenges in integrating GenAI with wireless
systems and discuss future directions toward wireless foundation models, which represent unified and
pre-trained frameworks capable of scalable, adaptable, and efficient signal understanding across
communication and sensing tasks.

### C244. Synergizing RSMA and Beyond Diagonal RIS for Integrated Sensing and Communication

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568815
- Published: 2026-06-16

Abstract:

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

### C245. Resource Allocation for Pinching-Antenna Systems (PASS)-Enabled NOMA Communications

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568577
- Published: 2026-06-16

Abstract:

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

### C246. Wireless Communication With Cross-Linked Rotatable Antenna Array: Architecture Design and Rotation Optimization

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568555
- Published: 2026-06-16

Abstract:

Rotatable antenna (RA) technology can harness additional spatial degrees of freedom by enabling the
dynamic three-dimensional orientation control of each antenna. Unfortunately, the hardware cost and
control complexity of traditional RA systems are proportional to the number of RAs. To address the
issue, we consider a cross-linked (CL) RA structure, in which multiple antennas are controlled
through shared row-wise and column-wise actuation, thereby offering a cost-effective solution
compared with conventional independently driven RA arrays. To evaluate the performance of the CL-RA
array, we investigate a CL-RA-aided uplink system. Specifically, we first establish system models
for both antenna element-level and antenna panel-level rotation. Then, we formulate a sum rate
maximization problem by jointly optimizing the receive beamforming at the base station and the
rotation angles. For the antenna element-level rotation, we derive the optimal solution of the CL-RA
array under the single-user case. Subsequently, for two rotation schemes, we propose an alternating
optimization algorithm to solve the formulated problem in the multi-user case, where the receive
beamforming and the antenna rotation angles are obtained by applying the minimum mean square error
method and feasible direction method, respectively. In addition, considering the hardware
limitations, we apply the genetic algorithm (GA) to address the discrete rotation angles selection
problem. Simulation results show that by carefully designing the row-column partition scheme, the
performance of the CL-RA architecture is quite close to that of the flexible antenna orientation
scheme. Moreover, the CL antenna element-level scheme surpasses the CL antenna panel-level scheme by
25% and delivers a 128% performance improvement over conventional fixed-direction antennas.

### C247. Lossy Source Coding With DNA Base Composition Constraints

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568550
- Published: 2026-06-16

Abstract:

Deoxyribonucleic acid (DNA) data storage is recognized as a transformative archival technology due
to its ultrahigh density and exceptional longevity. However, its practical capacity is severely
limited by the conventional separated architecture, where lossy source coding and DNA constraint
satisfaction are implemented as independent, sequential stages. This work proposes a unified
framework that integrates lossy compression with DNA base composition constraints. A protograph-
based low-density parity-check code structure is employed for efficient quantization. To enable
joint optimization, a novel multi-point central difference method is devised to approximate
gradients through non-differentiable operations. Experimental results demonstrate that the proposed
system directly generates biochemically feasible DNA sequences while approaching the rate-distortion
bound. This will advance the integration of information theory with physics-dependent system design.

### C248. Large Kernel Dual-Branch Polar Codes and Optimal Kernels for Low-Complexity Decoding

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568830
- Published: 2026-06-16

Abstract:

Inspired by adjacent-bits-swapped (ABS) polar code and its successor, the ABS+ polar code, we derive
a class of polar codes termed large kernel dual-branch polar codes. We denote dual-branch polar
codes with a maximum kernel size of $m \times m$ by $P(2,m)$ . The primary objective of this work is
to identify kernels that support low-complexity decoding and exhibit the strongest polarization
effect. To address this, we establish a theoretical framework concerning the decoding complexity of
this new class of polar codes. The proposed theorems enable us to efficiently identify optimal
kernels, dramatically reducing the search space compared to brute-force enumeration. Simulation
results demonstrate that $P(2,4)$ with the optimal $4 \times 4$ kernel outperforms ABS+ polar codes.
While the performance gain of $P(2,4)$ over ABS+ polar codes is marginal, the results validate the
proposed theorems. Crucially, these theorems and the kernel optimization method are extensible to
higher orders (e.g., $P(2,8)$ and $P(2,16)$ ), where significant gains under SC decoding can be
achieved.

### C249. Availability-Aware Resource Management in Low-Altitude Heterogeneous Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568568
- Published: 2026-06-16

Abstract:

Driven by diverse applications in the emerging low-altitude economy, modern aerial networks must
inherently cater for highly heterogeneous environments, characterized by communication services
under mixed service delay constraints and diverse user equipment (UE) mobility. However, such
heterogeneity leads to resource allocation conflicts and imbalances, which undermine communication
reliability and may result in network unavailability. To address this, we investigate resource
management in uplink low-altitude heterogeneous networks. Specifically, we propose a flying access
point (FAP)-coordinated multi-point packet delivery mechanism with a unified resource allocation
(URA) scheme to efficiently manage spatial, frequency, and temporal resources. This includes
subchannel allocation, time slot partitioning, and pilot length design. Then, we derive a lower
bound (LB) on network availability (NA) and reveal that extended heterogeneity significantly
degrades the LB due to: 1) resource reduction under URA; and 2) the independence in ensuring
services under heterogeneity. To mitigate this degradation, we derive a closed-form condition on the
required number of FAPs by relaxing the LB, thereby ensuring sufficient spatial resources to achieve
the target NA. Meanwhile, we derive closed-form expressions for jointly approximating the optimal
number of UEs sharing time-frequency resources and the pilot length. This optimization improves
resource efficiency for NA by balancing the post-processing signal-to-noise ratio and its associated
thresholds to satisfy reliability requirements under heterogeneous conditions. Numerical results
validate the analysis and demonstrate that the proposed resource management strategy achieves the
target NA under increased heterogeneity, thereby outperforming existing approaches.

### C250. Adversarially Robust Wideband Spectrum Sensing in the Frequency Domain

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568824
- Published: 2026-06-16

Abstract:

Deep learning-based wideband spectrum sensing, utilizing frequency-domain representations as input,
has achieved promising detection performance, but its robustness against adversarial examples
remains underexplored. This work provides a comprehensive analysis of the adversarial vulnerability
of frequency-domain-inputs-based wideband spectrum sensing models and proposes a practical defense
strategy. We first investigate the differentiability of frequency-domain transformations and
introduce a conjugate-based gradient approximation to enable effective gradient-based attacks. Using
this framework, three types of white-box attacks and a transfer-based black-box attack are
constructed to evaluate model robustness. Results show that even small perturbations can severely
degrade detection probability while dramatically increasing false alarms. To mitigate these
vulnerabilities, we propose FAPE-CNN, an autoencoder-based frequency-domain defense method that
reconstructs perturbed spectral features using convolutional blocks enhanced with channel attention.
By exploiting the invertibility of the DFT, FAPE-CNN restores the clean spectral structure and
suppresses perturbations before transforming signals back to the time domain. Extensive experiments
across multiple wideband spectrum sensing models demonstrate that FAPE-CNN effectively restores
detection accuracy under various adversarial attacks and SIR conditions, achieving strong
generalization even to unseen attack types. Furthermore, we reveal that adversarial perturbations
crafted for deep models also impair traditional energy-detection methods, while FAPE-CNN
significantly improves their robustness.

### C251. Visibility-Aware Satellite Selection and Resource Allocation in Multi-Orbit LEO Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568822
- Published: 2026-06-16

Abstract:

Multi-orbit low-earth-orbit satellite communication is a promising infrastructure for truly global
coverage in future space-air-ground integrated networks. Yet jointly optimizing satellite selection,
user association, and resource allocation under dynamic visibility in multi-orbit constellations
remains challenging due to heterogeneous, time-varying coverage and interference coupling. We
propose a dynamic visibility-aware framework that selects serving satellites across orbital layers
and jointly optimizes user association/bandwidth and power allocation. We formulate a sum-rate
maximization problem with per-satellite power budgets and multi-orbit constellation-size
constraints, which is NP-hard due to mixed-integer non-convexity. To solve it, we develop a tailored
algorithm that combines Markov approximation for tractable combinatorial search, a matching-game
mechanism for user association and bandwidth allocation, and a Lagrangian-dual based method for
power allocation within a block coordinate descent procedure. Simulations show consistent
convergence across all considered scenarios, and extensive comparisons with four representative
benchmark schemes demonstrate an average 7.85% sum-rate gain over the best-performing baseline.

### C252. Gaussian Arimoto–Blahut Algorithm for Capacity Region Calculation of Gaussian Vector Broadcast Channels

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11568542
- Published: 2026-06-16

Abstract:

This paper is concerned with the computation of the capacity region of a continuous, Gaussian vector
broadcast channel (BC) with covariance matrix constraints. Since the decision variables of the
corresponding optimization problem are Gaussian distributed, they can be characterized by a finite
number of parameters. Consequently, we develop new Arimoto–Blahut (AB)-type algorithms that can
compute the capacity without discretizing the channel. First, by exploiting projection and an
approximation of the Lagrange multiplier, which are introduced to handle certain positive
semidefinite constraints in the optimization formulation, we develop the Gaussian AB algorithm with
projection (GAB-P). Then, we demonstrate that one of the subproblems arising from the alternating
updates admits a closed-form solution. Based on this result, we propose the Gaussian AB algorithm
with alternating updates (GAB-A) and establish its convergence guarantee. Furthermore, we extend the
GAB-P algorithm to compute the capacity region of the Gaussian vector BC with both private and
common messages. All the proposed algorithms are parameter-free. Lastly, we present numerical
results to demonstrate the effectiveness of the proposed algorithms.

### C253. Secure ISAC With Fluid Antenna Systems: Joint Precoding and Port Selection

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11563569
- Published: 2026-06-15

Abstract:

This paper presents a novel framework for enhancing physical-layer security in integrated sensing
and communication (ISAC) systems by leveraging the reconfigurability of fluid antenna systems (FAS).
We propose a joint precoding and port selection (JPPS) strategy that maximizes the sum secrecy rate
while simultaneously ensuring reliable radar sensing. The problem is formulated using fractional
programming (FP) and solved through an iterative algorithm that integrates FP transformations with
successive convex approximation (SCA). To reduce computational complexity, we further develop low-
complexity schemes based on zero-forcing (ZF) precoding, combined with greedy port selection and
trace-inverse minimization. Simulation results show substantial improvements in both secrecy
performance and sensing accuracy compared to conventional baselines, across a wide range of FAS port
number, user loads, and sensing targets. These findings highlight the critical importance of FAS
geometry optimization in enabling secure and efficient joint communication-sensing for next-
generation wireless networks.

### C254. LRTV-PLA: Lightweight and Robust Physical-Layer Authentication With Time-Varying Distribution Shift in Dynamic Wireless Environments

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11563567
- Published: 2026-06-15

Abstract:

CSI-based physical-layer authentication (PLA) is a promising solution for securing access in
wireless communication systems. However, distribution shifts caused by time-varying CSI and
computational limitations due to constrained edge resources jointly degrade authentication accuracy.
Existing methods lack effective modeling of the temporal dynamics and long-range dependencies in
time-varying CSI and high computational costs, resulting in limited robustness and generalization in
dynamic environments. To address these challenges, we propose LRTV-PLA, a lightweight and robust PLA
with time-varying distribution shift in dynamic wireless environments. Specifically, we propose
temporal interpolation with contrastive regularization (TICR) to address sparse CSI sequences by
interpolating missing data and constraining cross-time variation. We also adopt a shallow
autoencoder for nonlinear dimensionality reduction (SAE-NLDR) to reduce cost while preserving
discriminative features. We further introduce LinA-BiLSTM, which combines bidirectional LSTM for
short-term dependencies with linformer-based mulit-head attention for efficient long-range modeling,
reducing attention complexity from $O(n^{2})$ to $O(n)$ and enabling lower latency and memory usage
on edge devices. Finally, extensive experiments conducted in real-world scenarios demonstrate that
the proposed method outperforms existing approaches in accuracy, robustness, and resource
efficiency. For example, in the street scenario, our method improves authentication accuracy by
1.47% compared to the best baseline, shortens authentication time by approximately 60%,decreases
memory usage by around 36%, and reduces the standard deviation from 1.52 to 0.95.

### C255. A Novel 6G AAV-to-Ground MIMO Channel Model for Long-Range Communications Incorporating Troposcatter Characteristics

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11563714
- Published: 2026-06-15

Abstract:

For future sixth generation (6G) space-air-ground-sea integrated networks, leveraging troposcatter
for beyond line-of-sight (BLoS) propagation offers a promising solution to achieving long-range
autonomous aerial vehicle (AAV) communications. In this paper, a three-dimensional (3D) multiple-
input multiple-output (MIMO) geometry based stochastic model (GBSM) is proposed for long-range AAV-
to-ground (A2G) communications. The proposed channel model incorporates AAV 3D mobility and
troposcatter characteristics, enabling a distance-dependent transition from visual-range to BLoS
communications. A path loss model that accounts for stochastic obstacle deployments and troposcatter
characteristics is developed, and the corresponding link budget is calculated to evaluate the
feasibility of BLoS communications. Furthermore, troposcatter clusters are modeled and their space-
time evolution is characterized to capture channel non-stationarity. Statistical properties,
including space-time-frequency correlation function (STF-CF), delay/Doppler power spectral densities
(PSDs), root mean square (RMS) delay/Doppler spreads, and coherence bandwidth/time, are also derived
and analyzed. The proposed channel model provides valuable guidance for the design of long-range A2G
communications.

### C256. Spectrally Efficient Time-Frequency Space Modulation: A Delay-Doppler Domain FTN Waveform for ISAC Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11561782
- Published: 2026-06-12

Abstract:

This paper introduces the spectrally efficient time-frequency space (SETFS) modulation, a two-
dimensional (2D) modulation extending the concepts of spectrally efficient frequency division
multiplexing (SEFDM) and orthogonal time–frequency space (OTFS) modulation by increasing the
spectral overlap at two levels, i.e., in both frequency and Doppler domains. This double compression
improves the use of the available spectrum. Moreover, in SETFS, the periodicity in both time and
frequency is maintained through the use of a double cyclic prefix (DCP) in order to simplify channel
equalization and avoid 2D inter-symbol interference (ISI). However, the presence of a spectral
overlap unavoidably induces 2D inter-carrier interference (ICI), that makes symbol detection more
complicated. To mitigate channel estimation errors and also support high-resolution sensing, a novel
channel estimator, dubbed Newton-based estimation and spectral cancellation algorithm (NESCA), is
proposed. Numerical results show that SETFS achieves up to a 24% gain in the achievable
communication rate with respect to OTFS at the cost of higher receiver complexity. Combined with
NESCA, SETFS provides near optimal delay and Doppler estimation, outperforming other three
algorithms available in the technical literature. In terms of communication performance, SETFS
employing the NESCA, followed by a minimum mean square error equalizer and iterative detector with
soft symbol mapping, reaches quasi optimal capacity, while throughput saturation occurs with an SNR
gap of about 10 dB in favor of OTFS-DCP and increasing with less advanced estimators. Nevertheless,
SETFS combined with NESCA achieves a better communication-sensing tradeoff, improving spectral
efficiency up to 25% with respect to OTFS at the price of a higher detection complexity. Overall,
SETFS offers a relevant tradeoff between spectral efficiency, complexity and sensing accuracy,
making it a promising candidate for future wireless systems.

### C257. Channel Charting With Physical Channel Fingerprints for Massive MIMO-OFDM Channel Acquisition

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11561835
- Published: 2026-06-12

Abstract:

The advancement of 6G mobile communication and positioning technologies has amplified the
significance of location-aware tools, such as location-indexed channel fingerprints (CFs) and
channel charting, which are becoming key enablers for massive MIMO-OFDM systems. In this paper, we
propose a novel channel charting with physical CFs (PCFs) and demonstrate its effectiveness in
channel state information (CSI) acquisition. First, we define the PCF based on a cluster-based
geometric stochastic channel model (GBSM), enabling a comprehensive representation of physical
channel characteristics using a compact set of parameters. We then develop a methodology for PCF
acquisition in massive MIMO-OFDM systems. By exploiting the relationship between PCFs and the space-
frequency-time (SFT) domain channel, the proposed method extracts PCFs from multi-location channel
measurements and constructs a structured channel charting with location-indexed PCFs. Furthermore,
we propose a low-complexity algorithm to acquire beam domain statistical CSI (sCSI) using the PCFs
in the channel charting. The resulting sCSI can be directly employed as prior information for
channel estimation. Simulation results show that the proposed method delivers sCSI performance
comparable to traditional online probing techniques, and the generated sCSI can serve as reliable
prior knowledge to significantly enhance the accuracy of channel estimation. These results validate
the proposed PCF as a powerful and versatile tool for channel acquisition and system design of the
next-generation mobile communication.

### C258. Enabling Efficient Large Language Model Inference Over Wireless Networks With Caching

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11558591
- Published: 2026-06-11

Abstract:

With the proliferation of large language models (LLMs), cloud-based LLM serving mechanisms may cause
network congestion and high serving delay. Edge computing offers a solution to alleviate backhaul
pressure and reduce serving delay by deploying LLMs on edge servers and providing LLM inference
services in users’ proximity. However, user accuracy requirements vary over time, and mismatches
between these requirements and the deployed LLMs at the edge may lead to inefficient resource usage
and increased serving delay. To address this, we formulate a joint LLM caching, inference task
scheduling, and network resource allocation problem to minimize LLM serving delay under unknown
time-varying user accuracy requirements. To solve the problem, we first derive closed-form solutions
for optimal computation and communication resource allocation under any LLM caching and task
scheduling policies. Then, we employ an improved branch-and-bound algorithm to obtain optimal task
scheduling policies under any LLM caching strategies. Finally, we propose an improved double deep
Q-network (DDQN)-based algorithm to determine the LLM caching decisions. It incorporates a state
coding and action aggregation (SCAA) mechanism within the deep neural networks (DNNs) of the
traditional DDQN. The SCAA-DNNs involve an input-layer gating mechanism to encode users’ request
states for LLMs and a two-layer output architecture that dynamically aggregates LLM caching actions
to generate the corresponding state-action values, thereby improving learning efficiency and
accelerating convergence in large discrete action spaces. Experimental results show that the
proposed scheme could rapidly converge and reduce average user delay by up to 20.8% compared to
benchmarks.

### C259. Spectrally Enhanced Subcarrier Filtering OFDM via Waveform Index Modulation

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11558592
- Published: 2026-06-11

Abstract:

Index modulation (IM) techniques have been widely studied over the past decade for their ability to
enhance spectral and energy efficiency by exploiting additional degrees of freedom (DoF) in
waveforms. In this paper, we propose a novel subcarrier filtering orthogonal frequency-division
multiplexing (OFDM) scheme, named waveform index modulation (WIM), to boost the spectral efficiency
(SE) of OFDM systems without compromising other performance metrics. In WIM-OFDM, information is
conveyed not only by the modulated constellation symbols but also by altering the subcarrier filter
shapes, thereby utilizing an additional DoF in the OFDM signaling process. An SE-enhanced version,
referred to as generalized WIM-OFDM (GWIM-OFDM), is also designed to further boost the index
transmission rate by maximizing the DoF for filter selection on each subcarrier. Additionally, the
optimization of subcarrier filter shapes is formulated, and a special case of subcarrier filter pair
can be optimized by utilizing the proposed non-convex to convex scaling method. At the receiver, a
low-complexity interference cancellation algorithm is proposed to eliminate the introduced inter-
carrier interference caused by the non-orthogonal subcarrier shapes. Finally, to validate the
proposed scheme, closed-form expressions for the achievable rates and the upper bound on the average
bit error rate are derived to prove the superiority of our WIM-OFDM and GWIM-OFDM schemes
theoretically. Monte Carlo simulation results corroborate the benefits of the proposed scheme, that
is, the GWIM-OFDM scheme exhibits 4.7 to 6.1 dB performance gain, considering both bit error rate
and peak-to-average power ratio, compared with the traditional OFDM and other IM benchmarking
schemes under the same spectrum mask at different transmission rate scenarios.

### C260. Exploiting Integrated Covert Communications and Sensing in Near-Field Region

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11558590
- Published: 2026-06-11

Abstract:

Emerging wireless applications pursue a paradigm shift towards the integrated system that is capable
of secure data transmission and high-resolution sensing in near-field environments. Conventional
far-field use-cases suffer from the fundamental limitations in security, spatial precision, and
spectral coexistence. Against this backdrop, this paper investigates an integrated covert
communications and sensing (ICCS) system operating in the near-field environment. Specifically, the
transmitter (Alice) aims to covertly convey messages to legitimate receivers (Bobs), while
circumventing the detection by the eavesdropper (Willie) as well as improving the sensing
performance at the target. To elevate communication performance, we aim to maximize the achievable
sum rate to jointly optimize the communication and sensing beamforming matrices at Alice. The
optimization problem is subject to multiple constraints with coupled variables: the transmit power
budget at Alice, the minimum communication rate requirements for Bob, the Cram $\acute {e}$ r-Rao
bound (CRB) constraint to ensure accurate parameter estimation in sensing, and the covertness
constraint against Willie’s detection. Given the non-convex nature of the formulated problem, an
efficient successive convex approximation and semidefinite relaxation algorithms are proposed. In
addition, we provide a theoretical analysis to confirm the convergence behaviour of the proposed
algorithm, which can achieve the near-optimal solution. Finally, the numerical results are presented
to highlight the superiority of the proposed ICCS system over existing counterparts. These results
numerically verify the effectiveness of the proposed approach in enhancing communication rates while
maintaining sensing performance and covertness in the near-field regime.

### C261. Pinching Antenna and Movable Signal Enabled Wireless Communication

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11558589
- Published: 2026-06-11

Abstract:

Pinching-antenna systems (PASS) reshape wireless channels by moving pinching elements along
dielectric waveguides. Movable signals (MS) and rate-splitting multiple access (RSMA) add frequency-
domain flexibility and robust interference management, but these three dimensions are often studied
in isolation. This paper proposes a unified PASS–MS–RSMA framework for downlink max–min fairness
(MMF). We first develop a channel model that captures in-waveguide attenuation and phase via an
effective refractive index, together with free-space path loss and phase, and extend it to MS by
small carrier-frequency offsets. On this basis, we formulate a joint MMF problem over pinching-
antenna positions, carrier frequency, and RSMA power and common-rate allocation. To solve the
resulting nonconvex problem, we design two optimization algorithms. The first scheme is a baseline
alternating optimization (AO) scheme that combines bisection on the MMF level with a proximal
successive convex approximation (P-SCA) for the RSMA variables and a proximal gradient step for the
PASS–MS geometry and frequency. The second method uses an explicit geometry–frequency analysis to
strengthen the design. In a high-SNR regime, we show that the MMF rate is well approximated by a
monotone function of the harmonic mean of the users’ channel gains. This leads to a surrogate MMF
objective that depends only on the PASS–MS channel and yields closed-form gradients with respect to
antenna positions and carrier frequency. We then build a harmonic-mean-guided proposal-and-
refinement algorithm in which the baseline AO–P-SCA scheme provides local exact-MMF refinement and
the harmonic-mean gradient provides geometry–frequency trial moves filtered by the same exact-MMF
Armijo acceptance rule. Numerical results demonstrate that the proposed PASS–MS–RSMA design achieves
a much higher MMF rate and coverage probability than PASS-only, MS-only, and MS–NOMA/OMA benchmarks,
and that it also outperforms compact and aperture-matched single-RF phased-array baselines together
with an RIS-aided baseline under matched element counts, carrier/bandwidth settings, and total-power
budget. They also show that the harmonic-mean-guided variant attains almost the same MMF performance
as the exact alternating scheme while requiring substantially lower computational effort.

### C262. Generative Feature Imputing—A Technique for Error-Resilient Semantic Communication

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11559159
- Published: 2026-06-11

Abstract:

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

### C263. Hierarchical Scalable Cell-Free RAN: Performance Analysis and Structured Massive Access

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11559201
- Published: 2026-06-11

Abstract:

Cell-free massive multiple-input multiple-output (CF-mMIMO) is a promising technology for sixth-
generation mobile communication systems. Building upon conventional CF-mMIMO, the cell-free radio
access network (CF-RAN) architecture distributes physical-layer functionalities among access points
(APs), edge distributed units (EDUs), and user-centric distributed units (UCDUs), striking a balance
between complexity and performance. However, prior studies on CF-RANs have primarily focused on the
physical-layer, while the scalability of the medium access control (MAC) layer remains
insufficiently explored. This paper proposes a novel hierarchical scalable CF-RAN architecture that
fully exploits the functional potential of distributed UCDUs, enabling a comprehensive decentralized
paradigm spanning from the physical-layer to the MAC-layer. Closed-form uplink spectral efficiency
(SE) expressions are derived for maximum ratio (MR), distributed full-pilot zero-forcing (FZF), and
distributed joint partial zero-forcing (JP-ZF) combining, explicitly accounting for imperfect
channel state information and pilot contamination. The analytical insights reveal the improved
scalability and how distributed processing and partial information availability affect system
performance. To support large-scale deployments, we further develop a structured massive access
scheme, including UCDU-EDU deployment, UE-UCDU association, distributed pilot assignment and AP-UE
association, centralized refinement, and distributed power control. Simulation results verify the
accuracy of the theoretical analysis and demonstrate the superior SE, favorable fairness, and
enhanced scalability of the proposed schemes.

### C264. Enable Scalable and Secure ISAC-WPT in Wireless Scenarios

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11557327
- Published: 2026-06-10

Abstract:

Integrated Sensing and Communication (ISAC) and Wireless Power Transfer (WPT) technologies enable
the transmission of wireless waves to power battery-free user devices while simultaneously
supporting their communication and environmental sensing functions. However, as the number of users
increases in such scenarios, existing ISAC-WPT schemes face challenges of overload interference and
security vulnerabilities. To this end, this paper proposes a Scalable and Secure ISAC-WPT (S2SCPT)
scheme. Specifically, the uplink base station integrates OFDMA and NOMA technologies, utilizing a
three-dimensional resource optimization strategy to suppress multi-user interference, which balances
communication and sensing performance while supplying power to energy harvesting receivers (EHR).
For security, a dynamic subcarrier hopping and directional power modulation scheme based on OFDMA is
developed to enhance Physical-layer Key Generation (PKG); downlink users utilize cyclic codes and an
ACK verification mechanism to locate subcarriers and protect WPT security. Experimental results
indicate that, in multi-user scenarios, the proposed method increases the communication rate by up
to 26% while maintaining sensing performance; during WPT, it reduces power consumption by 11%
without compromising communication rates, and enhanced PKG demonstrates significant advantages in
the system’s sum secret key rate.

### C265. Generalized Signal Design for RF and Optical SWIPT in Space–Air–Ground Integrated Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11556214
- Published: 2026-06-09

Abstract:

Simultaneous wireless information and power transfer (SWIPT) has emerged as a cornerstone technology
for sustainable connectivity in sixth-generation (6G) space–air–ground integrated networks (SAGIN).
This paper proposes a unified signal design framework that jointly supports radio-frequency (RF)
coherent reception and noncoherent energy detection with co-located or separated deployments of
information/energy receivers (IR/ER), thereby bridging RF and intensity-modulation/direct-detection
(IM/DD) optical links. Guided by reliability, spectral efficiency, and harvested power metrics, we
develop a generalized signal design framework based on a refined sphere-packing aimed at
constructing high-dimensional symbols across space-time-frequency resources subject to symbol-level
wireless power transfer constraints and an average power budget. The resulting nonconvex
quadratically constrained quadratic program (QCQP) is efficiently solved using an alternating
semidefinite programming–linear programming (ASDP–LP) method and an augmented Lagrangian dual-ascent
(ALDA) algorithm. Analytical and simulation results confirm that the proposed approach achieves
significant gains in communication-power trade-offs compared with conventional schemes, providing a
foundation for sustainable RF–optical SWIPT in future 6G integrated networks.

### C266. Semantic-Empowered Simultaneous Wireless Power Transfer and Anti-Jamming Communication in UAV Relay Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11556237
- Published: 2026-06-09

Abstract:

Benefiting from the flexible deployment capability and favorable propagation condition, the unmanned
aerial vehicle (UAV) relay networks are crucial for rapid coverage extension and resilient
connectivity in adversarial communication environments. However, the transmission effectiveness is
constrained by scarce energy resource and severe hostile jamming attacks. Motivated by this need,
this paper investigates the semantic communication (SemCom) empowered UAV relay networks that
integrates SemCom with simultaneous wireless information and power transfer (SWIPT). For the first
time, the semantic encoding/decoding is embedded into the two-hop communication while the power-
splitting (PS) jointly coordinates information transmission and energy harvesting. With the
imperfect channel state information (CSI), we formulate the worst-case sum SemCom rate maximization
problem subject to the constraints of semantic decoding feasibility, energy harvesting and transmit
power. To address the intractable problem, we develop a robust three-step monotonic-optimization
(MO) framework with low-complexity feasibility checking algorithm (LFCA). Firstly, a robust
generalized discretization approach is used to convert the imperfect CSI. Then, the MO framework
with LFCA is presented to obtain optimal solution of transmit beamformer, receive decoder and PS
ratio with dimension reduction method. Simulations results show that proposed MO-LFCA scheme
outperforms conventional bit-level SWIPT scheme and the other benchmark schemes versus different
jamming power levels and antenna configurations, demonstrating that the integration of SemCom and
SWIPT mechanism can enhance anti-jamming and efficiency performance in UAV relay networks.

### C267. Dynamic-Weight Multi-Objective Optimization for Multi-UAV Collaborative ISCPT Networks: A Pareto-Based Learning Framework

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11556239
- Published: 2026-06-09

Abstract:

Uncrewed aerial vehicle (UAV)-assisted integrated sensing, communication, and power transfer (ISCPT)
is an emerging multi-functional wireless paradigm. By leveraging UAV’s mobility and flexible
deployment, together with the benefits of ISCPT, UAV-assisted ISCPT is able to simultaneously
provide sensing, communication, and wireless power transfer services to ground IoT users. In order
to satisfy the heterogeneous requirements of ISCPT users with limited resources, multi-objective
optimization design becomes essential in UAV-assisted ISCPT. To effectively achieve the trade-offs
among different objectives, a common and efficient approach is to assign task weights to the
objectives for emphasizing their relative importance. In conventional fixed-weight (FW)-based deep
learning (DL) methods, each weight setting requires one well-trained model. Once the weights change,
the model has to be retrained. In UAV-assisted ISCPT, weights may vary over time as services
progress. If traditional FW-based DL methods are applied, the system has to train and store a large
number of neural network models to adapt to various weights, incurring substantial computation and
storage overhead. To overcome such limitations, we propose a dynamic-weight multi-objective
framework that integrates a Pareto-conditioned graph neural network (PCGNN) with a weight-space
multi-partitioning (MP) training strategy (PCGNN-MP) to jointly optimize three-dimensional
deployment and power control of UAVs. Particularly, by learning multiple weight-conditioned models
through one-time training and constructing a compact set of non-dominated solutions via model-level
Pareto filtering, PCGNN-MP is able to rapidly adapt to varying weights without retraining, and it
only requires training and storing a small set of models, which is much smaller than the number of
possible weight configurations. Simulation results show that PCGNN-MP achieves a Pareto-front
hypervolume comparable to that of the FW-based DL methods, while notably reducing computational and
storage overhead by about 96% and 90%, respectively.

### C268. Joint Beamforming and Beam Scheduling in SWIPT for Fractionated Spacecraft Systems

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11556225
- Published: 2026-06-09

Abstract:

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

### C269. LAWNs Meet SWIPT: Beamforming and Power Splitting Optimization for Predictive Control

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11556215
- Published: 2026-06-09

Abstract:

Simultaneous wireless information and power transfer (SWIPT) has emerged as a promising paradigm for
enabling sustainable connectivity in battery-limited low-altitude wireless networks (LAWNs). This
paper investigates a SWIPT-enabled LAWN system in which a multi-antenna base station (BS)
simultaneously delivers control information and wireless energy to a fleet of uncrewed aircraft
systems (UASs) via power splitting. In particular, the BS remotely guides the UASs to accurately
track predefined reference trajectories toward their destinations while avoiding multiple mobile no-
fly zones (NFZs). To guarantee collision-free path planning, we first construct smooth and safe
reference trajectories using stream function theory. Then, a real-time optimization problem is
formulated, which jointly takes into account the wireless control cost and energy sustainability by
optimizing control inputs, transmit beamforming vectors, and the power splitting ratios. To address
the resultant non-convex problem, a two-stage optimization framework is proposed. First, we develop
a model predictive control (MPC)-based method to generate predictive control inputs. Subsequently,
we derive a computationally efficient iterative algorithm to optimize the beamforming vectors and
power splitting ratios by applying semidefinite relaxation (SDR) and successive convex approximation
(SCA) techniques. We further prove that the SDR is tight for our formulation. Extensive numerical
results demonstrate that our proposed design significantly outperforms benchmark schemes in terms of
tracking accuracy and harvested energy, thereby validating its effectiveness for sustainable
implementation in LAWN systems.

### C270. Design of Near-Field ISAC-Enabled Vehicular Networks With Transmitting RISs

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556316
- Published: 2026-06-09

Abstract:

In this paper, we investigate a near-field Internet of Vehicles scenario that utilizes a dual-array
antenna architecture and incorporates a transmitting reconfigurable intelligent surface
(T-RIS)-assisted integrated sensing and communication (ISAC) to assist driving. A high-frequency
large antenna phased array constructed from low-cost energy-efficient T-RIS forms a near-field
spherical wave electromagnetic environment. The vehicle communicates with a roadside small base
station (SBS) while performing radar detection of the region of interest (RoI) to enhance driving
safety. First, we use the kinematic behavior of the vehicle to predict the RoI. Then, we propose a
unified optimization framework for all architectures aimed at maximizing the overall gains in both
sensing and communication performance, investigating performance upper bounds and associated trade-
offs, and proposing a fairness-enhanced scheme. Finally, we propose an integrated sensing,
positioning, and communication scheme that derives the multi-objective Cramér-Rao Bound (CRB) for
the joint estimation of azimuth, elevation, and range information, and we formulate and solve the
problem of minimizing the CRB with guaranteed communication quality. Simulation results demonstrate
that the proposed schemes effectively focus on both the RoI and SBS regions, contributing to
enhanced driving safety. Additionally, our findings reveal the inherent performance trade-offs
between sensing and communications in vehicular networks, and validate the energy efficiency
superiority of the proposed T-RIS-aided architecture.

### C271. TRACE: A Graph-Constrained Transformer for Communication-Efficient Distributed Routing in LEO Constellations

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556312
- Published: 2026-06-09

Abstract:

Large-scale Low Earth Orbit (LEO) constellations often experience high node failure rates caused by
dynamic environmental factors (random failures), such as satellite maneuvers, or by cyber or
physical attacks on critical nodes (targeted attacks), which pose unique challenges for routing
optimization. Traditional algorithms such as Dijkstra suffer from limited parallel scalability on
GPUs due to irregular neighbor distributions, while deep learning methods lack generalization
ability. To address these challenges, we propose TRACE (Topology-aware Routing via Adjacent-
Constraint Encoding), a graph-constrained Transformer architecture equipped with a cascaded multi-
head attention decoder for distributed dynamic routing in LEO domains. To improve algorithm
throughput and resilience against random failures and targeted attacks, we further design NFD
(Navigator–Follower Distillation), a self-distillation framework which enables each agent to learn
routing policies from Monte Carlo episodes. Furthermore, a hierarchical distributed routing
architecture is developed to extend the proposed method to multi-domain scenarios. Simulation
results demonstrate that TRACE with NFD achieves near-optimal routing accuracy with controllable
inter-domain errors, while significantly improving throughput compared with mainstream routing
algorithms.

### C272. Analysis and Optimization Framework for STAR-RIS-Aided Short-Packet Systems With Covert Rate-Splitting Signaling

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556331
- Published: 2026-06-09

Abstract:

In this paper, we investigate the performance of simultaneous transmitting and reflecting
reconfigurable intelligent surface (STAR-RIS)-enabled short-packet communication (SPC) systems that
employ covert rate-splitting (RS) to facilitate applications of Internet-of-Things (IoT). Under the
generalized model of the $\alpha $ - $\eta $ - $\kappa $ - $\mu $ fading, we analyze covertness by
first deriving a closed-form expression for the warden’s detection error probability (DEP) and then
deducing the optimal detection threshold at which the DEP is minimized. From this optimal DEP, we
guide the choice of the feasible power-allocation (PA) region at which the warden’s produced DEP is
always beyond the minimal acceptable covertness. On the other hand, we develop mathematical
frameworks for evaluating the system’s block-error rate (BLER) and the ergodic rate (ER), as well as
providing guidelines on how to access their performance limits at high signal-to-noise ratio,
especially the diversity orders and ergodic slopes of the users. Furthermore, we also propose to
enhance the system performance by jointly optimizing the PA and RS coefficients in order to: 1)
minimize the maximum BLER across private users subject to a minimum covertness requirement and 2)
maximize the minimum ER across users subject to covertness and decoding constraints. Numerical
results confirm the analytical expressions and show that the proposed optimization efficiently tunes
the PA and RS coefficients to achieve the BLER and ER fairness objectives.

### C273. Sensing-Assisted Secure Communication With Beam Hopping for LEO-ISAC Satellite Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556325
- Published: 2026-06-09

Abstract:

To address the secure downlink communication problem of communication-sensing collaboration in low
earth orbit beam hopping integrated sensing and communication (LEO-BH-ISAC) satellite systems, we
propose the concept of credible communication and sensing airspace (CCSA). Specifically, CCSA is
defined as the intersection of credible communication airspace (CCA), which guarantees secure
communication for legitimate users, and credible sensing airspace (CSA), in which eavesdroppers are
effectively intercepted. To maximize the CCSA, an optimally balanced beam configuration and power
allocation model is established to quantify the relationship between satellite resources and the
CCSA. Subsequently, a staged multi-dimensional resource allocation algorithm is proposed, which
first accomplishes beam pre-configuration and time slot allocation, and then realizes dynamic power
allocation between communication and sensing beams via alternating iterative optimization.
Simulation results demonstrate that this method can meet the differentiated throughput requirements
of all cells. Meanwhile, compared with the average power scheme, the CCSA is improved by 16.5% on
average, and both the secrecy rate and the interception probability approach their theoretical
values. Furthermore, the CCSA can be expanded by increasing the power of communication and sensing
beams and reducing the secrecy rate threshold. This work validates the effectiveness of the CCSA,
providing new ideas for communication-sensing collaboration in LEO-BH-ISAC satellite systems.

### C274. Coordinated Slice Management for Non-Stationary Mobile Networks: A Hierarchical Timescale Scheduling Method

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556332
- Published: 2026-06-09

Abstract:

In this paper, we propose a hierarchical scheduling method for enhanced mobile broadband and ultra-
reliable low-latency communication slices in mobile networks with non-stationary traffic arrivals,
where resource allocation and traffic scheduling are decoupled into intra-slice and inter-slice
processes operating on different timescales. An effective bandwidth estimation algorithm is
developed, dynamically triggered by traffic fluctuations to determine transmission rates that ensure
ultra-reliable delay guarantees under non-stationary arrivals. The intra-slice scheduling is
formulated as a generalized assignment problem, for which we design an efficient algorithm that
maximizes throughput under transmission rate constraints and guarantees a provable approximation
ratio. We propose an inter-slice online resource allocation algorithm to enhance long-term system
utility and establish that it admits a sublinear dynamic regret bound in piecewise-stationary
environments. Numerical results demonstrate that the proposed method outperforms alternatives,
improving system utility while satisfying slice requirements.

### C275. A Geometrically-Constrained Separable Multidimensional OMP for Joint Channel Estimation and Localization in RIS-Assisted ISAC System

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556298
- Published: 2026-06-09

Abstract:

This paper investigates the joint channel estimation and localization problem for integrated sensing
and communication (ISAC) systems assisted by a reconfigurable intelligent surface (RIS). The key
technical challenges involve addressing the computational complexity of high-dimensional sparse
recovery while effectively exploiting geometric relationships in parameter estimation. To begin
with, we formulate the joint estimation problem as a geometrically-constrained sparse recovery task
based on maximum a posteriori estimation principles, incorporating physical feasibility constraints.
Then, we propose the geometrically-constrained separable multidimensional orthogonal matching
pursuit (GSMOMP) algorithm, which iteratively executes three key procedures: 1) coarse candidate
selection via separable projections to avoid high-dimensional tensor construction; 2) geometric
feasibility filtering to eliminate physically implausible propagation paths; and 3) refined atom
selection with joint parameter updates that concurrently optimize both channel estimates and
location parameters. The convergence is ensured by analytically demonstrating the monotonic decrease
of the residual error. Finally, numerical results verify the effectiveness of the proposed
algorithm, which achieves substantial computational efficiency improvement compared to conventional
MOMP while maintaining comparable localization and angular estimation accuracy.

### C276. MIMO-AFDM Outperforms MIMO-OFDM in the Face of Hardware Impairments

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556327
- Published: 2026-06-09

Abstract:

The impact of both multiplicative and additive hardware impairments (HWIs) on multiple-input
multiple-output affine frequency division multiplexing (MIMO-AFDM) systems is investigated. For
small-scale MIMO-AFDM systems, a tight bit error rate (BER) upper bound associated with the maximum
likelihood (ML) detector is derived. By contrast, for large-scale systems, a closed-form BER
approximation associated with the linear minimum mean squared error (LMMSE) detector is presented,
including realistic imperfect channel estimation scenarios. Our first key observation is that the
full diversity order of a hardware-impaired AFDM system remains unaffected, which is a unique
advantage. Furthermore, our analysis shows that: 1) the BER results derived accurately predict the
simulated ML performance in moderate-to-high signal-to-noise ratios (SNRs), while the theoretical
BER curve of the LMMSE detector closely matches that of the Monte-Carlo based one; 2) MIMO-AFDM is
more resilient to multiplicative distortions, such as phase noise and carrier frequency offset,
compared to its orthogonal frequency division multiplexing (OFDM) counterparts. This is attributed
to its inherent chirp signal characteristics; and 3) MIMO-AFDM consistently achieves superior BER
performance compared to conventional MIMO-OFDM systems under the same additive HWI conditions, as
well as different velocity values. The latter is because MIMO-AFDM is also resilient to the
additional inter-carrier interference (ICI) imposed by the nonlinear distortions of additive HWIs.
In a nutshell, compared to OFDM, AFDM demonstrates stronger ICI resilience and achieves the maximum
full diversity attainable gain even under HWIs, thanks to its intrinsic chirp signalling structure
as well as to the beneficial spreading effect of the discrete affine Fourier transform.

### C277. ORIS-Assisted SWIPT Underwater OWC System With Different Transmission Protocols

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11556305
- Published: 2026-06-09

Abstract:

In Internet of Underwater Things (IoUT) scenarios, power-hungry devices need to periodically harvest
energy to be alive. By dynamically controlling and redirecting the optical beam, reconfigurable
intelligent surfaces (RIS) can enhance both the energy transfer and information reception processes,
thereby improving the sustainability of low-power underwater devices. Simultaneous wireless
information and power transfer (SWIPT) systems allows to harvest energy and receive data from the
transmitted optical beam, thus feeding the low-power receiver (Rx) while downloading data. However,
realistic underwater scenario can strongly affect the performance of such systems. This paper
investigates the performance of ORIS-assisted SWIPT system under a realistic unified channel model
for underwater optical wireless communications (OWC), considering both coherent and non-coherent
detection schemes. Considering multiple attenuation losses, underwater turbulence, pointing error,
and angle of arrival deviation, we derive the joint outage probability of an ORIS-aided SWIPT OWC
system for different transmission protocols based on different resources that are allocated. Three
approaches are investigated i.e., ( $i$ ) power-splitting (PS), (ii) time-switching (TS), and (iii)
element-splitting (ES). While PS and TS are based on all-passive RIS elements, ES considers hybrid
(active and passive) elements. Simulation results show enhanced performance obtained with ES
approach for low signal-to-noise ratio (SNR), while PS outperforms ES for high SNR.

### C278. Protograph LDPC-Coded Non-Uniform SCMA With Segment Wise Interleaved Transmission: A Promising Coded-Modulation Technique for SWIPT-Enabled 6G Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11554047
- Published: 2026-06-08

Abstract:

This paper is concerned with sparse code multiple access (SCMA) with protograph-based low-density
parity-check (P-LDPC) codes over Rayleigh fading channels. To be specific, we first propose a two-
step design method consisting of both low-density factor graph (LDFG) and energy-based constellation
superposition (ECS) principles to construct a new type of non-uniform codebooks (CBs), which have
superior robustness against inter-user interference. We also develop a new segment-wise interleaved
transmission (SWIT) scheme, which features a systematic optimization among repetition coding,
resource mapping, and cross-slot data coupling, to further improve the performance of P-LDPC-coded
SCMA. Additionally, we conceive a decoding-threshold-guided multi-objective optimization (DT-MOO)
method to construct protograph-based enhanced multi-user codes (EMUCs), which exhibit excellent
error-rate performance under both turbo and non-turbo decoding compared to traditional single-user
and existing multi-user codes. Theoretical and simulated results validate the superiorities of
proposed non-uniform SCMA scheme with SWIT and EMUCs compared to state-of-the-art benchmarks. Owing
to the above advantages, the proposed designs are competent to provide massive connectivity and
energy-efficient transmission for simultaneous wireless information and power transfer (SWIPT)
applications in 6G networks.

### C279. Hybrid Bit and Semantic Communications for UAV-Enabled Wireless Power Transfer Networks: A Decision-Assisted Deep Reinforcement Learning Approach

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11554051
- Published: 2026-06-08

Abstract:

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

### C280. Sensing-Assisted SWIPT With Hybrid Learning for Low-Power Sensors on Aerial-to-Ground Mobile Platforms

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11554053
- Published: 2026-06-08

Abstract:

The sustainability of low-power mobile sensors is severely challenged by their limited battery
capacity, and while simultaneous wireless information and power transfer (SWIPT) is a promising
solution, its efficiency suffers dramatically under the uncertainty inherent to mobile three-
dimensional (3D) aerial-to-ground environments. This work addresses the critical need for robust and
efficient SWIPT under dynamic uncertainty by proposing a novel sensing-assisted SWIPT framework
based on a unique hybrid learning algorithm. Our approach first formulates a two-layer optimization
problem that rigorously couples a sensing layer, characterized by the Posterior Cramér-Rao Bound
(PCRB), with a SWIPT resource allocation layer. For the sensing layer, the core novelty is a
learning-based Kalman Filtering (KF) estimator that merges the interpretative stability of model-
based filtering with the adaptive power of neural networks to learn complex, nonlinear mobility
patterns. We then prove that minimizing the estimator’s unsupervised loss is mathematically
equivalent to minimizing the PCRB, ensuring convergence to optimal sensing without ground-truth
supervision. This high-fidelity state information drives a decision-making learning model that
adaptively optimizes beamforming, transmit power, and power splitting for the SWIPT resource
allocation layer, forming a closed-loop hybrid learning system that continuously reinforces sensing
and SWIPT performance. Extensive simulations demonstrate that our framework significantly
outperforms benchmark methods in sensing accuracy, communication rate, and energy harvesting,
validating its effectiveness in dynamic mobile environments.

### C281. Edge-Assisted Adaptive Hopping Communication for Green WPT-Enabled Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11554057
- Published: 2026-06-08

Abstract:

The vision of sustainable 6G connectivity infrastructure, from space to ground, critically relies on
green communication protocols that can efficiently operate within the constraints of wireless power
transfer (WPT). Backscatter communication emerges as a cornerstone for such protocols, yet its
potential is hindered by the inability to adapt to the dynamic spectrum and energy conditions
inherent to WPT-powered networks. This paper presents ChannelDance, an edge-assisted adaptive
hopping system for Bluetooth Low Energy (BLE) backscatter, architected specifically for green and
sustainable connectivity in WPT-enabled environments. By leveraging real-time excitation channel
intelligence from a low-latency edge server, ChannelDance dynamically configures the tag modulation
clock, enabling robust and spectrally agile frequency hopping. This agility is paramount for
maintaining reliable communication links amidst the interference and intermittent energy supply
characteristic of integrated WPT systems. Our prototype demonstrates a median hopping success rate
of 93% across 40 channels, a $3.5\times $ goodput gain with channel optimization, and the ability to
establish connections with commodity BLE devices under hopping conditions. ChannelDance thus
establishes a foundational green communication primitive for future sustainable 6G networks, where
seamless coexistence with energy transfer signals is not a feature but a fundamental requirement.

### C282. Toward Secure and Reliable SAGIN: Learning-Driven Multi-Dimensional Resource Scheduling for Multi-RIS-Assisted OTFS Transmission

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552610
- Published: 2026-06-05

Abstract:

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

### C283. Mastering Beam Alignment for Satellite WPT: A Predictive ISAC Framework for Sustainable 6G Connectivity

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552608
- Published: 2026-06-05

Abstract:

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

### C284. Energy-Efficient UAV-RIS-Assisted SWIPT in Integrated Ground–Aerial–Space Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552628
- Published: 2026-06-05

Abstract:

Reconfigurable intelligent surface (RIS) has emerged as a promising technology to enhance both
achievable rate and energy efficiency in next-generation wireless networks. This article
investigates a novel energy-efficient UAV-RIS-assisted architecture for simultaneous wireless
information and power transfer (SWIPT) in integrated ground–aerial–space networks, where a satellite
cooperates with multiple UAV-RISs to provide downlink wireless energy transfer (WET) and support
uplink wireless information transmission (WIT) for energy-constrained IoT devices in remote
environments. We formulate an alternating iterative joint optimization problem (AIJOP) that aims to
maximize the system sum achievable rate while ensuring causality of device energy via jointly
optimizing UAV-RIS trajectories, RIS phase shift matrices, and satellite power allocation and time
allocation between WET and WIT. The problem is highly non-convex due to the strong coupling among
variables. To address this challenge, we propose a trajectory–phase–power–time alternating
optimization algorithm (TPPTAOA), which decomposes the original problem into four tractable
subproblems and solves them iteratively. Specifically, the UAV-RIS trajectories is first optimized
via using a device scheduling and TSP-based path planning approach to solve the first subproblem,
followed by the proposition of a two-stage heuristic phase optimization algorithm under fixed
parameters to solve the second subproblem. Subsequently, the satellite power allocation is solved
using a Lagrangian dual method, while the time allocation is optimized through a two-stage strategy
combining grid-based coarse search with gradient-based refinement. Simulation results under various
system settings verify the fast convergence, robustness, and superior performance of the proposed
TPPTAOA, showing significant improvements in both energy efficiency and uplink achievable rate
compared with benchmark schemes.

### C285. Joint Beamforming and Position Optimization for IRS-Aided SWIPT With Movable Antennas

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552464
- Published: 2026-06-05

Abstract:

Simultaneous wireless information and power transfer (SWIPT) has been envisioned as a promising
technology to support ubiquitous connectivity and reliable sustainability in Internet-of-Things
(IoT) networks, which, however, generally suffers from severe attenuation caused by long distance
propagation, leading to inefficient wireless power transfer (WPT) for energy harvesting receivers
(EHRs). This paper proposes to introduce emerging intelligent reflecting surface (IRS) and movable
antenna (MA) technologies into SWIPT systems aiming at enhancing information transmission for
information decoding receivers (IDRs) and improving receive power of EHRs. We consider to maximize
the weighted sum-rate of IDRs via jointly optimizing the active and passive beamforming at the base
station (BS) and IRS, respectively, together with the positions of MAs, while guaranteeing the
individual requirement of each EHR. To tackle this challenging task due to the non-convexity of
associated optimization, we develop an efficient algorithm combining weighted minimal mean square
error (WMMSE), block coordinate descent (BCD), majorization-minimization (MM), and penalty duality
decomposition (PDD) frameworks. Besides, we present a feasibility characterization method to examine
the achievability of EHRs’ requirements. Simulation results demonstrate the significant benefits of
our proposed solutions. Particularly, the optimized IRS configuration may exhibit higher performance
gain than MA counterpart under our considered scenario.

### C286. Quantum Machine Learning for Wireless-Powered UAV Positioning in 6G Digital Twin SAGIN With Cooperative Nano-Satellite Constellations

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552462
- Published: 2026-06-05

Abstract:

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

### C287. Asynchronous Concurrent Wireless Power Transfer in Sustainable 6G Networks: A Systematic Analysis

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11552622
- Published: 2026-06-05

Abstract:

6G networks require a sustainable and dependable power supply to ubiquitous space–air–ground
connectivity infrastructures. Wireless power transfer (WPT) offers a promising path to sustainable
energy delivery; however, concurrent transmitters can experience destructive interference when
operating asynchronously. Most existing studies focus on centralized or synchronized WPT systems,
leaving the asynchronous regime largely unexplored. In contrast to 5G’s tightly coordinated and
slowly varying links, 6G WPT must function under non-stationary mobility, higher carrier
frequencies, and dense power transmitter deployments. To bridge this gap, we translate key 6G
stressors into design laws and probability guarantees. Specifically, we present a new systematic
framework for asynchronous concurrent WPT, featuring a unified kernel that captures frequency,
timing, and phase dispersions as a single retention term across instantaneous, short-time, and long-
time scales. Further, we provide closed-form ppm/time budgets for a target retention, a retention
cumulative distribution function that tightens as $O(N^{-2})$ , and a Doppler time-to-null scheduler
coupled to the harvester. Finally, we perform deterministic and Monte Carlo analyses, together with
experimental studies.

### C288. Enhanced Dual-Phase Continuous-Phase Modulation Spread-Spectrum Communication Method for LEO Constellations

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552758
- Published: 2026-06-05

Abstract:

The channel nonlinearity and high-speed mobility in low-earth orbit (LEO) constellation
communication are key bottlenecks that constrain the performance of waveform transmission. To
address these challenges, we propose a universal continuous phase modulation (CPM) spread-spectrum
communication method with high spectral efficiency, and a Doppler-insensitive signal detection
mechanism. First, an enhanced dual-phase CPM spread-spectrum (DP-CPM-SS) waveform is investigated.
By analyzing the principles and power spectrum characteristics of DP-CPM-SS, we correct the
modulation index and design the optimal Wiener filtering reception for CPM, improving the spectral
efficiency and noise resilience. Subsequently, a CPM noncoherent detection integrating frequency
estimation and phase pre-compensation is developed. The performance lower bound of the partial
matched filter-fast Fourier transform (PMF-FFT) frequency estimation algorithm is derived, revealing
the relationship among the length and number of partial matched filters, the normalized frequency
offset and the mean square error (MSE) of frequency estimation. Additionally, error probability
performance and frequency offset adaptation range are analyzed. Numerical results show that the
proposed method exhibits superior and stable performance under severe Doppler effects, which is a
promising scheme for LEO constellation communication.

### C289. Multi-Dimensional Resource-Based Hybrid QoS Massive Grant-Free Random Access

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552856
- Published: 2026-06-05

Abstract:

Future wireless communications require higher reliability, lower latency, and greater connectivity.
In this paper, we mainly investigate a multi-dimensional resource-based hybrid quality of service
(QoS) massive grant-free random access (GFRA) in the massive MIMO system. First, inspired by the
advanced access protocol, we develop an extended multi-dimensional resource-based hybrid QoS massive
GFRA scheme to address the differentiated requirements of various services, which not only meets the
stringent reliability and low latency demands of URLLC users, but also supports the massive
concurrent connectivity of mMTC users. Then, based on the extended multi-dimensional resource access
scheme, we analyze the access failure probability of URLLC users by comprehensively considering the
pilot collision and decoding error in the finite blocklength regime. To achieve massive concurrent
connectivity and reliable access for mMTC users, we further propose a multi-slot replica access
scheme that leverages time diversity, and investigate the access failure probability of mMTC users
by considering the pilot collision and outage probability across multiple slots. Furthermore, by
integrating GFRA mechanism and multi-slot replica access scheme, we model the massive access of mMTC
users as a Markov state transition process and analyze the access latency of mMTC users from a
frame-level perspective. Finally, the effectiveness of the proposed scheme is demonstrated through
simulations. The proposed scheme not only meets the differentiated requirements of URLLC and mMTC
users, but also further reduces latency of mMTC users compared with repetition transmission.

### C290. Multi-Objective Evolutionary Policy Learning Aided Resource Management for SCMA LEO Transmission

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552766
- Published: 2026-06-05

Abstract:

We investigate the resource management in a sparse code multiple access (SCMA) enabled downlink LEO
satellite communication system with multi-beam capability. It considers the joint optimization of
beamwidth, subcarrier, and SCMA codebook of the system aiming to minimize the average transmission
delay while maximizing the coverage probability under dynamic user distributions. To tackle the
exponentially large discrete action space, we propose a MAP-Elites enhanced Multi-Objective
Reinforcement Learning (ME-MORL) framework that combines discrete-action Proximal Policy
Optimization (PPO) with an evolutionary archive to maintain diverse resource allocation policies
while avoiding premature convergence. Extensive experiments demonstrate that in unseen scenarios, it
attains the target coverage with only 50 % of the training iterations required by competing
approaches while maintaining a 24 % lower transmission delay, demonstrating superior sample
efficiency and cross-scenario generalization.

### C291. Coordinated Beamforming for Networked Integrated Communication and Multi-TMT Localization

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552735
- Published: 2026-06-05

Abstract:

Networked integrated sensing and communication (ISAC) has emerged as a pivotal paradigm for next-
generation wireless networks, where dedicated target monitoring terminals (TMTs) can be extensively
leveraged for their low-cost flexible deployment and capability to facilitate bistatic and
multistatic sensing. Nevertheless, the coordinated beamforming design for networked ISAC tailored
for time-of-arrival (ToA)-based multi-TMT localization remains largely unexplored. To address this
gap, we present a comprehensive study in this paper. Specifically, we first establish signal models
for both communication and localization, and, for the first time, derive a closed-form Cramér-Rao
lower bound (CRLB) to quantify the localization performance. Leveraging this CRLB, we formulate two
optimization problems focusing on sensing-centric and communication-centric criteria, respectively,
to thoroughly investigate the fundamental communication-localization trade-offs. For the sensing-
centric problem, we develop a globally optimal algorithm based on semidefinite relaxation (SDR),
applicable to scenarios where the number of BS antennas exceeds the total number of communication
users. In parallel, for the communication-centric problem, we design a globally optimal algorithm
for the single-BS case utilizing bisection search. To address the general cases of both problems, we
propose a unified and efficient successive convex approximation (SCA)-based algorithm, which is
further extended to multi-target scenarios. Finally, simulation results demonstrate the
effectiveness of our proposed algorithms, reveal the intrinsic trade-offs between communication and
localization, and further show that deploying more TMTs is more beneficial than deploying more BSs
in networked ISAC systems.

### C292. AFDM Transceiver Optimization for PAPR Reduction

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552745
- Published: 2026-06-05

Abstract:

In affine frequency division multiplexing (AFDM) systems, the severe peak-to-average power ratio
(PAPR) signals exist in the time domain due to the coherent superposition of numerous modulated
symbols. Eventually, high PAPR signals require sophisticated and expensive power amplifiers with a
very large linear range. To this end, a neural network (NN) aided intelligent transceiver
optimization framework is proposed for suppressing PAPR based on the spreading AFDM structure.
Specifically, the transceiver jointly optimizes the constellation geometry and associated bit
labeling, the precoding NN, as well as the NN based detector. Moreover, the precoding NN is learned
from a precoding approach which minimizes the variance of the instantaneous power of output signals
at the transmitter. The joint optimization framework aims to achieve maximum PAPR reduction under
the constraints of unit energy and spectral emission mask. Besides, to mitigate the potential inter-
carrier interference during the offline training, a long short term memory based detector is
designed within the optimization framework. Simulation results demonstrate that the conceived NN
based optimization method achieves a significant enhancement on PAPR reduction compared with
conventional approaches, while slightly improving the bit error ratio performance.

### C293. Reliable LLM-Based Edge-Cloud-Expert Cascades for Telecom Knowledge Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552404
- Published: 2026-06-05

Abstract:

Large language models (LLMs) are emerging as key enablers of automation in domains such as
telecommunications, assisting with tasks including troubleshooting, standards interpretation, and
network optimization. However, their deployment in practice must balance inference cost, latency,
and reliability. In this work, we study an edge-cloud-expert cascaded LLM-based knowledge system
that supports decision-making through a question-and-answer pipeline. In it, an efficient edge model
handles routine queries, a more capable cloud model addresses complex cases, and human experts are
involved only when necessary. We define a misalignment-cost constrained optimization problem, aiming
to minimize average processing cost, while guaranteeing alignment of automated answers with expert
judgments. We propose a statistically rigorous threshold selection method based on multiple
hypothesis testing (MHT) for a query processing mechanism based on knowledge and confidence tests.
The approach provides finite-sample guarantees on misalignment risk. Experiments on the TeleQnA
dataset–a telecom-specific benchmark–demonstrate that the proposed method achieves superior cost-
efficiency compared to conventional cascaded baselines, while ensuring reliability at prescribed
confidence levels.

### C294. Generative AI-Enabled Cooperative Jamming for Secure Semantic Communication

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552392
- Published: 2026-06-05

Abstract:

Semantic communication (SemCom) has recently emerged as a promising approach to enhance
communication efficiency by transmitting only important semantic information. In eavesdropping
environments, the semantic information may be overheard by the eavesdropper even under poor channel
conditions with a powerful semantic decoder. Some advanced secure communication deployments such as
autoencoder-enhanced SemCom (AE-SemCom) and generative model-enhanced SemCom (GEN-SemCom) have been
introduced to efficiently transmit the semantic information. However, these secure solutions require
retraining the semantic encoder and decoder, which limits the flexibility and practical deployment.
To address this issue, we propose a secure SemCom framework for AE-SemCom and GEN-SemCom without
altering the parameters of the semantic encoder and decoder. Specifically, we propose to deploy a
cooperative jammer to transmit optimized jamming signal to deteriorate the decoding ability of
eavesdropper, while a residual refinement module (RRM) is used at the legitimate receiver to
mitigate the impact of these jamming signal. Moreover, to achieve an efficient trade-off between
transmission security and reliability, we then introduce a cooperative training strategy by
formulating this optimization problem as a two-player game between the jammer and Bob. Finally, we
conduct extensive simulations to evaluate the effectiveness of the proposed framework across face
recognition dataset. In particular, with a jamming power of 0.3, the eavesdropper experiences up to
a 12dB reduction in the peak signal-to-noise ratio (PSNR) of reconstructed images compared to the
baselines without the proposed security framework while maintaining high-quality image
reconstruction for legitimate users.

### C295. Evolutionary-Enhanced Ensemble Neural Networks for Maritime Wireless Channel Prediction

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11552743
- Published: 2026-06-05

Abstract:

The maritime environment is uniquely challenged by sparse scattering, sea wave movement, and ducting
effects, which significantly impede communication efficiency. Anticipating channel dynamics
proactively presents a solution to these challenges. Therefore, this paper investigates the problem
of predicting wireless channel path loss in the complex maritime environment. First, a holistic
framework that accounts for the synergistic effects of meteorological and radio frequency factors on
maritime channels is introduced. Then, an evolutionary-enhanced ensemble neural networks approach is
developed that dynamically tailors neural network-based models for the accurate prediction of the
maritime channel’s path loss. Numerical results demonstrate that the proposed method outperforms
existing state-of-the-art techniques in both prediction accuracy and reliability.

### C296. Topology-Aware Integrated Communication, Sensing, and Power Transfer for Multi-User SAGIN

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11551576
- Published: 2026-06-04

Abstract:

In sixth-generation and beyond, space-air-ground integrated networks (SAGINs) extend network
connectivity to space, thereby enabling broader service coverage. This paper proposes a topology-
aware SAGIN framework to address the integrated sensing, communication, and wireless power transfer
(ISCPT) problem, leveraging the distinctive visibility of satellite-terrestrial and satellite-
satellite users as well as their constructing in-between channel strengths. By modeling the topology
of the SAGIN as a bipartite graph, we formulate the ISCPT problem as a multi-objective joint
optimization problem with specified topological structures to reflect connection relationships of
satellite-terrestrial and satellite-satellite users. The ISCPT problem is then reformulated and
carefully decomposed as several mixed-integer linear programs (MILPs) by leveraging the network
topology to individually optimize sensing, communication, and power transfer. To reduce the
computational complexity of the proposed method, a greedy algorithm deal with generalized multi-
assignment problem (GMAP) is developed. Simulation results demonstrate superior performance in
communication and sensing, with a tolerable trade-off in wireless power transfer.

### C297. Electromagnetic-Consistent Codebook Design for Emerging 3-D Arrays

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11551546
- Published: 2026-06-04

Abstract:

The communication performance of traditional two-dimensional (2D) antenna arrays is approaching its
theoretical limit under constraints of physical size and hardware costs, thus failing to meet the
escalating demands of wireless communications. While double-layer three-dimensional (3D) antenna
arrays presents a breakthrough for overcoming this bottleneck by exploiting the additional degrees
of freedom, its implementation is hindered by several challenges, notably the issues of codebook
design. In this paper, we propose a novel codebook scheme tailored for 3D antenna array structures.
Specifically, an angle-distance-aware codebook for 3D antenna arrays is designed to cater to both
near-field and far-field scenarios by minimizing inter-beam interference, with proven asymptotic
orthogonality. Furthermore, evanescent codewords for both regions are effectively eliminated to
improve codebook construction efficiency. Simulation results illustrate the superior performance of
the proposed codebook over 2D baselines, with a 29% and 12% narrower angular and distance beamwidth
of $h\!\!=\!\!\lambda $ , and a 27% gain in spectral efficiency of $h\!=\!0.5\lambda $ , owing to
the vertical dimension. Moreover, practical mutual coupling that manifests as beam deviations and
broadening is analyzed to establish a basis for future work.

### C298. Distributionally Robust Physical-Layer Security for Satellite Communication via Aerial Reconfigurable Intelligent Surface

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11551549
- Published: 2026-06-04

Abstract:

Satellite communications are envisioned as a key enabler for ubiquitous coverage in future 6G
networks, yet the broadcast nature renders them vulnerable to eavesdropping, especially given the
long-distance transmissions and associated high uncertainties. In this paper, we propose the
physical layer security enhancement for multi-beam satellite communications with the assistance of
an aerial reconfigurable intelligent surface (ARIS). Considering the high dynamics and uncertainties
of channels, we characterize the channel distribution with moment-based ambiguity sets. Accordingly,
a distributionally robust secrecy rate optimization is formulated through joint design of transmit
and reflection beamforming. We then introduce a conditional value-at-risk-based reformulation to
convert the probabilistic constraints into deterministic forms. An alternating optimization
framework is subsequently employed to iteratively update the transmit and reflective beamforming
vectors until convergence. Simulation results demonstrate that the proposed distributionally robust
scheme significantly enhances secrecy performance, and maintains reliable performance across various
channel error distributions.

### C299. Joint Security–Energy–Latency Optimization for Code Offloading in LEO Satellite Networks With Mixed Security Requirements

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11551566
- Published: 2026-06-04

Abstract:

Satellite edge computing has emerged as a promising paradigm to support global-scale low-latency
services by enabling remote code execution in orbit. However, unlike terrestrial networks, satellite
communication is fundamentally vulnerable to eavesdropping due to its wide broadcast range, high
accessibility, and long-distance propagation, which is further exacerbated by the high altitudes
allowing a vast set of potential eavesdropper positions. Despite these unique risks, most prior
works have either ignored security or treated it as a uniform concern across services. In this
paper, we take an initial step toward secure satellite edge computing by explicitly modeling and
optimizing for security heterogeneity, i.e., diverse security demands across different services and
dynamic jamming strategies. We formulate a novel optimization problem that jointly minimizes average
information leakage for security-sensitive services and overall energy consumption while meeting
latency constraints. To solve it, we propose a stochastic optimization-based algorithm, namely SOS,
which dynamically controls code offloading, resource allocation, and jamming strategy with respect
to service-specific security requirements. Extensive simulations show that SOS outperforms existing
schemes by achieving up to a 92% reduction in average information leakage with only an 18% increase
in energy consumption at the same latency compared to an existing algorithm. Moreover, SOS maintains
high jamming efficiency and leakage robustness under both colluding and non-colluding attacks. Our
findings highlight a fundamental yet overlooked security-energy-latency trade-off and position SOS
as a pioneering step toward security-aware satellite edge computing.

### C300. Communication-Efficient Hybrid Language Model via Uncertainty-Aware Opportunistic and Compressed Transmission

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11551572
- Published: 2026-06-04

Abstract:

To support emerging language-based applications using dispersed and heterogeneous computing
resources, the hybrid language model (HLM) offers a promising architecture, where an on-device small
language model (SLM) generates draft tokens that are validated and corrected by a remote large
language model (LLM). However, the original HLM suffers from substantial communication overhead, as
the LLM requires the SLM to upload the full vocabulary distribution for each token. Moreover, both
communication and computation resources are wasted when the LLM validates tokens that are highly
likely to be accepted. To overcome these limitations, we propose communication-efficient and
uncertainty-aware HLM (CU-HLM). In CU-HLM, the SLM transmits truncated vocabulary distributions only
when its output uncertainty is high. We validate the feasibility of this opportunistic transmission
by discovering a strong correlation between SLM’s uncertainty and LLM’s rejection probability.
Furthermore, we theoretically derive optimal uncertainty thresholds and optimal vocabulary
truncation strategies. Simulation results show that, compared to standard HLM, CU-HLM achieves up to
206 $\times $ higher token throughput by skipping 74.8% transmissions with 97.4% vocabulary
compression, while maintaining 97.4% accuracy.

### C301. Cover 2

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550435
- Published: 2026-06-03

Abstract:

null

### C302. ComSoc Publications

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550459
- Published: 2026-06-03

Abstract:

IEEE Communications Society publications are among the brightest pillars of the Society, playing a
vital role in the rapidly evolving fields of communications and networking while delivering
exceptional value and service to our members worldwide. In this month's column in IEEE
Communications Magazine, I am pleased to introduce Prof Nei Kato, ComSoc Vice President Publication.
Prof. Nei Kato is a Distinguished Professor with Graduate School of Information Sciences, Tohoku
University, Japan. He served as the Dean of Graduate School of Information Sciences. He served as
the Editor-in-Chief of IEEE Internet of Things Journal, IEEE Transactions on Vehicular Technology,
and IEEE Network Magazine, the Vice President for Member and Global Activities, the Chair of
Satellite and Space Communications Technical Committee and Internet of Things, Ad Hoc and Sensor
Networks Technical Committee, IEEE Communications Society. He received The Stuart F. Meyer Memorial
Award and Outstanding Service Award from IEEE Vehicular Technology Society, the Best Paper Award of
IEEE Transactions on Computers, the Prize for Science and Technology from the Minister of Education,
Culture, Sports, Science and Technology, Japan. He is a Clarivate Analytics Highly Cited Researcher,
a Fellow of the Engineering Academy of Japan, a Fellow of IEEE, and a Fellow of IEICE.

### C303. TechRxiv

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550455
- Published: 2026-06-03

Abstract:

null

### C304. Front cover

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550429
- Published: 2026-06-03

Abstract:

null

### C305. Table of Contents

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550742
- Published: 2026-06-03

Abstract:

null

### C306. Remcom

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550738
- Published: 2026-06-03

Abstract:

null

### C307. ComSoc Open Journal

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550741
- Published: 2026-06-03

Abstract:

null

### C308. From Vision to Design Targets: Technical Performance Requirements for IMT-2030

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550739
- Published: 2026-06-03

Abstract:

In 2023, the International Telecommunication Union Radio-communication Sector (ITU-R) established
the IMT-2030 framework, defining six usage scenarios and fifteen capabilities as the global vision
for the sixth-generation (6G) mobile systems. Building on IMT-2020 and its three usage scenarios,
IMT-2030 evolves enhanced Mobile Broadband (eMBB), Ultra-Reliable and Low-Latency Communication
(URLLC), and massive Machine Type Communication (mMTC) into Immersive Communication (IC), Hyper-
Reliable and Low-Latency Communication (HRLLC), and Massive Communication (MC). In addition,
IMT-2030 introduces three new usage scenarios: Ubiquitous Connectivity (UC), Artificial Intelligence
and Communication (AIAC), and Integrated Sensing and Communication (ISAC) [1], [2].

### C309. Tools of the Modern Historian

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550740
- Published: 2026-06-03

Abstract:

Astronaut Gus Grissom once defended the effort devoted to the U.S. manned lunar landing program,
which at its peak employed over 400,000 workers across the nation and comprised over 4% of the U.S.
federal budget, by noting that, “In the final analysis, only man can fully evaluate the Moon in
terms understandable to other men” [1]. It is telling that Grissom felt that the best justification
for Apollo was not the new technical capabilities being developed nor the spinoffs that would
result, but how Apollo would contribute to the human experience.

### C310. A Look Back

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550743
- Published: 2026-06-03

Abstract:

null

### C311. 2026 Conference Calendar

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550453
- Published: 2026-06-03

Abstract:

null

### C312. Global Communications Newsletter

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550454
- Published: 2026-06-03

Abstract:

During the 2024–2025 biennium, several activities of the Distinguished Lecturer Program were
organized by different ComSoc chapters in Latin America. The main goal of the Distinguished Lecturer
Program is to offer the benefits of world-class lectures to IEEE members around the globe.
Particularly in Latin America, due to limited access to in-person high-level presentations and
courses, as well as the high costs of traveling to and attending major international conferences
outside the region, the Distinguished Lecturer Program is a vital initiative for attracting new
student and professional members to ComSoc. It also serves as a strong retention tool by
highlighting the technical and professional value of being an IEEE ComSoc member.

### C313. Series Editorial: Mobile Communications and Networks

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550434
- Published: 2026-06-03

Abstract:

This issue of the Mobile Communications and Network Series presents a total of eleven articles,
covering a variety of topics, including intelligent metasurfaces, space-based data centers, location
security in wireless communications, integrated on-board core networks, a first measurement study of
the recently deployed Direct Satellite-to-Device (DS2D) communications, collaborative Multi-Band
Multi-Orbit (MBMO) satellite systems, extreme multiple input multiple output (X-MIMO) technology for
6G, distributed coordination among heterogeneous non-terrestrial network (NTN), fully passive smart
electromagnetic skin (SES) for millimeter-wave (mmWave), deep mutual learning (DML) for wireless,
and intelligent and efficient unmanned aerial vehicle (UAV) delivery.

### C314. IEEE ComSoc Publications

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550432
- Published: 2026-06-03

Abstract:

null

### C315. ComSoc Education

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550433
- Published: 2026-06-03

Abstract:

null

### C316. IEEE Access

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550430
- Published: 2026-06-03

Abstract:

null

### C317. ComSoc CTN

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550431
- Published: 2026-06-03

Abstract:

null

### C318. Advertisers Index

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550458
- Published: 2026-06-03

Abstract:

null

### C319. Cover 3

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550737
- Published: 2026-06-03

Abstract:

null

### C320. Cover 4

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11550736
- Published: 2026-06-03

Abstract:

null

### C321. On a Secure Wireless Power Transfer Strategy Based on Space Solar Power Satellites and IRS for Mars Rovers

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11546689
- Published: 2026-06-02

Abstract:

Mars exploration holds the potential to uncover the origin of life, which requires a reliable and
sustainable electrical power supply to support long-duration missions. Wireless Power Transfer (WPT)
based on Space Solar Power Satellites (SSPSs) has emerged as a promising option due to its
continuous $24 \times 7$ availability and renewable nature. In particular, Laser-based WPT (LWPT) is
especially suitable for space energy transmission due to its narrow beam width and high directivity.
However, the extremely long propagation distance, high dynamics, and harsh conditions such as
atmospheric attenuation, dust storms, and plasma effects degrade the transmission efficiency. To
improve the robustness of energy delivery under such uncertain conditions, we incorporate
Intelligent Reflecting Surfaces (IRS) to reconfigure the wireless propagation environment.
Specifically, IRSs are exploited to provide alternative reflective transmission paths and enable
adaptive wavefront control at the Mars rover, thereby enhancing the reliability and efficiency of
power transfer when the direct link is partially blocked or severely attenuated. Additionally, we
consider the presence of a malicious rover attempting to steal energy or disrupt legitimate
charging. To ensure secure charging, we propose an IRS-assisted Challenge-Response Physical-Layer
Authentication (CR-PLA) scheme. The False Alarm (FA) and Miss Detection (MD) probabilities are
adopted as key performance metrics to quantify the authentication reliability. Finally, we formulate
an optimization problem to maximize the harvested energy at the legitimate rover by jointly
optimizing satellite selection, active transmit beamforming, and the passive IRS reflection, subject
to the FA and MD probabilities. To address this intractable non-convex problem, we propose an
Alternating Optimization (AO) algorithm to solve it iteratively. Numerical results demonstrate that,
compared with benchmark methods such as Successive Convex Approximation (SCA) and greedy approach,
the proposed method significantly enhances the harvested energy while effectively reducing MD
probability.

### C322. Design and Implementation of Photovoltaic Array for Integration of Visible Light Communication and Wireless Power Transfer Systems

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11547168
- Published: 2026-06-02

Abstract:

The integration of visible light communication (VLC) and wireless power transfer (WPT) offers a
sustainable platform for powering Internet of Things (IoT) devices while enabling simultaneous data
transmission. However, conventional receivers based on a single photovoltaic (PV) cell are
constrained by the inherent trade-off between bandwidth and output power. To overcome this
limitation, this paper proposes a PV array-based solution and designs its circuit topology,
achieving both high output power and extended bandwidth. An equivalent circuit model of the PV array
is established to facilitate theoretical analysis, and the transfer function is derived to evaluate
system performance. Furthermore, the influences of different array configurations and peripheral
circuits are investigated, leading to the adoption of an optimized bridged-T-coil structure.
Numerical simulations and comparative experiments on 4-cell array configuration demonstrate that the
proposed bridged-T-coil topology achieves a $3.13\times $ bandwidth enhancement and nearly
quadrupled output power compared to a single PV cell. Furthermore, when evaluated against the
average bandwidth-power product (BW $\times P_{\max }$ ) of the five other internally developed
array architectures for a fair comparison, the bridged-T-coil array yields a value of 93.81,
exceeding their mean performance by approximately 20.7% on average. To the best of our knowledge,
this work presents the first systematic design and investigation into the circuit topology and
performance of a PV array receiver for VLC-WPT systems, and provides a practical receiver solution
for low-power IoT nodes requiring integrated energy and communication capabilities.

### C323. Self-Aligning Resonant Beam for Simultaneous Wireless Power Transfer and Duplex Communication

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11547165
- Published: 2026-06-02

Abstract:

Sustainable energy supply and high-speed communications are two significant needs for the upcoming
6G applications. This paper introduces a self-aligning resonant beam system for simultaneous light
information and power transfer (SLIPT), employing a novel coupled spatially distributed resonator
(CSDR). The system utilizes a resonant beam for efficient power delivery and a second-harmonic beam
for concurrent data transmission, inherently minimizing echo interference and enabling bidirectional
communication. Through comprehensive analyses, we investigate the CSDR’s stable region, beam
evolution, and power characteristics in relation to working distance and device parameters.
Numerical simulations validate the CSDR-SLIPT system’s feasibility by identifying a stable beam
waist location for achieving accurate mode-match coupling between two spatially distributed resonant
cavities and demonstrating its operational range and efficient power delivery across varying
distances. The research reveals the system’s benefits in terms of both safety and energy
transmission efficiency. We also demonstrate the trade-off among the reflectivities of the cavity
mirrors in the CSDR. Besides, an experiment was conducted to verify the feasibility of self-aligning
beam generation and safety under the designed structure. These findings offer valuable design
insights for resonant beam systems, advancing SLIPT with significant potential for remote device
connectivity.

### C324. Joint Trajectory–Energy Design for Integrated Satellite–Terrestrial Networks With Hybrid Light/RF Energy Harvesting

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11546692
- Published: 2026-06-02

Abstract:

Integrated satellite–terrestrial networks (ISTNs) are envisioned as a key component of 6G to support
global connectivity for massive Internet of Things (IoT) devices. However, while terminals operate
under strict energy and computational constraints and face additional challenges from satellite
dynamics, current designs rarely integrate orbital information with device energy states in a
unified system design, leaving significant room for improvement. Motivated by this, we propose a
joint trajectory- and energy-aware framework for ISTNs operating in dynamic environments, supported
by a low-complexity algorithm tailored for energy-constrained IoT devices. Specifically, we first
develop a system model centered on a day–night separated hybrid energy-harvesting (DNEH) mechanism,
where each device harvests light energy during the daytime and radio frequency (RF) energy from the
gateway (GW) at night. Meanwhile, the GW broadcasts simplified orbital information to assist device
operations, thereby forming an integrated communication–energy transfer framework that enhances
system sustainability. Analytical characterizations are subsequently derived for the joint coverage
probability, and simulations capture orbital dynamics such as the real-time distance variations.
Building on the semi-analytical model, the proposed drift-regularized per-frame (DRPF) algorithm
determines transmission opportunities that optimize the average Age of Information (AoI) by
capturing the coupling between trajectory dynamics and energy availability. Numerical evaluations
confirm the theoretical advantages of the proposed framework, showing substantial performance gains
over the Immediate and Minimum Distance transmission baselines. Moreover, the optimized TD-SWIPT
configuration and transmission scheduling translate these findings into actionable design guidelines
for energy-constrained ISTNs.

### C325. From Active to Battery-Free: Rydberg Atomic Quantum Receivers for Self-Sustained SWIPT-MIMO Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11547166
- Published: 2026-06-02

Abstract:

In this paper, we propose a hybrid simultaneous wireless information and power transfer
(SWIPT)–enabled multiple-input multiple-output (MIMO) architecture, where the base station (BS) uses
a conventional radio-frequency (RF) transmitter for downlink transmission and a Rydberg atomic
quantum receiver (RAQR) for receiving uplink signals from Internet of Things (IoT) devices. To fully
exploit this integration, we jointly design the transmission scheme and the power-splitting strategy
to maximize the weighted sum rate, which leads to a non-convex problem. To address this challenge,
we first derive closed-form lower bounds on the uplink achievable rates for maximum ratio combining
(MRC) and zero-forcing (ZF), as well as on the downlink rate and harvested energy for maximum ratio
transmission (MRT) and ZF precoding. Building upon these bounds, we propose an iterative algorithm
relying on the best monomial approximation and geometric programming (GP) to solve the non-convex
problem. Finally, simulations validate the tightness of our derived lower bounds and demonstrate the
superiority of the proposed algorithm over benchmark schemes. Importantly, by integrating RAQR with
SWIPT-enabled MIMO, the BS can reliably detect weak uplink signals from IoT devices powered only by
harvested energy, enabling battery-free IoT networks.

### C326. Hyperbolic Geometry Routing for Simultaneous Information and Power Transfer in Large-Scale Satellite Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11546702
- Published: 2026-06-02

Abstract:

Large-scale satellite networks are evolving from communication-only infrastructures into space
networking platforms that jointly support information delivery and energy service. Compared with
conventional routing scenarios, SSIPT-enabled satellite networks exhibit not only massive node
populations, strong topology dynamics, and heterogeneous links, but also a coupled routing problem
involving residual node energy, link-level harvesting capability, and donor-side transmission
burden. Existing satellite routing methods remain largely communication-centric and cannot
simultaneously capture hierarchical dynamic topology and joint information–power service
requirements. To address this challenge, we propose Hyperbolic Incremental Temporal Embedding
Routing for Joint Information and Power Transfer (HITER-IP) for large-scale satellite networks. We
first construct a joint information–power temporal graph that explicitly models node energy states,
harvested-energy capability, and time-varying visibility windows. We then learn stable yet adaptive
node representations through Anchor–Neighbor Hyperbolic Embedding, QoS–Energy Neighbor Attention,
and gated temporal updates. On top of these embeddings, we further define a type-shared joint edge-
cost model and a topology-adaptive landmark search strategy to perform feasible-edge screening and
low-latency path selection. Finally, we train the full framework with a unified objective that
couples representation learning, edge-cost estimation, path-level consistency, energy sufficiency,
and charging fairness. Extensive simulations show that the proposed method improves routing
efficiency, robustness, and joint information–power service capability in large-scale dynamic
satellite scenarios.

### C327. Spatial–Temporal Fuzzy Logic-Driven Topological Decoupling Mechanism With Balanced Supply and Demand in Data and Energy for BSSN

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11546705
- Published: 2026-06-02

Abstract:

To meet the sustainable connectivity requirements of 6G terrestrial networks, energy self-
sufficiency and large-scale scalability have emerged as critical challenges. The Simultaneous
Wireless Information and Power Transfer (SWIPT) technology provides a promising technical route for
Battery-free SWIPT-enabled Sensor Networks (BSSN). However, due to the dynamic coupling and
uncertainty inherent in spatial-temporal data and energy flows, existing solutions struggle to
balance scalability and energy sustainability. To tackle this issue, this paper proposes a Spatial-
temporal Fuzzy logic-driven Topological Decoupling mechanism with Balanced Supply and Demand (SFTD-
BSD). A Multidimensional Spatial-Temporal Fuzzy prediction (MSTF-prediction) model combining
Analytic Hierarchy Process (AHP) and Sparse Bayesian Learning (SBL) is developed to predict data and
energy flows and capture spatial-temporal correlations. An Optimized Case-based Reasoning Inference
Rule Generation (OCR-IRG) method is designed to enable online learning and adaptive inference,
thereby smoothing and suppressing prediction errors. A lightweight fuzzy output scheme is further
proposed to achieve robust Main Node (MN) election, thereby realizing dynamic topology decoupling
and energy self-sustainability with low computational overhead. Extensive experiments demonstrate
that SFTD-BSD significantly outperforms LEACH, LEACH-R, HHCA, and GWOA-CH in energy sustainability
and scalability, validating its effectiveness for energy-harvesting BSSN and future 6G terrestrial
networks.

### C328. A Survey on Deep Multi-Task Learning in Connected Autonomous Vehicles

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11543243
- Published: 2026-06-01

Abstract:

Connected autonomous vehicles (CAVs) must simultaneously perform multiple tasks, such as perception,
prediction, planning, and control, to ensure safe and reliable navigation in complex environments.
Moreover, through vehicle-to-everything (V2X) communication, cooperative perception and driving
among CAVs can be enabled, thereby mitigating the limitations of individual vehicles, while it also
introduces stringent latency, reliability, and bandwidth constraints. Traditionally, tasks are
addressed using separate models, which leads to high deployment costs, increased computational
overhead, and challenges in achieving real-time performance. Multi-task learning (MTL) has recently
emerged as a promising solution that enables the joint learning of multiple tasks within a unified
model. This offers improved efficiency and resource utilization. To the best of our knowledge, this
survey is the first comprehensive review focusing on deep MTL in CAVs. We begin with an overview of
CAVs and MTL to provide foundational background. Then, we review MTL approaches across key
functional domains in CAVs, including perception, prediction, planning, control, as well as V2X
communications and radio resource management (RRM). For the first four domains, we categorize
existing works under ego vehicle-only (onboard-only) and V2X-enhanced cooperative (multi-agent)
paradigms. We further discuss V2X communications and RRM as communication-centric MTL problems.
Finally, we discuss the strengths and limitations of existing methods, identify key research gaps,
and provide future research directions aimed at advancing MTL methodologies for CAV systems.

### C329. Multiplane Sub-Nanosecond Timing via SyncE/PTP Enabling 12.5 Mqb/s Synchronous TDMA in Quantum Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11538137
- Published: 2026-05-28

Abstract:

Telecom standards efficiently enable time synchronization mechanisms in multi-node Quantum Networks
(QNs) by combining Synchronous Ethernet (SyncE) and Precision Time Protocol (PTP). The architecture
explored in this work utilizes SyncE to provide all connected nodes with a stable and precise
frequency reference, adjustable in the range from 1 Hz to 125 MHz, obtaining sub-nanosecond temporal
jitter in the real-time/quantum plane. This reference is complemented with PTP to provide a
distributed time reference for synchronization with a microsecond-level temporal allocation
capability. In particular, in the control plane, PTP enables time division multiple access (TDMA)
for sharing the quantum channel in multi-node quantum networks QNs. It is demonstrated that the
proposed architecture achieves nanosecond synchronous transfer in the real-time/quantum plane and
allocates microsecond time windows through the control plane. The theoretical model and experimental
results validate performing common quantum communications operations with 98% fidelity and $10^{-2}$
quantum bit error rate (QBER) at an emission rate of 12.5 Mqb/s. The results confirm that SyncE/PTP
synchronization is a viable and scalable solution for future multi-node QN infrastructures.

### C330. Distributed Quantum Learning Over Near-Term Devices: Convergence Analysis and Security Design

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11534950
- Published: 2026-05-25

Abstract:

Distributed quantum learning (DQL) has emerged as a promising paradigm to scale quantum-enhanced
machine learning by interconnecting multiple quantum devices. However, for efficient real-world
deployment, it is essential to characterize how DQL converges under practical scenarios while
simultaneously safeguarding multi-device quantum infrastructures from evolving security threats.
Addressing these aspects in an integrated manner is key to ensuring both performance and resilience
in large-scale DQL systems. Therefore, this paper presents a new DQL study where our innovation lies
in: 1) conducting a holistic convergence analysis for DQL under practical settings, i.e., partial
device participation, non-convex loss functions, and heterogeneous data distributions, 2) developing
a novel multi-layered post-quantum cryptographic architecture with a quantum neural network-powered
adaptive mechanism that monitors conditions, evaluates threats, and adjusts parameters across three
National Institute of Standards and Technology (NIST)-compliant levels. Our theoretical framework
and empirical validation reveal two key insights: 1) the derived convergence bound uncovers a
fundamental trade-off between convergence rate, measurement shots, and the size of the participating
device subset; and 2) findings from our evaluations on a physical testbed modeling quantum control
architectures expose the performance limitations of static post-quantum security, while confirming
that our adaptive framework effectively mitigates these overheads to preserve overall system
efficiency. Specifically, the hardware experiments demonstrate that our dynamic security mechanism
reduces total security execution time by approximately 49% relative to static high-security
baselines, while maintaining a threat detection accuracy of over 91%. Furthermore, extensive
simulations validate our theoretical analysis, showing strong agreement between predicted and
observed convergence trends. The coupling of these two stages ensures both theoretically grounded
performance optimization and adaptive threat resilience, enabling efficient, secure, and scalable
DQL deployment.

### C331. Quantum Partial Sorting for Signal Decoding in Wireless Communication Systems

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11534244
- Published: 2026-05-22

Abstract:

This work proposes a novel quantum-assisted partial sorting algorithm, called multi-minima
Dürr–Høyer (MMDH), designed to reduce query complexity in scenarios where only a small subset of
elements must be sorted. Empirical results show that MMDH significantly outperforms classical
algorithms in these settings, achieving over an order of magnitude reduction in query complexity.
The algorithm is applied to signal detection in multiple-input multiple-output systems and is
particularly effective when integrated into a newly introduced variable-complexity sphere decoder,
called progressive tree expansion (PTE), which inherently benefits from partial sorting. Compared to
fixed-complexity sphere decoders (FCSDs), the PTE algorithm substantially reduces the computational
complexity, especially at high signal-to-noise ratios (SNRs). When augmented with MMDH, the quantum-
assisted PTE decoder achieves near maximum-likelihood error performance while mitigating the query
overhead commonly associated with tree-based decoders. In contrast, conventional FCSDs benefit less
from MMDH, as they require selection of multiple minima rather than partial ordering, a task where
classical methods such as heap-based selection remain competitive. Although MMDH introduces a small
failure probability, the resulting error floor stays below practical thresholds in high-SNR regimes.

### C332. Social Utility Maximization via Entanglement Connection Provisioning in Quantum Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11527220
- Published: 2026-05-20

Abstract:

From the perspective of user experience, when optimizing resource provisioning in networks, we have
to maximize social utility, which is an abstraction of what users can obtain from the service
provided by a network. In quantum networks, unlike their counterparts, circuit-switched classical
networks, (i) the utility obtained by a demand is not always concave for the number of Entanglement
Connections (ECs) we provision to it; and (ii) each demand requires a different amount of quantum
resources over each link along the path to establish an EC. As a result, the Social Utility
Maximization (SUM) problem is more challenging than in classic circuit-switched networks. In this
paper, we propose an approach also called SUM to maximize social utility in quantum networks by
provisioning an appropriate number of ECs (and corresponding resources) to demands. We first
formulate the SUM problem and analyze it based on Lagrangian relaxation and duality techniques.
Accordingly, we derive the optimal EC provisioning scheme for a given Lagrangian multiplier,
depending on whether the utility function of each demand is convex, concave, or sigmoid-like. After
that, a primal-dual iteration algorithm is proposed to determine the optimal EC provisioning scheme
to maximize social utility. We conduct extensive simulations to demonstrate that SUM outperforms the
state-of-the-art approach to maximizing quantum network throughput, i.e., EFiRAP, by up to 58.4%.

### C333. Nano-Bio Systems for Intra-Body Sensing, Actuation, and Communication in the Terahertz Band and Beyond

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11523475
- Published: 2026-05-19

Abstract:

The terahertz (THz) band and the optical frequency window are emerging as powerful enablers of next
generation biomedical technologies, supporting high resolution sensing of biological processes,
targeted intra-body actuation, and intra-body communication for coordinated functional operation.
Although each modality has demonstrated significant promise individually, research efforts have
largely progressed in isolation, limiting the exploration of their potential for integrated
deployment. This comprehensive survey bridges these domains by presenting a unified analysis of THz
and optical modalities for intra-body sensing, actuation, and communication. Building on this
foundation, we articulate a vision for intra-body systems in which multiple functions are seamlessly
coordinated at cellular and subcellular scales. Applications such as continuous health monitoring
and closed loop therapeutic interventions illustrate the transformative potential of these
integrated approaches. We outline a three-stage roadmap covering foundational modeling, in-vitro
integration, and in-vivo translation, identifying critical open challenges including compact source
generation, power delivery, biosensing miniaturization, and biocompatibility.

### C334. Performance Limits of Fault-Tolerant Quantum Error Correction Schemes

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11520831
- Published: 2026-05-15

Abstract:

Quantum error correction (QEC) is essential for realizing scalable quantum computation. However,
when evaluating its benefits, most analyses assume idealized components, overlooking the
imperfections inherent in realistic fault-tolerant (FT) implementations. In this paper, we
investigate the performance of QEC schemes taking into account that quantum gates and measurements
are themselves error-prone. We derive bounds for the failure probability of Shor-style FT-QEC
schemes using limited structural information, such as the number of flag qubits and quantum gates.
Our analysis separates and quantifies two key contributors to the failure rate: decoding errors and
residual errors arising from circuit-level faults. The derived bounds highlight fundamental
limitations in Shor-style FT-QEC performance and quantify how circuit imperfections degrade error
correction capabilities, under the assumption of depolarizing noise.

### C335. QPing: A Quantum Ping Primitive for Quantum Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11520827
- Published: 2026-05-15

Abstract:

We introduce the concept of Quantum Ping (QPing) as a diagnostic primitive for future quantum
networks, designed to assess whether two or more end nodes can establish practical quantum
entanglement under given resource and time constraints, with controlled overhead and time-adaptive
fidelity thresholds. Unlike classical ping, which probes network-layer connectivity through ICMP
messages, our proposed quantum version is adapted to the unique features of quantum networks, where
connectivity depends on the availability and quality of shared entanglement. We develop a formal
framework for QPing and leverage tools such as sequential hypothesis testing to probe quantum
connectivity. We present several strategies, including active strategies with path-based and
segment-based variants, and resource-based strategies that utilize pre-shared entangled resources.
We further provide a quantitative performance evaluation of these strategies, including diagnostic
cost, latency, and feasibility under time-dependent decoherence. QPing can serve as a flexible
diagnostic building block for quantum networks, designed to operate alongside fundamental network
operations and to accommodate different architectural assumptions and protocol design approaches.

### C336. Digital Twin-Assisted Federated Quantum Deep Reinforcement Learning for Resilient and Dynamic ISL Routing

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11513405
- Published: 2026-05-08

Abstract:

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

### C337. Lightweight Authentication Protocols for Secure IoT Communication Networks: A Comprehensive Survey, Taxonomy, and Open Challenges

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11511697
- Published: 2026-05-07

Abstract:

The exponential growth of the Internet of Things (IoT) demands robust yet efficient authentication
mechanisms to secure heterogeneous communication networks including resource-constrained devices and
multi-tier infrastructures. This paper presents a systematic and comprehensive survey of lightweight
authentication protocols in IoT communication networks, supported by a structured systematic
literature review methodology. The survey outlines foundational cryptographic primitives and
security requirements, and introduces a multi-dimensional taxonomy that maps authentication schemes
across cryptographic primitives, authentication types, application domains, security goals, and
implementation environments. Building on this taxonomy, the paper reviews cryptography-based,
hardware-based, and hybrid authentication approaches, followed by quantitative comparative analysis
of computational cost, communication and storage overhead, energy consumption, and formal security
validation models. The results show that hash/XOR-based schemes offer very low computation but
remain vulnerable to advanced attacks, PUF-based designs provide hardware-rooted trust yet suffer
from environmental instability and reconstruction overhead, ECC-based schemes achieve strong
security with compact keys but incur non-trivial resource cost, while post-quantum mechanisms
enhance quantum resilience but currently impose significant communication and latency burdens for
constrained IoT devices. Blockchain-assisted authentication improves decentralised trust at the
expense of protocol and infrastructure overhead. Finally, the paper consolidates critical insights
and open challenges including scalable key management, lightweight formal security assurance,
reliable hardware trust, and post-quantum readiness, providing directions for future secure IoT
authentication research.

### C338. Integrating Communication, Sensing and Security: Progress and Prospects of PLS in ISAC Systems

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11511695
- Published: 2026-05-07

Abstract:

The sixth generation of wireless networks (6G) defines several key performance indicators (KPIs) for
assessing its networks, mainly in terms of reliability, coverage, and sensing. In this regard,
remarkable attention has been paid recently to the integrated sensing and communication (ISAC)
paradigm as an enabler for efficiently and jointly performing communication and sensing using the
same spectrum and hardware resources. On the other hand, ensuring communication and data security
has been an imperative requirement for wireless networks throughout their evolution. The physical-
layer security (PLS) concept paved the way to catering to the security needs in wireless networks in
a sustainable way while guaranteeing theoretically secure transmissions, independently of the
computational capacity of adversaries. Therefore, it is of paramount importance to consider a
balanced trade-off between communication reliability, sensing, and security in future networks, such
as the fifth generation of wireless networks (5G) and beyond and the 6G. In this paper, a
comprehensive and system-wise review of designed secure ISAC systems, from a PLS point of view, is
provided. In particular, the impact of various physical-layer techniques, schemes, and wireless
technologies to ensure the sensing-security trade-off is studied from the surveyed work. In
addition, the review is enriched by notable takeaways on each transmission technique and wireless
technology’s potential and limitations in establishing robust and secure ISAC networks. Different
from previous related surveys, the current work reviews and categorizes PLS schemes in the context
of ISAC under three main categories, namely confidentiality, communication covertness, and
authentication, covering a broader secrecy perspective with different types of attacks, such as
eavesdropping, sensing spoofing, and jamming. The paper also serves as a tutorial by presenting
several theoretical foundations on secure ISAC networks, which represents a practical guide for
readers to develop novel secure ISAC network designs.

### C339. Convergence of Reinforcement Learning and Time-Sensitive Networking for Future Industrial AI Agent Communication: Fundamentals, Challenges, and Opportunities

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11510269
- Published: 2026-05-06

Abstract:

The rapid proliferation of artificial intelligence in the industrial sector is catalyzing a smart
manufacturing paradigm driven by industrial AI agents. In contrast to IT counterparts, future
industrial AI agents operate under unique constraints that demand both adaptive intelligence and
strictly deterministic communication with ultra-low latency and ultra-high reliability. To address
these stringent requirements, the convergence of reinforcement learning (RL) and Time-Sensitive
Networking (TSN) has emerged as a critical enabler. This paper presents the fundamentals of RL, TSN,
and industrial AI agent communication, and establishes a mapping between AI agent cognitive
behaviors, communication requirements, and deterministic networking mechanisms. We propose a four-
dimensional framework encompassing intelligent scheduling, dynamic resource management, network
convergence and mobility, and application-aware networking to systematically analyze existing RL-
for-TSN research and elucidate challenges and requirements for future industrial AI agent
communication. Finally, we outline a research roadmap spanning constrained RL algorithms and agent-
network co-design to pave the way for deterministic industrial edge intelligence.

### C340. Edge AI Inference in 6G Mobile Networks: From Communication-Efficient Techniques to Task-Oriented Optimization

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11510260
- Published: 2026-05-06

Abstract:

The rapid proliferation of edge computing resources, together with transformative breakthroughs in
artificial intelligence (AI), has catalyzed the emergence of edge AI. As a representative paradigm
of AI-communication integration in 6G, edge AI extends AI capabilities to edge nodes and mobile
devices, enabling ubiquitous, real-time, and secure intelligent services. Edge AI inference refers
to the routine invocation phase of trained models, where forward propagation is executed to produce
task-specific outputs under stringent latency and reliability requirements. However, it encounters
critical challenges stemming from the escalating computational demands of AI models and the
intrinsic resource limitations of edge environments. To address these challenges, this paper
presents a comprehensive survey on edge AI inference in 6G mobile networks, identifying key
principles and innovative solutions for optimizing inference performance under edge resource
constraints. We begin by outlining communication-efficient techniques and adaptive model deployment
strategies designed to mitigate transmission, computation, and storage overhead in edge AI
inference. We then review collaborative inference mechanisms that facilitate effective workload
distribution across cloud-edge-device computing nodes. This is followed by an in-depth exploration
of task-oriented optimization, which coordinates network resources throughout the end-to-end
inference workflow to boost the performance of both discriminative and generative edge AI inference.
Finally, we examine practical platforms and promising applications, discuss future research
directions and open issues, with the hope of inspiring continued advancements in this evolving
field.

### C341. Quantum Optimization and Local Search on Conflict Graphs for Radio Resource Allocation

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11506379
- Published: 2026-05-05

Abstract:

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

### C342. Generative AI Meets 6G and Beyond: Diffusion Models for Semantic Communications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11506355
- Published: 2026-05-05

Abstract:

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

### C343. Modeling and Operation of Underwater Intelligent Communication Systems: A Survey of Multi-Agent Reinforcement Learning-Based Approaches

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11503247
- Published: 2026-05-04

Abstract:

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

### C344. Electromagnetic Information Theory for Holographic MIMO Communications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11505863
- Published: 2026-05-04

Abstract:

Holographic multiple-input multiple-output (HMIMO) has recently emerged as a key enabler for next-
generation wireless systems due to its capability to form nearly continuous apertures, enabling
ultra-high spatial resolution and significantly enhanced capacity. However, this paradigm also
raises fundamental questions about the applicability of Shannon’s information theory (SIT) to HMIMO
systems and whether physical constraints—such as aperture size, electromagnetic (EM) coupling,
resonance, and wavefront curvature—introduce additional limits beyond conventional statistical
models. Classical SIT focuses on the probabilistic input–output relationship but does not explicitly
incorporate the EM field interactions that fundamentally govern wave propagation. To bridge this
gap, this paper introduces an electromagnetic information theory (EIT) framework for HMIMO systems,
which unifies EM field theory with both Shannon’s probabilistic and Kolmogorov’s functional
formulations of information theory to establish a physically consistent and mathematically complete
foundation for performance evaluation. The paper establishes the fundamental physical
limits—including constraints on antenna design, gain, and beamwidth—and examines their implications
for HMIMO implementations. It then characterizes the excitation–field relationship and the
corresponding field sampling and spatial degrees of freedom under physical constraints.
Subsequently, field-based and operator-theoretic channel models are developed to describe EM-
compliant propagation in HMIMO systems. By combining the statistical representation of SIT with the
functional representation of Kolmogorov’s information theory, the proposed EIT framework provides a
unified perspective on channel capacity, information flow, and field representation. Finally, we
outline open research directions, including EM environment control, 3D superdirective HMIMO design,
efficient field sampling, scattering and EM noise modeling, and excitation/field-based encoding and
modulation. These developments mark a paradigm shift toward physically grounded, high-capacity, and
adaptive wireless communication systems empowered by HMIMO and EIT.

### C345. Wireless Energy Transfer Solutions for Sustainable Connectivity Infrastructure From Space to Ground for 6G

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11503312
- Published: 2026-05-01

Abstract:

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

### C346. Reconfigurable Holographic Surfaces for Space Simultaneous Information and Power Transfer

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11503308
- Published: 2026-05-01

Abstract:

Space simultaneous information and power transfer (SSIPT) extends simultaneous wireless information
and power transfer (SWIPT) from terrestrial to space-based scenarios for efficient energy
utilization beyond the limitations of photovoltaic systems. A large-aperture antenna is required to
provide sufficient gain to compensate for the severe path loss caused by the extremely long
transmission distance in the SSIPT system. However, most existing antennas employ phased-array (PA)
architectures that depend on costly hardware components, making it difficult to achieve the
aforementioned requirements under constrained budgets. In this paper, we propose a reconfigurable
holographic surface (RHS)-assisted SSIPT system. Specifically, RHSs, which can be implemented
entirely with low-cost, commercially available components, offer a promising alternative to
conventional PAs for realizing cost-efficient SSIPT. The serial-feed architecture of RHSs introduces
radiation power coupling among adjacent elements, which significantly affects the transmission
characteristics and invalidates conventional PA-based SWIPT analytical models. To address this
issue, we develop a new analytical SSIPT framework that accurately captures the serial coupling
effect and design amplitude-controlled beamforming schemes that depart fundamentally from phase-
shift-based approaches, which improve rate-energy (R-E) performance. In simulations, we demonstrate
that under the same hardware cost, the RHS achieves an expanded R-E region compared with the PA.
Therefore, the compact and low-cost characteristics of RHSs make them more suitable for SSIPT
scenarios with limited payload and cost.

### C347. Evolution of Antenna Technology: From 5G Massive MIMO to 6G Extreme MIMO Systems

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11503880
- Published: 2026-05-01

Abstract:

In the near future, sixth generation (6G) communication systems will play a critical role for
industry and consumers to handle the growing traffic demands. One of the key enablers of 6G is
extreme multiple input multiple output (X-MIMO) technology that unlocks a substantial portion of
spectrum in 7GHz and 13GHz bands with the network coverage comparable to the existing fifth
generation (5G) systems. As a result, X-MIMO is likely to be a part of the first commercial 6G
products expected by 2030. In this article, we explore the potential of X-MIMO technology to surpass
the performance of 5G massive MIMO (M-MIMO). We address several practical aspects such as antenna
architecture, uplink port reduction and energy saving. Additionally, we examine the required air
interface enhancements and the AI application opportunities to enable efficient X-MIMO operation.
Finally, with ray tracing and system level simulations, we demonstrate that 6G X-MIMO coverage is
comparable to the existing 5G M-MIMO system operating at 3.5GHz, while 6G X-MIMO spectral efficiency
is improved over the state-of-the-art.

### C348. Collaborative Multi-Band Multi-Orbit 6G Satellites with Multi-Connectivity: The Roles of Carrier Aggregation and Dual Connectivity

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11503851
- Published: 2026-05-01

Abstract:

Non-terrestrial networks (NTNs), particularly satellites, are increasingly being recognized as vital
components beyond merely complementing terrestrial networks (TNs) in unified TN-NTN 6G systems.
However, satellites operate independently in isolated orbits with single frequency bands, facing
performance limitations that hinder their ability to satisfy diverse requirements. This has driven
interest in transitioning from single-band single-orbit to multi-band multi-orbit (MBMO) systems,
leveraging spectral and orbital diversities. This article presents the significance of MBMO and
multi-connectivity (MC) as an effective approach enabling collaboration across bands and orbits. We
focus on carrier aggregation (CA) and dual connectivity (DC), two essential enablers of MC at
different levels of the 3GPP protocol stack. We discuss their principles, benefits, and usage
scenarios along with two case studies. A Ku-Ka inter-band CA case study demonstrated gains in
throughput and reliability, ensuring service continuity under adverse weather conditions for a
multi-band geostationary orbit (GEO) system. Furthermore, a multi-orbit DC between GEO and low Earth
orbit (LEO) shows how DC addresses LEO satellite mobility challenges through seamless handovers.
Finally, we outline some of the challenges facing the wide adoption of MBMO satellites. Interest in
satellites has surged as they underpin non-terrestrial networks (NTNs) for extending terrestrial
network (TN) coverage, enabling ubiquitous connectivity, and meeting the data-rate, reliability, and
latency targets of ITU-R's IMT-2030 6G framework. This vision calls for a three-dimensional (3D),
multi-layer architecture in which TNs and NTNs operate as a unified system [1]. Yet, current
satellite systems operate in isolated orbits and frequency bands, each with inherent tradeoffs:
geostationary orbit (GEO) provides wide coverage and stability but incurs high latency, low Earth
orbit (LEO) offers low latency at the cost of frequent handovers, and medium Earth orbit (MEO)
provides an intermediate solution. Likewise, high-frequency bands support high throughput but suffer
from propagation impairments, while lower-frequency bands offer robustness with limited capacity.
Consequently, no single band or orbit can meet future 6G service requirements. These limitations
have driven the transition from single-band, single-orbit (SBSO) to multi-band, multi-orbit (MBMO)
systems. While SBSO architectures confine satellites to a single frequency band and orbital layer
with limited cross-layer interaction, MBMO systems exploit spectral and orbital diversity to enable
collaboration across bands and orbits. This evolution is supported by both industry and public
initiatives, including programs such as the infrastructure for resilience, interconnectivity, and
security by satellite (IRIS2). Enabling collaborative MBMO, however, requires connectivity
mechanisms that fully exploit spectral and orbital diversity. Conventional single connectivity (SC)
associates a UE with a single satellite over one component carrier (CC) [2], inherently limiting
flexibility by restricting communication to a single path at any given time. As a result, SC cannot
simultaneously leverage multiple frequency bands or orbital layers, constraining MBMO systems in
meeting diverse service requirements. These limitations become particularly pronounced in non-
geostationary satellite orbit (NGSO) systems, where satellite mobility forces frequent hard
handovers (HHOs) due to the dependence on a single active link at a time, increasing service
interruption risk and leading to radio link failures (RLFs) that hinder seamless coverage. In
contrast, such a multi-layered architecture naturally motivates multi-connectivity (MC) as a means
to overcome SC limitations through the simultaneous use of multiple CCs. Building on MC's success in
TNs, 3GPP has studied MC for NTNs to support TN-NTN and NTN-NTN integration [3], [4]. Although MC is
not yet fully standardized, ongoing developments such as regenerative payloads and inter-satellite
interfaces constitute key enablers toward this goal. MC can operate at different layers of the 5G
protocol stack depending on where UE traffic is split or duplicated [5]. At the radio access network
(RAN), carrier aggregation (CA) and dual connectivity (DC) serve as the primary MC mechanisms,
handling traffic at the medium access control (MAC) and packet data convergence protocol (PDCP)
layers, respectively. By enabling faster adaptation to time-varying link conditions than core-
network-based approaches, RAN-based MC is well suited for MBMO systems and real-time operation
across bands and orbital layers. Recent theoretical [6]–[10] and experimental [11], [12] studies
further show that MC improves data rates, reliability, spectral efficiency, and coverage in NTNs
while reducing latency, albeit so far demonstrated mainly in single-orbit or single-band
deployments. In this article, we present collaborative MBMO satellite systems enabled by CA and DC
to overcome the limitations of SBSO architectures. After briefly reviewing the significance of MBMO
and ongoing industry efforts, we outline the principles of CA and DC within the 3GPP framework. We
then introduce representative usage scenarios and case studies illustrating how MBMO exploits
spectral and orbital diversity to enhance data rates, preserve service continuity, and support
seamless LEO mobility. For a multi-band GEO satellite operating under adverse weather, simulation
results show that aggregating Ku- and Ka-band carriers considerably increases the average per-user
throughput while reducing outage probability (OP) relative to single-band cases. Multi-orbit DC
between GEO and LEO enables soft handovers (SHOs), significantly reducing handover events and RLFs
compared with single-orbit HHO. The article concludes by discussing the key challenges facing the
wide adoption of MBMO systems.

### C349. Could Smart Electromagnetic Skins Play a Key Role in mmWave Wireless Communications Deployment?

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11503884
- Published: 2026-05-01

Abstract:

This work investigates the potential of fully passive Smart Electromagnetic Skins (SES) to mitigate
blind spots in mmWave network deployments. Unlike Reconfigurable Intelligent Surfaces (RIS), SES
lack post-deployment reconfigurability but offer pre-shaped radiation patterns that can extend
coverage to static, time-invariant blind spots. This design offers key advantages, including low
cost, simplified deployment and most importantly, without the need for a power supply or active
circuitry. The proposed solution is illustrated in a real indoor environment using a 5G FR2-1
frequency channel (24.25-24.65 GHz), where a manufactured SES is positioned within the illumination
zone of a highly directive beam emitted by a base station (BS) antenna to extend its coverage. The
coverage performance is evaluated through simulations and measurements. Furthermore, over-the-air
experimental trials with a testbed based on Software-Defined Radio (SDR) validate the communication
link across single-user and two-user Non-Orthogonal Multiple Access (NOMA) scenarios with Error
Vector Magnitude (EVM) and Symbol Error Rate (SER) measurements. The results outlined in this work
demonstrate the potential applicability of SES for mitigating static blind spots, offering a cost-
effective solution that complements RIS in scenarios where reconfigurability is not strictly
necessary, such as certain indoor environments.

### C350. Wireless Deep Mutual Learning: Challenges and Opportunities

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11503878
- Published: 2026-05-01

Abstract:

The rapid proliferation of intelligent mobile devices has spurred the increasing interest in
collaborative learning (CL). Existing CL methods rely on direct algebraic averaging of model
parameters for knowledge transfer accross devices, which faces communication bottlenecks, struggles
to scale into distributed settings, and has difficulty in handling model and data heterogeneity. To
address these challenges, building upon the single-device deep mutual learning (DML), we propose a
novel communication framework that interconnects multiple devices to form a natively distributed DML
system. Unlike the classic CL, multi-device DML utilizes a distillation loss term to enable models
to mutually and indirectly influence each other, thereby sharing knowledge by identifying common
optimum point across devices. This mechanism enhances the distributed scalability, fully leverages
on-device communication and computation resources, and effectively addresses model and data
heterogeneity. We explore the integration of our proposed multi-device DML into a wireless system,
termed wireless DML (WDML). Since knowledge sharing is hampered by communication bottlenecks, we
analyze the corresponding challenges and opportunities for enhancing learning efficiency. Through a
case study on a device-to-device based synchronous peer-to-peer system, we validate the advantages
of WDML in energy efficiency and generalization. We conclude by discussing open issues that guide
future research towards a more efficient, lower latency, more flexible WDML system.

### C351. Intelligent and Efficient UAV Delivery for Low-Altitude Economy Networking: Path Planning and Energy Consumption Optimization

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11503882
- Published: 2026-05-01

Abstract:

While unmanned aerial vehicle (UAV) delivery has great potential for low-altitude economy
networking, it also faces the dual challenges of dynamic path planning and energy consumption
optimization. In this article, path planning and energy consumption optimization technologies for
UAV delivery networks are comprehensively reviewed. To address the issues of dense buildings,
dynamic environmental changes, and the difficulty of multi-UAV coordination in urban low-altitude
environments, an integrated framework encompassing communication, perception, and computing is
proposed to achieve precise environmental perception and efficient computational decision-making in
the UAV delivery network, thereby enhancing delivery efficiency and safety. The simulation results
show that the proposed system architecture can effectively reduce path deviation rates, decrease
energy consumption, and shorten dynamic response times. The related solutions will provide technical
support for the rapid development of the low-altitude economy networking.

### C352. Low-Latency Video Streaming: Applications, Challenges, and Trends

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11501921
- Published: 2026-04-30

Abstract:

The demand for low-latency video streaming has grown rapidly with the emergence of mission-critical
and highly interactive applications such as extended reality (XR), remote surgery, cloud gaming,
teleoperation, and autonomous systems. Despite continuing advances in networking and computing
technologies, achieving consistently low end-to-end delay while maintaining service quality remains
a fundamental challenge. Existing surveys often focus on individual components of the streaming
pipeline, whereas a unified and up-to-date view of low-latency Internet video streaming is still
lacking. This survey addresses this gap by providing a structured review of low-latency Internet
video streaming from the perspectives of applications, core challenges, and future trends. We first
summarize representative application domains and clarify how their latency requirements motivate
different technical bottlenecks. We then organize the literature around three recurring challenges:
Large Data, Network Bandwidth, and Prediction, covering representative solutions in video
compression and delivery, transport and congestion control, adaptive streaming, and QoS/QoE
prediction and evaluation. In addition, we review how recent AI techniques are reshaping the low-
latency streaming pipeline, including learning-based optimization, generative/foundation-model-
enabled streaming, and intelligent network control. By synthesizing representative techniques,
distilling lessons learned, and highlighting open challenges and research directions, this survey
provides a unified and forward-looking reference for researchers and practitioners working on next-
generation low-latency video streaming systems.

### C353. An Optimal Latency Qubit Transmission Strategy for Quantum Information Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11500475
- Published: 2026-04-29

Abstract:

Transmitting quantum information (i.e., an information qubit) over a multi-hop quantum path is a
crucial task for a quantum information network (QIN). One strategy for this task is a Tell-And-Go-
based Transmission (TAG-T), where a quantum node in the path delivers the information qubit to
another node after receiving it, operating in a hop-by-hop manner. Another strategy, Teleportation-
based Transmission (Tele-T), utilizes quantum teleportation to transmit quantum information
directly. Both strategies may incur high latency in qubit transmission. In this paper, we first
propose a hybrid transmission strategy (Hybrid-T) that can achieve the minimal latency. A quantum
path is divided into multiple segments. In each segment, we transmit quantum information using
Tele-T; during segments, the information qubit is “forwarded” segment-by-segment, similar to TAG-T.
Secondly, to realize Hybrid-T, i.e., identifying the optimal path division for the minimal latency,
we formulate it as a latency optimization problem. We show that such a problem constitutes a
submodular and non-monotone maximization problem (SMNM-M), which could be a significant challenge.
Thirdly, by exploiting the linear order of a path, we discover two separability properties on both
the ground set and the objective function. Leveraging these properties, we prove that the optimal
division can be constructed in polynomial time, thereby an efficient dynamic programming (DP)-based
algorithm is designed to achieve the minimal latency. Finally, simulation results verify Hybrid-T
outperforms existing strategies in terms of qubit transmission latency.

### C354. Quantum-Enhanced Information Retrieval From Reflective Intelligent Surfaces

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11494776
- Published: 2026-04-28

Abstract:

Information retrieval from passive backscatter systems is widely used in digital applications with
tight energy budgets, short communication distances, and low data rates. Due to the fundamental
limits of classical wireless receivers, the achievable data rate cannot be increased without
compromising either energy efficiency or communication range, thereby hindering the broader adoption
of this technology. In this work, we present a novel time-resolving quantum receiver combined with a
multi-mode probing signal to extract large-alphabet information modulated by a passive
reconfigurable intelligent surface (RIS). The adaptive nature of the proposed receiver yields
significant quantum advantages over classical receivers without relying on complex or fragile
quantum resources such as entanglement. Simulation results show that the proposed technique
surpasses the standard quantum limit (SQL) for modulation sizes up to $M = 2^{8}$ , meanwhile
halving the probing energy or increasing the communication distance by a factor of 1.41.

### C355. Guest Editorial: Special Issue on Key Technologies Towards Standardization of 6G and NextG

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11494398
- Published: 2026-04-24

Abstract:

null

### C356. RIS for 6G THz Networks: Advances in Modeling, Hardware, Signal Processing, and Standardization

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11494009
- Published: 2026-04-23

Abstract:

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

### C357. Intelligent Reflecting Surfaces for Integrated Sensing and Communications: From System Coexistence to Networked Mutualism

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11493774
- Published: 2026-04-23

Abstract:

The rapid development of sixth-generation (6G) wireless networks requires seamless integration of
communication and sensing to support ubiquitous intelligence and real-time, high-reliability
applications. Integrated sensing and communication (ISAC) has emerged as a key solution for
achieving this convergence, offering joint utilization of spectral, hardware, and computing
resources. However, realizing high-performance ISAC remains challenging due to environmental line-
of-sight (LoS) blockage, limited spatial resolution, and the inherent coverage asymmetry and
resource coupling between sensing and communication. Intelligent reflecting surfaces (IRSs),
featuring low-cost, energy-efficient, and programmable electromagnetic reconfiguration, provide a
promising solution to overcome these limitations. This paper presents a comprehensive overview of
IRS-aided wireless sensing and ISAC technologies, including IRS architectures, target detection and
estimation techniques, beamforming designs, and performance metrics. It further explores IRS-enabled
new opportunities for more efficient performance balancing, coexistence, and networking in ISAC
systems, focuses on current design bottlenecks, and outlines future research directions. This paper
aims to offer a unified design framework that guides the development of practical and scalable IRS-
aided ISAC systems for the next-generation wireless network.

### C358. Polarization-Aware DoA Detection Relying on a Single Rydberg Atomic Receiver

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11493506
- Published: 2026-04-22

Abstract:

A polarization-aware direction-of-arrival (DoA) detection scheme is conceived that leverages the
intrinsic vector sensitivity of a single Rydberg atomic vapor cell to achieve quantum-enhanced angle
resolution. Our core idea lies in the fact that the vector nature of an electromagnetic wave is
uniquely determined by its orthogonal electric and magnetic field components, both of which can be
retrieved by a single Rydberg atomic receiver via electromagnetically induced transparency
(EIT)-based spectroscopy. To be specific, in the presence of a static magnetic bias field that
defines a stable quantization axis, a pair of sequential EIT measurements is carried out in the same
vapor cell. Firstly, the electric-field polarization angle is extracted from the Zeeman-resolved EIT
spectrum associated with an electric-dipole transition driven by the radio frequency (RF) field.
Within the same experimental cycle, the RF field is then retuned to a magnetic-dipole resonance,
producing Zeeman-resolved EIT peaks for decoding the RF magnetic-field orientation. This scheme
exhibits a dual yet independent sensitivity on both angles, allowing for precise DoA reconstruction
without the need for spatial diversity or phase referencing. Building on this foundation, we derive
the quantum Fisher-information matrix (QFIM) and obtain a closed-form quantum Cramér-Rao bound
(QCRB) for the joint estimation of polarization and orientation angles. Finally, simulation results
spanning various quantum parameters validate the proposed approach and identify optimal operating
regimes. With appropriately chosen polarization and magnetic-field geometries, a single vapor cell
is expected to achieve sub-0.1° angle resolution at moderate RF-field driving strengths.

### C359. Linear Program Witness for Network Nonlocality in Arbitrary Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11493513
- Published: 2026-04-22

Abstract:

Network nonlocality extends Bell nonlocality to settings with multiple independent sources and
parties. Certifying it in quantum information processing tasks requires suitable witnesses. However,
in contrast to local correlations, the set of network-local correlations is non-convex. This non-
convexity makes certifying network nonlocality a highly non-trivial task. Existing approaches
involve leveraging network-specific properties, or inflation-based methods whose constraints grow
combinatorially in the number of local variables. In this work, we introduce a linear programming
witness for network nonlocality built from five classes of linear constraints. These classes are
network-agnostic, although the explicit forms of the constraints must be tailored to a specific
network’s structure. We use the procedure to construct network nonlocality witnesses for a family of
ring networks and certify network nonlocality for a concrete example, relying only on observed
probabilities and a tunable experimental parameter. Our work advances the search for efficient
witnesses to certify network nonlocality across diverse quantum network architectures.

### C360. AD-VRAN: DRL-Based Adaptive Deployment of Virtualized RAN in an Open Telco Edge Cloud

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11488363
- Published: 2026-04-20

Abstract:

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

### C361. A Comprehensive Survey on Synthetic Network Traffic Generation

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11482585
- Published: 2026-04-16

Abstract:

Synthetic network traffic generation has emerged as a promising alternative for various data-driven
applications in the networking domain. It enables the creation of synthetic data that preserves
real-world characteristics while addressing key challenges such as data scarcity, privacy concerns,
and purity constraints associated with real data. In this survey, we provide a comprehensive review
of synthetic network traffic generation approaches, covering essential aspects such as data types
and generation models. With the rapid advancements in Artificial Intelligence (AI) and Machine
Learning (ML), we focus particularly on deep learning (DL)-based techniques while also providing a
detailed discussion of statistical methods and their extensions, including commercially available
tools. We present a comprehensive comparison of generation approaches and provide an AI tool to
apply this comparison for any network traffic generation papers. Furthermore, we highlight open
challenges in this domain and discuss potential future directions for further research and
development. This survey serves as a foundational resource for researchers and practitioners,
offering a structured analysis of existing methods, challenges, and opportunities in synthetic
network traffic generation.

### C362. Advancing Multi-Robot Networks via MLLM-Driven Sensing, Communication, and Computation: A Comprehensive Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11480097
- Published: 2026-04-13

Abstract:

Imagine a near future where advanced humanoid robots, powered by multimodal large language models
(MLLMs), effortlessly interpret real-time sensing data, not just from their own sensors, but also
from neighboring drones, autonomous vehicles, or underwater vehicles. Such robots for the physical
AI are already taking shape in laboratories, hinting at imminent deployment across industries to
tackle tasks like warehouse logistics, manufacturing, factory assembly, precision agriculture,
public-space assistance, and on-site medical or safety rescue. While a single robot can demonstrate
impressive local autonomy, realistic missions demand holistic coordination among multiple agents,
compelling them to share and jointly interpret vast streams of sensor information. In these high-
stakes scenarios, communication is indispensable, since without robust links, each robot remains
blind to the broader mission context and cannot leverage the combined intelligence offered by a
collective MLLM. Yet transmitting comprehensive sensor data from dozens or hundreds of robots, each
with its own bandwidth and latency constraints, can overwhelm networks. This challenge is
exacerbated when a system-level orchestrator or cloud-based MLLM needs to fuse multimodal inputs to
generate holistic decisions, like route planning, anomaly detection, or real-time adjustments to
complex collaborative tasks. Crucially, these tasks are often initiated by high-level natural
language instructions (e.g., “Search for the yellow bin”). This text-based intent serves as a
powerful filter for resource optimization: by understanding the specific goal via MLLMs, the system
can selectively activate only the relevant sensing modalities, dynamically allocate communication
bandwidth, and determine the optimal computation placement. This “intent-to-resource” mapping
capability is a fundamental motivation for the proposed unified architecture. Moreover, many real
deployments require open-vocabulary perception and language-grounded action (e.g., recognizing
previously unseen objects or infrastructure outside the robot’s field-of-view), which is difficult
to achieve with closed-set on-device perception alone. Viewed this way, R2X is fundamentally an
intent-to-resource orchestration problem: given a high-level language command and system context,
the network must jointly optimize sensing, wireless communication, and computation so that task-
level success is maximized under resource constraints. This survey examines how integrated sensing,
communication, and computation design paves the way for effective multi-robot coordination under
MLLM guidance. We begin by reviewing state-of-the-art sensing modalities (from bounding-box LiDAR to
hyperspectral imaging) and their interplay with semantic or partial-compression techniques. Next, we
analyze communication strategies, including low latency protocols, edge-based orchestration, and
adaptive resource allocation, to ensure scalable and timely data delivery at scale. We then explore
distributed, hybrid, and fully centralized computing approaches, highlighting how large-model
reasoning can be split among on-device distillation and powerful edge/cloud servers. To ground these
concepts in measurable outcomes, we further present four end-to-end demonstrations that make the
orchestration loop explicit (sense $\rightarrow $ communicate $\rightarrow $ compute $\rightarrow $
act): 1) digital-twin warehouse navigation with semantic sensing and predictive link context; 2)
mobility-driven proactive MCS control under delayed feedback; 3) a real FollowMe robot with a
practical semantic-sensing switch over WiFi; and 4) real-hardware open-vocabulary trash sorting
where an edge-assisted MLLM grounds text instructions to unseen objects and out-of-FOV bins via
multi-view sensing. Ultimately, our goal is to guide the robotics research community and industry
practitioners in devising end-to-end solutions that integrate sensing, communication, and
computation for real-time and large-scale multi-robot operations. By uniting advanced sensors,
flexible network design, and MLLM-based intelligence, autonomous robot teams can achieve a truly
holistic awareness and responsiveness in the complex environments of tomorrow. Across the
demonstrations, we emphasize system-level metrics—payload size, end-to-end latency, reliability, and
task success—to clarify when and why R2X-style edge/communication-assisted orchestration provides
tangible advantages over purely on-device baselines.

### C363. Model Compression for Sustainable AI in xG Wireless Networks: Recent Advances, Challenges, and Future Directions

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11478444
- Published: 2026-04-09

Abstract:

Next-generation (xG) wireless systems, including sixth-generation (6G) networks and beyond, are
expected to deliver data rates on the order of terabits per second and sub-millisecond latency.
Meeting these requirements increasingly relies on artificial intelligence (AI)-enabled radio access
and physical-layer (PHY) processing. However, realizing such AI-driven PHY functionality with deep
learning (DL) is challenging as deep neural networks (DNNs) are computationally intensive and memory
hungry, often exceeding the capabilities of resource-constrained user equipment (UE) and edge
hardware. This paper surveys model-compression techniques for efficient wireless intelligence,
focusing on pruning, quantization, and knowledge distillation (KD), together with architectural and
algorithmic optimizations. For each technique, we summarize theoretical foundations, practical
implementation strategies, and wireless-specific considerations, and discuss how design choices
translate into latency, energy, and memory outcomes on deployment hardware. We review applications
across core PHY wireless tasks, including automatic modulation classification (AMC), channel state
information (CSI) processing and feedback, beamforming (BF), recognition and identification, channel
estimation and detection, and localization. Drawing on comparative analysis of more than 50 studies,
we highlight trade-offs among model size, computational complexity, energy consumption, and task-
level performance under wireless evaluation protocols. We further discuss hardware–software
compatibility considerations for compressed model deployment and outline open challenges and future
research directions for compression-aware deployment in xG wireless systems.

### C364. Large Language Models for Optimization in Next-Generation Wireless Network Management: A Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11477808
- Published: 2026-04-08

Abstract:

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

### C365. Hybrid GNN-Centric Architectures for AI-Native 6G Wireless Networks: A Comprehensive Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11474822
- Published: 2026-04-06

Abstract:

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

### C366. Evaluating the Timeliness of Cryptography for Securing ICS Protocols in Smart Grid

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11474833
- Published: 2026-04-06

Abstract:

For a safe and reliable power system, secure communication is crucial. Industrial control system
(ICS) protocols, which play an important role in power grid communication, were designed decades ago
without any built-in security techniques. Exploiting vulnerabilities in such protocols could result
in unauthorized access, data manipulation and even lead to severe consequences such as complete
blackouts of the power grid. Thus, the legacy ICS protocols utilized in smart grid communications
should be transformed into secure protocols to mitigate cyberattacks. The fundamental building
blocks to achieve security in the ICS protocols, covering confidentiality, integrity, authenticity,
and non-repudiation lie in cryptography. This paper explores where the major cryptographic
algorithms, such as stream ciphers, block ciphers, elliptic-curve cryptography schemes, hash
functions and authenticated encryption stand when they are used to secure the ICS protocols, in
terms of performance and cost, while balancing the inherent characteristics of the smart grid
environments such as strict time and resource constraints. We extensively evaluate a range of
contemporary cryptographic schemes and analyze their effectiveness in smart grid communication. We
analyze the performance of these cryptographic primitives on both hardware (FPGA-based) and software
(microcontroller-based) platforms, assessing their impact on system efficiency and security. This
study will be invaluable for researchers in the smart grid domain in selecting cipher suites
according to the development platform (hardware or software) to ensure the optimal balance between
performance and security.

### C367. GNSS Jamming and Spoofing Threats in UAV Navigation: Countermeasure Status and Challenges

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11474471
- Published: 2026-04-03

Abstract:

Uncrewed aerial vehicles (UAVs) have become indispensable in both civilian and military
applications. However, their reliance on Global Navigation Satellite System (GNSS)-based navigation
exposes them to escalating threats from sophisticated jamming and spoofing attacks. These threats
severely compromise operational safety and mission integrity, necessitating the development of
effective countermeasures. This survey provides a comprehensive overview of GNSS interference
threats specific to UAV navigation, with a focus on the analysis of jamming and spoofing attacks,
and summarizes state-of-the-art techniques for interference detection and mitigation. We first
review the principles of satellite navigation for UAVs and identify the inherent vulnerability of
GNSS signals to interference. Then, we systematically examine existing countermeasures, including
signal processing-based, array antenna-based, and artificial intelligence-based approaches,
highlighting their effectiveness against jamming and spoofing. Despite these advances, significant
challenges remain in ensuring robust UAV navigation in adversarial electromagnetic environments,
particularly those arising from resource constraints, limited algorithmic flexibility, and the lack
of UAV-specific countermeasures. To address these issues, we propose a hierarchical framework that
integrates robust signal reception, intelligent algorithm optimization, and system-level
collaboration. This framework provides practical strategies for enhancing the resilience of next-
generation UAV navigation systems to complex interference.

### C368. Leveraging LLM for Enhanced Incident Management in Wireless Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11473282
- Published: 2026-04-02

Abstract:

Incident management in telecommunications networks generates large volumes of incident management
tickets (IMTs), each containing heterogeneous and often unstructured text describing service
outages, performance degradations, or security issues. Accurately categorizing these IMTs into
multiple impact and cause labels is essential for rapid diagnosis and resolution. However, existing
rule-based and standard language-model-based approaches struggle with noisy data, overlapping
categories, and limited contextual understanding. To address these challenges, we propose two
complementary solutions for automated multi-label classification of IMTs. To mitigate the effects of
noisy data and overlapping categories, the first solution employs an encoder-based language model
(i.e., Bidirectional Encoder Representations from Transformers (BERT)) with a relevance-guided
feature selection strategy that focuses on semantically meaningful attributes. To improve contextual
understanding and label consistency, the second solution leverages a decoder-based large language
model (i.e., Phi-3.5) enhanced with retrieval-augmented generation (RAG) and a novel probabilistic
re-ranking mechanism to refine label predictions. Experimental results show that our encoder-only
model achieves an F1 score of 79.20%, while our RAG-enhanced decoder model achieves 94.98%,
outperforming traditional machine learning models and BERT baselines by 23.59% and 29% on average,
respectively. These findings demonstrate that combining fine-tuned language models with intelligent
retrieval and re-ranking significantly improves classification accuracy in incident management
systems.

### C369. Dual-Security-Assured Computation Offloading for ISCC LEO Satellite-Enabled Space–Air–Ground Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11471679
- Published: 2026-04-02

Abstract:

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

### C370. A Survey and Evaluation Framework for Secure DNS Resolution

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11471068
- Published: 2026-04-02

Abstract:

Since security was not among the original design goals of the Domain Name System (herein called
Vanilla DNS), many secure DNS schemes have been proposed to enhance the security and privacy of the
DNS resolution process. Some proposed schemes aim to replace the existing DNS infrastructure
entirely, but none have succeeded in doing so. In parallel, numerous schemes focus on improving DNS
security without modifying its fundamental two-stage structure. These efforts highlight the
feasibility of addressing DNS security as two distinct but compatible stages. We survey DNS
resolution process attacks and threats and develop a comprehensive threat model and attack taxonomy
for their systematic categorization. This analysis results in the formulation of 14 desirable
security, privacy, and availability properties to mitigate the identified threats. Using these
properties, we develop an objective evaluation framework and apply it to comparatively analyze 14
secure DNS schemes surveyed in this work that aim to augment the properties of the DNS resolution
process. Our evaluation reveals that no single scheme provides ideal protection across the entire
resolution path. Instead, the schemes tend to address a subset of properties specific to individual
stages. Since these schemes target different stages of DNS resolution and are complementary,
combining compatible schemes offers a practical and effective approach to achieving comprehensive
security in the DNS resolution process.

### C371. Fluid Antenna System-Assisted Physical Layer Secret Key Generation

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11459144
- Published: 2026-03-31

Abstract:

This paper investigates physical-layer key generation (PLKG) in multi-antenna base station systems,
by leveraging a fluid antenna system (FAS) to dynamically customize radio environments. Without
requiring additional nodes or extensive radio frequency (RF) chains, the FAS effectively enables
adaptive antenna port selection by exploiting channel spatial correlation to enhance the secret key
rate (SKR) at legitimate nodes. To comprehensively evaluate the performance of the FAS in PLKG, we
propose an FAS-assisted PLKG model that integrates transmit beamforming and sparse port selection
under independent and identically distributed (i.i.d.) and spatially correlated channel models,
respectively. Specifically, the PLKG utilizes reciprocal channel probing to derive an approximate
SKR expression based on the mutual information between legitimate channel estimates, explicitly
accounting for the Eve’s channel observation under spatially correlated channel scenarios. Nonconvex
optimization problems for these scenarios are formulated to maximize the SKR subject to transmit
power constraints and sparse port activation. We propose an iterative algorithm by capitalizing on
successive convex approximation and Cauchy-Schwarz inequality to obtain a locally optimal solution.
A reweighted $\ell _{1}$ -norm-based algorithm is applied to advocate for the sparse port activation
of FAS-assisted PLKG. To approximate the optimal activated ports obtained by exhaustive search, a
low-complexity sliding window-based port selection is proposed to substitute reweighted $\ell _{1}$
-norm method based on Rayleigh-quotient analysis. Simulation results demonstrate that the FAS-
assisted PLKG scheme significantly outperforms fixed antenna-assisted PLKG schemes in both
environments. It is shown that the FAS achieves higher SKR with fewer RF chains through dynamic
sparse port selection, which effectively reduces the resource overhead. Also, the sliding window
approach closely approximates the globally optimal port selection compared to the reweighted $\ell
_{1}$ -norm method, rendering it suitable for practical deployments.

### C372. Information-Theoretic Decentralized Secure Aggregation With Passive Collusion Resilience

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11456969
- Published: 2026-03-27

Abstract:

In decentralized federated learning (FL), multiple clients collaboratively learn a shared machine
learning (ML) model by leveraging their privately held datasets distributed across the network,
through interactive exchange of intermediate model updates. To ensure data security, cryptographic
techniques are commonly employed to protect model updates during aggregation. Despite growing
interest in secure aggregation, existing works predominantly focus on protocol design and
computational guarantees, with limited understanding of the fundamental information-theoretic limits
of such systems. Moreover, optimal bounds on communication and key usage remain unknown in
decentralized settings, where no central aggregator is available. Motivated by these gaps, we study
the problem of decentralized secure aggregation (DSA) from an information-theoretic perspective.
Specifically, we consider a network of $K$ fully-connected users, each holding a private input—an
abstraction of local training data—who aim to securely compute the sum of all inputs. The security
constraint requires that no user learns anything beyond the input sum, even when colluding with up
to $T$ other users. We characterize the optimal rate region, which specifies the minimum achievable
communication and secret key rates for DSA. In particular, we show that to securely compute one
symbol of the desired input sum, each user must: 1) transmit at least one symbol to others; 2) hold
at least one symbol of secret key; and 3) all users must collectively hold no fewer than $K - 1$
independent key symbols. Our results establish the fundamental performance limits of DSA, providing
insights for the design of provably secure and communication-efficient protocols in decentralized
learning.

### C373. Fluid Antennas: Pioneering a New Era in Next-Generation Wireless Communications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11456960
- Published: 2026-03-27

Abstract:

The evolution towards sixth-generation (6G) wireless communication demands antenna technologies that
are highly flexible, energy efficient, and scalable to satisfy the demands of massive connectivity,
ultra-low latency, and dynamic propagation environments. Fluid antenna systems (FAS) have emerged as
a promising solution, offering superior spatial reconfigurability through utilization of a single
radio frequency (RF) chain. By dynamically adapting to channel conditions, FAS supports simplified
hardware architectures, efficient interference suppression, and enhanced user separation, thereby
eliminating the need for complex signal processing methods such as precoding or Successive
Interference Cancellation (SIC). This survey presents a comprehensive review of FAS, starting with a
tutorial-style introduction to its structural fundamentals, core multiple access mechanisms, and
synergy with key 6G enablers including Non-Orthogonal Multiple Access (NOMA), Reconfigurable
Intelligent Surfaces (RIS), Simultaneous Wireless Information and Power Transfer (SWIPT), Artificial
Intelligence (AI) and Terahertz (THz) communication. In addition, it explores fluid material
selection, port selection strategies, and recent advances in Channel State Information (CSI)
acquisition, while providing a cross-layer perspective that links fluid material properties to
communication performance. The transformative potential of FAS is further explored in the context of
Multiple-Input Multiple-Output (MIMO) integration, AI-driven enhancements, and compatibility with
other emerging wireless communication paradigms. The paper concludes by highlighting critical open
challenges and proposing future research directions essential for fully realizing the capabilities
of FAS in next-generation wireless systems.

### C374. Toward Standardization of 6G and NextG: Key Technologies to Enable Fundamental Enhancements

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11456641
- Published: 2026-03-26

Abstract:

Motivated by International Mobile Telecommunications (IMT)-2030, sixth generation (6G) mobile
networks in 3GPP (third-generation partner project) commenced with a workshop in March 2025,
attracting more than 200 contributions and 700 in-person attendances. While the details of 6G study
and the eventual 6G specifications in 3GPP are yet to be developed, there is strong motivation in
3GPP to focus on the fundamental values that 6G may bring, most notably in terms of improving user
experience and the overall network operation, particularly with respect to reducing the total cost
of ownership (TCO). It is evident that there is a strong need to streamline and simplify the 6G
specifications for efficient standardization, implementation, and commercial deployments. For the
services also accommodated by the fifth generation (5G) networks, 6G is expected to provide
meaningful enhancements. That is, instead of simply pushing for even higher envelopes such as peak
data rates, more emphasis will be on improved coverage (especially at the cell edge and for certain
data rates or services), and energy efficiency (for both end devices and networks) using the
existing and new spectrum. Moreover, 6G is expected to support new services, with artificial
intelligence (AI) and sensing as two primary examples. In this article, we provide a tutorial on the
key technologies driving fundamental enhancements for the standardization of 6G and beyond, covering
the necessary co-existence between 5G and 6G for smooth migration, AI-native radio access network
(RAN), multiple-input-multiple-out (MIMO), sustainable operation with increased energy efficiency,
coverage enhancements involving both terrestrial and non-terrestrial networks (NTN), integrated
sensing and communication (ISAC), diverse device types including the low-end back-scattering based
ambient internet of things (IoT) devices, and native support of NTN. We conclude this article by
pointing out several key challenges and opportunities towards standardization of 6G and beyond.

### C375. Secure Communications, Sensing, and Computing Toward Next-Generation Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11456831
- Published: 2026-03-26

Abstract:

Next-generation wireless networks are progressing beyond conventional connectivity to incorporate
emerging sensing and computing capabilities. This convergence gives rise to integrated systems that
enable not only uninterrupted communication, but also environmental awareness, intelligent decision-
making, and novel applications that take advantage of these combined features. At the same time,
this integration brings substantial security challenges. As computing, sensing, and communication
become more tightly intertwined, the overall complexity of the system increases, creating new
vulnerabilities and expanding the attack surface. The widespread deployment of data-heavy artificial
intelligence applications further amplifies concerns regarding data security and privacy. This paper
presents a comprehensive survey of security and privacy threats, along with potential
countermeasures, in integrated wireless systems. We first review physical-layer security techniques
for communication networks, and then investigate the security and privacy implications of semantic
and pragmatic communications and their associated cross-layer design methodologies. For sensing
functionalities, we pinpoint security and privacy risks at the levels of signal sources, propagation
channels, and sensing targets, and summarize state-of-the-art defense strategies for each. The
growing computational requirements of these applications drive the need for distributed computing
over the network, which introduces additional risks such as data leakage, weak authentication, and
multiple points of failure. We subsequently discuss secure coded computing approaches that can help
overcome several of these challenges. Finally, we introduce unified security frameworks tailored to
integrated communication–sensing–computing architectures, offering an end-to-end perspective on
protecting future wireless systems.

### C376. Channel Estimation for 6G Near-Field Wireless Communications: A Comprehensive Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11454539
- Published: 2026-03-23

Abstract:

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

### C377. Space Cloud Networks: Technologies, Architectures, and Key Enablers

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11449582
- Published: 2026-03-20

Abstract:

The rapid growth of artificial intelligence models and global computing demands has placed an
unsustainable burden on ground-based data centers, exacerbating energy consumption and environmental
concerns. Simultaneously, emerging space-based infrastructures face stringent real-time processing
requirements, while underserved regions experience persistent connectivity gaps. To address these
challenges, we propose a space cloud network powered by space-based data centers interconnected
through high-speed laser links. We present a three-layer architecture comprising cloud, access, and
user layers and analyze the strengths and limitations of different orbits and configurations. We
advocate for a multi-layer heterogeneous fusion network that leverages dawn-dusk and inclined orbits
to balance performance, latency, and coverage. Additionally, we identify key enabling technologies,
including space cloud operating systems, file systems, network management, and network security.
This work presents a comprehensive framework for establishing the space cloud network, aiming to
enhance global connectivity and computational efficiency.

### C378. Delay-Augmented Stacked Intelligent Metasurfaces: Potential, Challenges, and Opportunities

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11440326
- Published: 2026-03-18

Abstract:

Stacked intelligent metasurfaces (SIM)s have been proposed recently as an enabling technology for
Holographic Multiple Input Multiple Output (HMIMO) and Ultra-massive MIMO (umMIMO) technologies.
Their utility can extend beyond spatial wave-domain processing of signals if they are enhanced with
strategically-tuned symbol-duration level delays to enable temporal processing as well. In this
work, we introduce the idea of a delay-augmented SIM (DA-SIM). We shed light on the feasibility of
realizing delay units in an SIM. Then, we discuss the relevance of the proposed DA-SIM and present a
use case that illustrates its potential, wherein the DA-SIM serves as an analog equalizer that aids
in eliminating multi-path-induced inter-symbol-interference (ISI). We show how the number of
elements and layers affect the equalization process using the bit error rate (BER) as a metric, and
demonstrate the potential of the DA-SIM in equalization via comparing with digital equalizers as a
benchmark. Finally, we present opportunities and future research directions that can be undertaken
to bring this idea to fruition.

### C379. Vehicular Wireless Positioning: A Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11435359
- Published: 2026-03-16

Abstract:

The rapid advancement of connected and autonomous vehicles has driven a growing demand for precise
and reliable positioning systems capable of operating in complex environments. Meeting these demands
requires an integrated approach that combines multiple positioning technologies, including wireless-
based systems, perception-based technologies, and motion-based sensors. This paper presents a
comprehensive survey of wireless-based positioning for vehicular applications, with a focus on
satellite-based positioning (such as global navigation satellite systems (GNSS) and low-Earth-orbit
(LEO) satellites), cellular-based positioning (5G and beyond), and IEEE-based technologies
(including Wi-Fi, ultrawideband (UWB), Bluetooth, and vehicle-to-vehicle (V2V) communications).
First, the survey reviews a wide range of vehicular positioning use cases, outlining their specific
performance requirements. Next, it explores the historical development, standardization, and
evolution of each wireless positioning technology, providing an in-depth categorization of existing
positioning solutions and algorithms, and identifying open challenges and contemporary trends.
Finally, the paper examines sensor fusion techniques that integrate these wireless systems with
onboard perception and motion sensors to enhance positioning accuracy and resilience in real-world
conditions. This survey thus offers a holistic perspective on the historical foundations, current
advancements, and future directions of wireless-based positioning for vehicular applications,
addressing a critical gap in the literature.

### C380. Generalized Pinching-Antenna Systems: A Tutorial on Principles, Design Strategies, and Future Directions

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11434944
- Published: 2026-03-16

Abstract:

Pinching-antenna systems have emerged as a novel and transformative flexible-antenna architecture
for next-generation wireless networks. They offer unprecedented flexibility and spatial
reconfigurability by enabling dynamic positioning and activation of radiating elements along a
signal-guiding medium (e.g., dielectric waveguide), which is not possible with conventional fixed
antenna systems. In this paper, we introduce the concept of generalized pinching antenna systems,
which retain the core principle of creating localized radiation points on demand, but can be
physically realized with a variety of technologies. These include implementations based on
dielectric waveguides, leaky coaxial cables, surface-wave guiding structures, and other types of
media, employing different feeding methods and activation mechanisms (e.g., mechanical, electronic,
or hybrid). Despite differences in their physical realizations, they all share the same inherent
ability to form, reposition, or deactivate radiation sites as needed, enabling user-centric and
dynamic coverage. We first describe the underlying physical mechanisms of representative generalized
pinching-antenna realizations and their associated wireless channel models, highlighting their
unique propagation and reconfigurability characteristics compared with conventional antennas. Then,
using dielectric waveguide-based pinching antennas as primary examples, we review several
representative pinching-antenna system architectures, ranging from single- to multiple-waveguide
configurations, and discuss advanced design strategies tailored to these flexible deployments.
Furthermore, we examine their integration with emerging wireless technologies to enable synergistic,
user-centric solutions. Finally, we identify key open research challenges and outline future
directions, charting a pathway toward the deployment of generalized pinching antennas in next-
generation wireless networks.

### C381. Intrusion Detection and Prevention for Intra- and Inter-Vehicle Networks: A Comprehensive Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11435268
- Published: 2026-03-16

Abstract:

The security of intra- and inter-vehicle networks relies heavily on the implementation of intrusion
detection systems (IDS) and intrusion prevention systems (IPS). These crucial technologies serve as
the primary defence mechanisms against cyber threats, continuously monitoring and mitigating
malicious activities within vehicles and across interconnected vehicular networks to ensure secure
and reliable communication. This survey examines research works of IDS and IPS for intra- and inter-
vehicle networks from 2020 to 2025, introducing an innovative taxonomy. This study analyzes various
intrusion detection and prevention strategies, as well as attack surfaces, scenarios, and benchmark
datasets for intra- and inter-vehicle networks. Furthermore, this paper emphasizes the necessity of
collaborative IDS/IPS for both intra- and inter-vehicle networks and discuses directions for future
research in this field.

### C382. Reconfigurable Antennas for Next-Generation Mobile Communication Networks: A Comprehensive Survey and Tutorial

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11433651
- Published: 2026-03-13

Abstract:

The transition to next-generation mobile communication networks, particularly 6G, demands advanced
technologies to meet the requirements for ultra-reliable, low-latency communication, massive
connectivity, and intelligent applications. Reconfigurable antennas (RAs) play a crucial role in
achieving these objectives by enabling dynamic adjustments to the radio frequency (RF)
characteristics of antennas, such as gain, radiation pattern, impedance, and polarization. Unlike
traditional fixed-position antennas, RAs can alter both their radiation patterns and positions,
offering flexibility in response to varying communication environments. This paper presents a
comprehensive survey and tutorial on RAs, with a focus on fluid antennas (FAs), movable antennas
(MAs), pinching antennas (PAs), and reconfigurable holographic antennas (RHAs), examining their
potential in next-generation mobile networks. We explore the channel modelling and estimation,
performance analysis, resource allocation strategies, and their synergy with other emerging wireless
technologies for each type of RA. Finally, we provide a comparative analysis of different RAs and
discuss the open challenges and future research directions, offering insights and guidance for
future investigations in the exciting research area.

### C383. Multibeam High Throughput Satellite: Hardware Foundation, Resource Allocation, and Precoding

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11433662
- Published: 2026-03-13

Abstract:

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

### C384. Multi-Satellite Collaborations: Conception, Merits, Mechanisms, and Prospects

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11432959
- Published: 2026-03-12

Abstract:

As tasks become more diverse and business volume surges in satellite communication scenarios,
improving the performance and coordination capabilities of satellite communication systems has
become crucial. Satellite communications (SatComs) are characterized by specialized tasks, orbital
operation, extensive coverage, and complex link environments. However, relying on a single satellite
can introduce performance bottlenecks and coverage blind spots. To address these limitations, this
paper explores multi-satellite collaboration (MSC) within space information networks. MSC defined as
the coordinated operation of two or more satellites within a given spatiotemporal region, with or
without ground node assistance, has therefore emerged as a trans-formative paradigm to jointly
accomplish specific missions. First, we analyze the applicability boundaries of single-satellite and
MSC modes, highlighting the intrinsic advantages of collaborative architectures for coverage
enhancement and resilience. Then, we comprehensively review key enabling technologies for
collaboration across various orbital scenarios, including intra-orbit and inter-orbit, as well as
network formation and topology construction, signal level, access level, link level, routing level,
and transmission resource allocation. We also discuss how emerging technologies, such as artificial
intelligence and cross-domain integration, can improve MSC performance. The paper aims to provide
theoretical References and technical directions for designing and optimizing future efficient and
intelligent MSC systems.

### C385. A Survey on Reconfigurable Intelligent Surface-Assisted Optical Wireless Communications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11428181
- Published: 2026-03-10

Abstract:

Reconfigurable intelligent surfaces (RISs) have attracted significant interest in recent years,
primarily due to their ability to dynamically manipulate the propagation characteristics of the
electromagnetic environment. By intelligently adjusting the phase, amplitude, or polarization of
incident signals, RISs can enhance signal coverage, mitigate interference, and improve link
reliability, offering a low-cost and energy-efficient solution for next-generation wireless
communication systems. While RIS technologies have been widely explored in radio frequency bands
such as sub-6 GHz, millimeter wave (mmWave), and terahertz (THz), their application to the optical
domain—encompassing free-space optical communication (FSOC) and visible light communication (VLC)—is
a relatively recent development. Optical wireless communication (OWC) leverages the unlicensed
optical spectrum to deliver high-capacity wireless links. However, FSOC systems exhibit significant
vulnerability to line-of-sight (LoS) blockage. Although VLC systems are more resilient to non-line-
of-sight (NLoS) conditions, they still experience performance degradation in shadowed environments.
As an emerging class of optical communication devices, optical reconfigurable intelligent surfaces
(ORISs) have the ability to control essential characteristics of optical beams. and offer a
promising approach to enhance signal robustness and coverage by enabling dynamic beam control and
path reconfiguration. In this paper, we provide a comprehensive overview of the state-of-the-art in
ORISs, categorizing them into mirror-based, meta-surface-based, and simultaneous transmission and
reflection (STAR)-based structures. We highlight the distinct characteristics of ORIS deployment in
key OWC subset technologies, i.e., FSOC and VLC. For both, we review classical channel models and
discuss their extension to ORIS-assisted scenarios, identifying open challenges in channel modeling.
We emphasize the pivotal role of transceiver architecture—whether based on intensity
modulation/direct detection (IM/DD) or coherent modulation/coherent detection (CM/CD)—as it dictates
the exploitable signal dimensions. Accordingly, we classify existing studies based on transceiver
type and analyze how ORISs can be leveraged to enhance system performance. This taxonomy provides
insight into the capabilities and limitations of ORIS integration across different OWC
configurations. Finally, we outline several promising research directions and identify key open
challenges for future work.

### C386. A Unified Multicarrier Waveform Framework for Next-Generation Wireless Networks: Principles, Performance, and Challenges

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11428186
- Published: 2026-03-10

Abstract:

Next-generation wireless networks require enhanced flexibility, efficiency, and reliability in
physical layer waveform design to address the challenges posed by heterogeneous channel conditions
and stringent quality-of-service demands. To this end, this paper proposes a unified multicarrier
waveform framework that provides a systematic characterization and practical implementation
guidelines to facilitate waveform selection for the sixth-generation (6G) mobile networks and
beyond. We commence by examining the design principles of the state-of-the-art waveforms, which are
categorized into one-dimensional modulation waveforms (e.g., orthogonal frequency division
multiplexing (OFDM) and affine frequency division multiplexing (AFDM)) and two-dimensional
modulation waveforms (e.g., orthogonal time frequency space (OTFS)). Their inherent resilience
against various channel-induced interference is further studied, revealing their distinct
suitability in diverse channel conditions. Furthermore, an in-depth performance analysis is
presented by comparing their key performance indicators (KPIs), followed by an extensive exploration
of these advanced waveforms in various applications. Consequently, this work aims to serve as a
pivotal reference for waveform adoption in future 6G standardization and network deployment.

### C387. Exploring Scientific Principles and Laws of Artificial Intelligence, World Model, and Artificial General Intelligence (AGI) in Future Intelligence Networking: Paradigms, Architectures, and Innovations

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11428170
- Published: 2026-03-10

Abstract:

Intelligence Networking (IN) is an emerging paradigm that seeks to embed intelligence into every
layer of the network, enabling intelligent decision-making and service delivery to be as seamless
and efficient as accessing conventional information. This survey offers a comprehensive overview of
IN, focusing on its evolution, foundational technologies, architectural frameworks, core
applications, and theoretical underpinnings of intelligence. It aims to serve as a valuable
reference for researchers exploring the principles, structures, and mathematical modeling of IN. We
begin by tracing the evolution of networking paradigms to highlight the growing interdependence
between networking and intelligence, establishing the basic logic for IN’s emergence. We then
introduce a layered IN architecture and analyze enabling technologies and applications across each
layer. In addition, we explore the definition of intelligence within the context of networking,
discuss relevant world models, analyze first principles derived from this definition, and explore
the intrinsic connections between network intelligence and Artificial General Intelligence (AGI).
The survey concludes with a discussion of future research directions.

### C388. Semantic and Goal-Oriented Wireless Network Coverage: The Area of Effectiveness

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11424369
- Published: 2026-03-06

Abstract:

Assessing wireless coverage is a fundamental task for public network operators and private
deployments. Coverage maps are usually built through ray tracing techniques and/or channel
measurements that can consequently be translated into network key performance indicators, such as
capacity or throughput. However, next generation networks (e.g., 6G) typically involve beyond
communication resources, towards services that require data transmission, but also processing (local
and remote) to perform complex decision making in real time, with the best balance between
performance, energy consumption, material waste, and privacy. In this article, we introduce the
novel concept of Area of Effectiveness, which goes beyond the legacy notion of coverage, towards one
that takes into account the capability of the network to offer edge Artificial Intelligence-related
computation. We will show that radio coverage is a poor indicator of real system performance,
depending on the application and the computing capabilities of network and devices. This opens new
challenges in network planning, but also resource orchestration during operation to achieve the
specific goal of communication.

### C389. A Survey on Wi-Fi Sensing Generalizability: Taxonomy, Techniques, Datasets, and Future Research Prospects

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11421930
- Published: 2026-03-05

Abstract:

Wi-Fi sensing has emerged as a powerful non-intrusive technology for recognizing human activities,
monitoring vital signs, and enabling context-aware applications using commercial wireless devices.
However, the performance of Wi-Fi sensing often degrades when applied to new users, devices, or
environments due to significant domain shifts. To address this challenge, researchers have proposed
a wide range of generalization techniques aimed at enhancing the robustness and adaptability of Wi-
Fi sensing systems. In this survey, we provide a comprehensive and structured review of over 200
papers published since 2015, categorizing them according to the Wi-Fi sensing pipeline: experimental
setup, signal preprocessing, feature learning, and model deployment. We analyze key techniques,
including signal preprocessing, domain adaptation, meta-learning, metric learning, data
augmentation, cross-modal alignment, federated learning, and continual learning. Furthermore, we
summarize publicly available datasets across various tasks, such as activity recognition, user
identification, indoor localization, and pose estimation, and provide insights into their domain
diversity. We also discuss emerging trends and future directions, including large-scale pretraining,
integration with multimodal foundation models, and continual deployment. To foster community
collaboration, we introduce the Sensing Dataset Platform (SDP) (http://www.sdp8.org/) for sharing
datasets and models. This survey aims to serve as a valuable reference and practical guide for
researchers and practitioners dedicated to improving the generalizability of Wi-Fi sensing systems.
Notably, while this paper focuses on Wi-Fi sensing, it is important to emphasize that the
methodologies discussed in the feature learning and model deployment stages, e.g., domain alignment,
metric learning, meta-learning, federated learning, and continual learning, are equally applicable
to a broader range of wireless sensing generalization challenges, such as those encountered in
millimeter radar-based human sensing. Given the rapid evolution of this field, we will continuously
maintain and update relevant resources at https://github.com/aiotgroup/awesome-wireless-sensing-
generalization

### C390. Generative Diffusion Models for Wireless Networks: Fundamental, Architecture, and State-of-the-Art

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11421927
- Published: 2026-03-05

Abstract:

With the rapid development of Generative Artificial Intelligence (GAI) technology, Generative
Diffusion Models (GDMs) have shown significant empowerment potential in the field of wireless
networks due to advantages, such as noise resistance, training stability, controllability, and
multimodal generation. Although there have been multiple studies focusing on GDMs for wireless
networks, there is still a lack of comprehensive reviews on their technological evolution. Motivated
by this, we systematically explore the application of GDMs in wireless networks. Firstly, we
identify the core challenges of wireless networks and argue why GDMs are uniquely suited to address
them. We then introduce the mathematical principles of GDMs and representative models. Furthermore,
we organize our comprehensive review through a structured taxonomy that categorizes GDM-based
schemes into the sensing, transmission, and Applications, complemented by a security plane. For each
representative scheme, we analyze its innovative points, the role of GDMs, strengths, and
weaknesses. Ultimately, we extract key challenges and provide potential solutions, with the aim of
providing directional guidance for future research in this field.

### C391. “X of Information” Continuum: A Survey on AI-Driven Multi-Dimensional Metrics for Next-Generation Networked Systems

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11421338
- Published: 2026-03-04

Abstract:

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

### C392. Reliability and Availability in Virtualized Networks: A Survey on Standards, Modeling Approaches, and Research Challenges

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11418773
- Published: 2026-03-03

Abstract:

Virtualized networks are built on the principle of replacing bulky and rather static hardware-based
functions with software-based, virtualized instances of those functions, enabling more agile and
cost-effective communication infrastructures. However, this shift brings new challenges for ensuring
reliability and availability due to increased dependencies among system components introduced by
virtualization technologies. Reliability, i.e., the ability of a system to perform regularly under
specified conditions, and availability, i.e., the probability of a system of being ready to use, are
critical requirements that must be guaranteed to maintain seamless network operations. Accurate
modeling of these aspects is crucial for designing robust, fault-tolerant virtualized systems that
can withstand service disruptions, ensuring continuous user access. Accordingly, this survey focuses
on reliability and availability attributes of virtualized networks from a modeling perspective. We
first introduce the Network Function Virtualization (NFV) architecture and relevant definitions,
followed by a review of the European Telecommunications Standards Institute (ETSI) standardization
efforts. We then explore key modeling formalisms and illustrate their use in characterizing failure
and repair behaviors. A survey of related literature and supporting software tools is provided,
along with a discussion on lessons learned and open research challenges to guide future work in
designing fault-tolerant NFV systems.

### C393. Edge-Cloud Collaborative Computing on Distributed Intelligence and Model Optimization: A Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11417814
- Published: 2026-03-02

Abstract:

Edge-cloud collaborative computing (ECCC) has emerged as a pivotal paradigm for addressing the
computational demands of modern intelligent applications, integrating cloud resources with edge
devices to enable efficient, low-latency processing across distributed communication networks.
Recent advancements in AI, particularly deep learning and large language models (LLMs), have
dramatically enhanced the capabilities of these networked systems, yet introduce significant
challenges in model deployment, network resource management, and cross-layer optimization. In this
survey, we comprehensively examine the intersection of distributed intelligence and model
optimization within edge-cloud environments, providing a structured tutorial on fundamental
architectures, communication protocols, and network-aware computing frameworks. Additionally, we
systematically analyze model optimization approaches, including compression, adaptation, and neural
architecture search, alongside AI-driven resource management strategies that balance performance,
energy efficiency, and communication overhead across heterogeneous networks. We further explore
critical aspects of privacy protection and security enhancement within ECCC systems and examine
practical deployments through diverse networked applications, spanning autonomous driving,
healthcare, and industrial automation. Performance analysis and benchmarking techniques are also
thoroughly explored to establish evaluation standards for these complex distributed systems.
Furthermore, the review identifies critical research directions including LLMs deployment, 6G
integration, neuromorphic computing, and quantum computing, offering a roadmap for addressing
persistent challenges in heterogeneity management, real-time processing, and scalability. By
bridging theoretical advancements in communications with practical deployments, this survey offers
researchers and practitioners a holistic perspective on leveraging AI to optimize distributed
computing environments over next-generation communication networks, fostering innovation in
intelligent networked systems.

### C394. Security and Privacy in O-RAN for 6G: A Comprehensive Review of Threats and Mitigation Approaches

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11418661
- Published: 2026-03-02

Abstract:

Open Radio Access Network (O-RAN) is a major advancement in the telecommunications field, providing
standardized interfaces that promote interoperability between different vendors’ technologies,
thereby enhancing network flexibility and reducing operational expenses. By leveraging cutting-edge
developments in network virtualization and artificial intelligence, O-RAN enhances operational
efficiency and stimulates innovation within an open ecosystem. In the context of 6G, the potential
capabilities of O-RAN have been significantly expanded, enabling ultra-reliable low-latency
communication, terabit-level data rates, and seamless integration of terrestrial and non-terrestrial
networks. Despite these benefits, its open architecture paradigm also brings critical security and
privacy challenges, which, if not addressed, could compromise network integrity and data
confidentiality. This paper conducts a comprehensive investigation into the security vulnerabilities
and privacy issues associated with the O-RAN architecture in the context of the evolving 6G
landscape, systematically categorizing fundamental vulnerabilities, meticulously examining potential
attack vectors, and assessing current and future threats. In addition, this study also examines the
existing and emerging security mechanisms of O-RAN and reviews the ongoing standardization
activities aimed at strengthening the O-RAN security framework.

### C395. Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11414103
- Published: 2026-02-26

Abstract:

The sixth-generation wireless communications (6G) is often labeled as “connected intelligence”.
Radio sensing, aligned with machine learning (ML) and artificial intelligence (AI), promises, among
other benefits, breakthroughs in the system’s ability to perceive the environment and effectively
utilize this awareness. This article offers a panoramic view of radio sensing by unifying physical
object sensing and spectrum sensing. To this end, while staying in the framework of integrated
sensing and communication (ISAC), we expand the term “sensing” from radar, via spectrum sensing, to
miscellaneous applications of radio sensing like non-cooperative transmitter localization. We
formulate the problems, explain the state-of-the-art approaches, and detail AI-based techniques to
tackle various objectives in the context of wireless sensing. Finally, we discuss the potential
integration of various radio sensing functions into a common AI-enhanced framework, emphasizing the
possible benefits and the challenges to overcome. In addition to the tutorial-style core of this
work based on direct authors’ involvement in 6G research problems, we review the related literature,
and provide both a good start for those entering this field of research, and a topical overview for
a general reader with a background in wireless communications.

### C396. Energy-Aware Collaborative Perception in HetVNets: Balancing Accuracy and Sustainability

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11413841
- Published: 2026-02-25

Abstract:

Environmental perception is essential for autonomous vehicles. Collaborative perception, supported
by vehicular communication technologies like C-V2X, aggregates data from nearby sensors to extend
sensing range and improve decision accuracy. However, it raises communication overhead and
computational energy because vehicles process more data than their own sensor input. The issue is
exacerbated in heterogeneous vehicular networks (HetVNets). Our measurements show that, under equal
workloads, low-capability vehicles incur 10% higher computational latency and energy, resulting in a
lower energy-to-accuracy gain ratio and a higher marginal cost than high-capability peers. In
reality, users prioritize driving range over marginal accuracy gains. We therefore advocate that
collaborative perception should move beyond pure accuracy maximization to include user-centric
sustainability goals. We present GreenFusion, an energy-aware collaborative perception scheme that
embeds explicit sustainability and fairness metrics. GreenFusion adapts each vehicle's engagement
and role according to information value and capability, enabling selective sharing of noteworthy
data. In evaluations, GreenFusion maintains perception performance while reducing energy consumption
for low-capability vehicles by 81.0% and 31.5% on average compared with fully connected and
information-adaptive centralized baselines, respectively. In a typical driving scenario, these
savings correspond to a 65.6% increase in driving range, demonstrating practical sustainability
benefits without sacrificing perception. GreenFusion reframes collaborative perception from an
accuracy-only objective to a balanced accuracy-energy strategy, fostering a more sustainable,
practical vehicular networking framework that improves resilience, longevity, and user experience.

### C397. A Tutorial on AI-Empowered Integrated Sensing and Communications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11407954
- Published: 2026-02-23

Abstract:

Integrating sensing and communication (ISAC) can help overcome the challenges of limited spectrum
and expensive hardware, leading to improved energy and cost efficiency. While full cooperation
between sensing and communication can result in significant performance gains, achieving optimal
performance requires efficient designs of unified waveforms and beamformers for joint sensing and
communication. Sophisticated statistical signal processing and multi-objective optimization
techniques are necessary to balance the competing design requirements of joint sensing and
communication tasks. As model-based approaches can be suboptimal or too complex, deep learning
offers a powerful data-driven alternative, especially when optimal algorithms are unknown or
impractical for real-time use. Unified waveform and beamformer design problems for ISAC fall into
this category, where fundamental design trade-offs exist between sensing and communication
performance metrics, and the underlying models may be inadequate or incomplete. This tutorial paper
explores the application of artificial intelligence (AI) to enhance efficiency or reduce complexity
in ISAC designs. We emphasize the integration benefits through AI-driven ISAC designs, prioritizing
the development of unified waveforms, constellations, and beamforming strategies for both sensing
and communication. To illustrate the practical potential of AI-driven ISAC, we present three case
studies on waveform, beamforming, and constellation design, demonstrating how unsupervised learning
and neural network–based optimization can effectively balance performance, complexity, and
implementation constraints.

### C398. From Data Mirror to Smart Copilot: A Survey on NextG Semantic Communication for Propelling Digital Twin World Into Cognitive Stage

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11397356
- Published: 2026-02-16

Abstract:

The revolution of information technologies is blurring the boundary between physical and virtual
worlds, with digital twin (DT) at the forefront of this transformation. Meanwhile, DT is evolving
from offering simple data mirrors to smart copilots, capable of understanding users’ intents and
proactively providing profound insights. This ushers in the pivotal cognitive stage of the DT, where
humans or embodied artificial intelligence agents (EAIs) can obtain cognitive perceptions within the
DT world. Among various issues, in the cognitive stage, establishing strong interactions between the
physical and DT worlds is critical. This paper thus explores the Next-Generation Semantic
Communication (NextG-SemCom), well-suited for this issue, to fully enable the DT world with human-
like cognitive capabilities. NextG-SemCom is envisioned as a cognitive-native paradigm that
leverages Large AI Models (LAMs) as its core engine to perform intent understanding, contextual
planning, and intent-oriented generative extraction. NextG-SemCom establishes a closed cognitive
loop that shifts communication from data-driven to cognitive-driven, thereby not only reducing the
traffic overhead, but also achieving cognitive comprehension of the transmitted information. This
paper provides the first survey of the NextG-SemCom driven DT world, focusing on the advancement,
trend and vision. We start by tracing the evolution of the DT from the initial virtual mapping stage
to the current cognitive stage, and detail the distinguishing features of NextG-SemCom. We then
present a holistic framework of cognitive interactions in the DT world, analyzing its core
components, including the NextG-SemCom codec and network management, along with its design
requirements and challenges. Furthermore, we discuss potential applications across a spectrum of
human-human, human-EAI, and EAI-EAI interactive scenarios. Finally, we outline future research
directions to provide a roadmap and inspire further studies in this promising field.

### C399. Federated Learning for 6G Security: A Survey on Threats, Solutions, and Research Directions

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11389802
- Published: 2026-02-10

Abstract:

The Sixth-Generation (6G) are already in the horizon, owing to advents of communication technologies
towards enabling intelligent applications and services. Federated Learning (FL) is a distributed
Artificial Intelligence (AI) technology that underpins 6G communication technologies and
applications. Interestingly, FL is also a promising contender to enhance 6G security. This paper
presents a comprehensive and up-to-date review of FL-enabled 6G security. The paper explores
security threats in FL for 6G, threats in FL for 6G, and threats shared across FL and 6G.
Subsequently, how FL can be utilized to strengthen 6G security in the Radio Access Network (RAN),
Open RAN (O-RAN), network edge, and network orchestration and core is presented. In addition, FL is
for 6G application and service security across various emerging applications, ranging from Connected
Autonomous Vehicles (CAVs) to the envisaged metaverse applications. The paper then consolidates
lessons learned, projects, and proposes future research directions to establish the role of FL in
strengthening 6G security.

### C400. A Survey on Reconfigurable and Movable Antennas for Wireless Communications and Sensing

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11386877
- Published: 2026-02-09

Abstract:

Reconfigurable antennas (RAs) and movable antennas (MAs) have been recognized as promising
technologies to enhance the performance of wireless communication and sensing systems by introducing
additional degrees of freedom (DoFs) in tuning antenna radiation and/or placement. This paradigm
shift from conventional non-reconfigurable/movable antennas offers tremendous new opportunities for
realizing multi-functional, more adaptive, and efficient next-generation wireless networks. In this
paper, we provide a comprehensive survey on the fundamentals, architectures, and applications of
these two emerging antenna technologies. First, we provide a chronological overview of the parallel
historical development of both RA and MA technologies. Next, we review and classify the state-of-
the-art hardware architectures for implementing RAs and MAs, followed by a detailed comparison of
their distinct mechanisms, performance metrics, and functionalities. Subsequently, we focus on
various applications of RAs and MAs in wireless communication systems, analyzing their respective
performance advantages and key design considerations such as mode selection, movement optimization,
and channel acquisition. We also explore the significant roles of RAs and MAs in advancing wireless
sensing and integrated sensing and communication (ISAC). Furthermore, we present numerical
performance comparisons to illustrate the distinct characteristics and complementary advantages of
RA and MA systems. Finally, we outline key challenges and identify promising future research
directions to inspire further innovations in this burgeoning field.

### C401. When Feature Attribution Methods Meet Robust Models: A Survey and Outlook

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11373457
- Published: 2026-02-06

Abstract:

The black-box nature of deep neural networks has motivated the development of explanation methods to
improve model transparency. Among them, feature attribution (FA) is widely adopted for its intuitive
outputs and broad applicability. While FA methods have been extensively evaluated on standard
models, their behavior on adversarially robust models remains unclear. To address this, we present
the first systematic study of FA methods under robust training, focusing on five key properties:
fidelity, stability, conciseness, class sensitivity, and weight sensitivity. Through quantitative
evaluation of six FA methods across four training strategies, i.e., standard training, adversarial
training (AT), adversarial robustness distillation (ARD), and adversarial robustness regularization
(ARR), we reveal several key findings: (1) robustness significantly improves attribution fidelity
and stability; (2) white-box methods yield more concise explanations under AT and ARD; and (3)
robust models reduce class sensitivity and weight sensitivity, indicating a trade-off between
robustness and interpretability. These insights highlight both the benefits and limitations of
applying FA to robust models. We conclude by outlining directions for robustness-aware attribution
techniques and joint training strategies that balance interpretability and security, paving the way
toward trustworthy and explainable artificial intelligence systems.

### C402. Multi-Satellite Cooperative Communications for 6G: Fundamentals, System Design, and Applications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11370831
- Published: 2026-02-03

Abstract:

Recent advances in satellite technologies and non-terrestrial networks have made multi-satellite
cooperative communications a promising approach for enhancing quality of service in satellite
networks. To meet the ever-increasing demands for global coverage, ultra-reliable connectivity, and
low-latency services, cooperation among multiple satellites is a key enabler for overcoming the
limitations of single-satellite service systems. With its growing importance, both applications and
opportunities are simultaneously manifesting. This paper presents a comprehensive survey of research
on multi-satellite cooperative communications. In particular, we first introduce architectures for
multi-satellite cooperative networks, including intra-layer, inter-layer, and cross-layer
architectures. Subsequently, we comprehensively analyze and discuss their operating modes, including
cooperative relaying, coordinated joint transmission, cooperative reception, beamforming, and
cooperative interference management. Additionally, optical inter-satellite links are being
considered for cooperative communications to enhance satellite interoperability. We then introduce
the challenges and corresponding solutions for implementing multi-satellite cooperative
communications. Furthermore, we explore enabling technologies for multi-satellite networks,
including multi-connectivity, cooperative satellite beam-hopping, multi-satellite beamforming,
traffic offloading, and management of satellite topology and constellation graphs. To further
enhance the evaluation of the multi-satellite network, we discuss performance metrics, analysis
tools, optimization methods, and validation. Finally, we outline several compelling research
directions for future multi-satellite cooperative communication networks.

### C403. A Comprehensive Survey of Large AI Models for Future Communications: Foundations, Applications, and Challenges

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11370829
- Published: 2026-02-03

Abstract:

The 6G wireless communications aim to establish an intelligent world of ubiquitous connectivity,
providing an unprecedented communication experience. Large artificial intelligence models (LAMs) are
characterized by significantly larger scales (e.g., billions or trillions of parameters) compared to
typical artificial intelligence (AI) models. LAMs exhibit outstanding cognitive abilities, including
strong generalization capabilities for fine-tuning to downstream tasks, and emergent capabilities to
handle tasks unseen during training. Therefore, LAMs efficiently provide AI services for diverse
communication applications, making them crucial tools for addressing complex challenges in future
wireless communication systems. This study provides a comprehensive review of the foundations,
applications, and challenges of LAMs in communication. First, we introduce the current state of AI-
based communication systems, emphasizing the motivation behind integrating LAMs into communications
and summarizing the key contributions. We then present an overview of the essential concepts of LAMs
in communication. This includes an introduction to the main architectures of LAMs, such as
transformer, diffusion models, and mamba. We also explore the classification of LAMs, including
large language models (LLMs), large vision models (LVMs), large multimodal models (LMMs), and world
models, and examine their potential applications in communication. Additionally, we cover the
training methods and evaluation techniques for LAMs in communication systems. Lastly, we introduce
optimization strategies such as chain of thought (CoT), retrieval augmented generation (RAG), and
agentic systems. Following this, we discuss the research advancements of LAMs across various
communication scenarios, including physical layer design, resource allocation and optimization,
network design and management, edge intelligence, semantic communication, agentic systems, and
emerging applications. Finally, we analyze the major challenges in current research, including the
lack of high-quality and structured communication data, hallucination and limited reasoning in
generative models, poor explainability and adaptability, deployment under resource constraints, as
well as security and privacy risks, and provide insights into potential future directions.

### C404. Agentic Satellite-Augmented Low-Altitude Economy and Terrestrial Networks: A Survey on Generative Approaches

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11370843
- Published: 2026-02-03

Abstract:

The development of satellite-augmented low-altitude economy and terrestrial networks (SLAETNs)
demands intelligent and autonomous systems that can operate reliably across heterogeneous, dynamic,
and mission-critical environments. To address these challenges, this article surveys the state-of-
the-art literature on enabling agentic artificial intelligence (AI), that is, artificial agents
capable of perceiving, reasoning, and acting, through the application of generative AI (GAI) and
large language models (LLMs) in SLAETNs. We begin by introducing the architecture and
characteristics of SLAETNs, analyzing the challenges that arise in integrating satellite, aerial,
and terrestrial components. Then, we present a model-driven foundation by systematically reviewing
five major categories of generative models: variational autoencoders (VAEs), generative adversarial
networks (GANs), generative diffusion models (GDMs), transformer-based models (TBMs), and LLMs.
Moreover, we discuss critical deployment strategies and propose a conceptual framework for deploying
agentic AI in SLAETNs. Building on this foundation, we examine how these models empower agentic
functions across three domains: communication enhancement, security and privacy protection, and
intelligent satellite tasks. Moreover, we present a comprehensive guide to open-source frameworks,
datasets, and simulation platforms, and deliver a case study on agentic network optimization in
SLAETN scenarios. Finally, we outline key future directions for building scalable, adaptive, and
trustworthy generative agents in SLAETNs. This survey aims to provide a unified understanding and
actionable reference for advancing agentic AI in next-generation networks.

### C405. ML-Enabled Open RAN: A Comprehensive Survey of Architectures, Challenges, and Opportunities

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11370849
- Published: 2026-02-03

Abstract:

As wireless communication systems become more advanced, Open Radio Access Networks (O-RAN) stand out
as a notable framework that promotes interoperability and cost-effectiveness. An examination of the
progression of RAN architectures, as well as O-RAN’s underlying principles, reveals the importance
of machine learning (ML) in addressing various challenges, including spectrum management, resource
allocation, and security. Hence, this survey provides a comprehensive overview of the integration of
ML within O-RAN, highlighting its transformative potential in enhancing network performance and
efficiency. This survey aims to describe the current status of ML applications in O-RAN while
indicating possible directions for future research by analyzing existing literature. The findings
aim to assist researchers and stakeholders in formulating optimal service strategies and advancing
the understanding of intelligent wireless networks.

### C406. 6G AI Security: From Fundamentals to Offensive and Defensive Landscape in 6G

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11368903
- Published: 2026-01-30

Abstract:

The sixth generation (6G) of mobile networks presents transformative possibilities but also
introduces significant security challenges. This paper surveys the state-of-the-art in 6G security
from 2020 to 2025, highlighting advancements, challenges, and potential solutions. We distinguish
our survey by offering a comprehensive, cross-layer analysis of the role of artificial intelligence
(AI) in both enabling and threatening 6G security. First, we outline the technological foundations
and core features of 6G and 6G AI, emphasizing their implications for security. We then explore how
AI can be leveraged for both offensive and defensive purposes across the infrastructure, network
service, and application layers. Our study categorizes AI-driven threats and countermeasures and
provides a structured analysis of five key security frameworks. We further examine how quantum-
enhanced technologies contribute to securing AI in 6G environments. Finally, we identify open
research questions and present key lessons learned to guide future research in building resilient
and trustworthy AI-integrated 6G networks.

### C407. ENWAR: A RAG-Empowered Multi-Modal LLM Framework for Wireless Environment Perception

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11368665
- Published: 2026-01-29

Abstract:

Large language models (LLMs) hold significant promise in advancing network management and
orchestration in sixth-generation (6G) and beyond networks. However, existing LLMs are limited in
domain-specific knowledge and their ability to handle multi-modal sensory data, which is critical
for real-time situational awareness in dynamic wireless environments. This article addresses this
gap by introducing Enwar,11Enwar is a common name in Turkic and Arabic cultures, meaning more
enlightened, insightful, and intellectual; herein referring to a multi-modal LLM providing deep
situational and contextual insights into the environment. an ENvironment-aWARe retrieval-augmented
generation (RAG)-empowered multi-modal LLM framework. Enwar seamlessly integrates multi-modal
sensory inputs to perceive, interpret, and cognitively process complex wireless environments to
provide human-interpretable situational awareness. Enwar is evaluated on the global positioning
system (GPS), light detection and ranging (LiDAR) sensors, and camera modality combinations of the
DeepSense6G dataset with state-of-the-art LLMs such as Mistral-7b/8×7b and LLaMa3.1-8/70/405b.
Compared to general and often superficial environmental descriptions of these vanilla LLMs, Enwar
delivers richer spatial analysis, accurately identifies positions, analyzes obstacles, and assesses
line-of-sight (LoS) between vehicles. Results show that Enwar achieves key performance indicators of
up to 70% relevancy, 55% context recall, 80% correctness, and 86% faithfulness, demonstrating its
efficacy in multi-modal perception and interpretation.

### C408. Pivotal AI Paradigms for Satellite Communication Security: From Machine Learning to Large Language Models

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11366860
- Published: 2026-01-28

Abstract:

As satellite communication (SATCOM) networks become increasingly integral to global connectivity,
ensuring their security has emerged as a paramount concern. Among all potential techniques for
protecting SATCOM security, AI-based approaches have emerged as particularly promising. However,
effectively harnessing the diverse spectrum of AI technologies to construct a comprehensive and
intelligent defense system for SATCOM networks remains a non-trivial task. Motivated by the scarcity
of research that systematically analyzes different AI capabilities to address SATCOM security
requirements, this paper aims to fill this gap by providing a holistic set of guidelines for
leveraging AI to enhance security in SATCOM. To achieve this, we first establish a SATCOM threat
model to identify practical security requirements. We then categorize diverse AI models, from
machine learning to large language models, into four pivotal AI paradigms. Building on this, we
conduct an extensive survey of existing AI-driven solutions with detailed analysis of the usage of
different AI paradigms, to distill crucial lessons learned for applying them effectively. Finally,
we summarize open issues and outline the urgent future efforts to advance AI-enhanced SATCOM
security. This survey offers a valuable foundation for the future development of a comprehensive,
defense-in-depth architecture for SATCOM networks.

### C409. Phase Shift Information Compression in IRS-Aided Wireless Systems: Challenges and Opportunities

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11364116
- Published: 2026-01-26

Abstract:

Intelligent reflecting surfaces (IRS) have emerged as a promising technology for future 6G wireless
networks, offering programmable control of the wireless environment by adjusting the phase shifts of
reflecting elements. However, IRS performance depends on accurately configuring the phase shifts of
reflecting elements, which introduces substantial phase shift information (PSI) delivery overhead,
especially in large-scale or rapidly changing environments. This article first introduces the
architecture of IRS-aided systems and highlights real-world use cases where PSI delivery becomes a
critical bottleneck. It then reviews current PSI compression approaches, outlining their limitations
in terms of adaptability and scalability. To address these gaps, we propose a prompt-driven plug-in
module that leverages task-aware prompts to achieve efficient, real-time PSI delivery under diverse
conditions. Simulation results demonstrate improved reconstruction accuracy and robustness compared
with the baseline method. Finally, we discuss open challenges and outline promising directions for
future research.

### C410. AICL: Autonomous Intent-Driven Control Loop to Mitigate Intent Drifts in Software-Defined Networking

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11364115
- Published: 2026-01-26

Abstract:

Intent-driven networks have emerged as a promising paradigm with wide applications to autonomous
networks, which can refine high-level intents into executable network configurations. Current
research primarily focuses on tracking performance indicators to address performance drift, which
prevents networks from achieving expected performance metrics. However, semantic drift, which refers
to the inconsistency between original intents and actual network configurations, is always
overlooked. As a result, underlying configurations may fail to precisely reflect the original
intent. There is a lack of a generic intent full lifecycle management framework to mitigate both
performance and semantic drifts. In this article, we first introduce the Autonomous Intent-driven
Control Loop (AICL) framework to illustrate the control loop design and key functions of intent full
lifecycle management. Then, we present an intent representation and drift formulation to measure the
semantic drift clearly. Our proposed framework ensures performance and semantic consistency through
real-time monitoring and closed-loop validation. Extracting the semantics of network configurations
can seamlessly bridge the gap between declarative intents and underlying policies. Finally, we
demonstrate the feasibility and effectiveness of the AICL framework by conducting experiments in the
software-defined networking environment.

### C411. Deep Reinforcement Learning in Software Defined Networking: A Survey, Research Challenges, and Future Perspectives

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11359682
- Published: 2026-01-21

Abstract:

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

### C412. Distributed Coordination for Heterogeneous Non-Terrestrial Networks

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11346918
- Published: 2026-01-12

Abstract:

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

### C413. Location Security in 5G and Beyond: Potential Threats and Countermeasures

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11346917
- Published: 2026-01-12

Abstract:

The evolution of 5G has enabled highly accurate and low-latency positioning services, fostering
applications across critical sectors such as autonomous vehicles, healthcare, and logistics.
However, while 5G standardization efforts have focused extensively on accuracy, reliability, and
integrity, the security aspects of its positioning technologies remain underexplored. This article
aims to raise awareness of potential threats to 5G positioning systems by highlighting
vulnerabilities within its architectures and localization procedures. We examine attack vectors
originating from both malicious network entities and external adversaries, detailing their potential
to compromise localization accuracy. Through an experimental implementation of a spoofing attack on
positioning reference signal using commercial devices, we demonstrate how such threats can lead to
significant deviations in localization. Finally, we discuss recent advancements in 3GPP standards
addressing positioning integrity and explore emerging research directions for countermeasures to
enhance the resilience and security of 5G location services.

### C414. Disaggregated Architectures and the Redesign of Data Center Ecosystems: Scheduling, Pooling, and Infrastructure Trade-Offs

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11306332
- Published: 2025-12-19

Abstract:

Hardware disaggregation seeks to transform Data Center (DC) resources from traditional server fleets
into unified resource pools. Despite existing challenges that may hinder its full realization,
significant progress has been made in both industry and academia. In this article, we provide an
overview of the motivations and recent advancements in hardware disaggregation. We further discuss
the research challenges and opportunities associated with disaggregated architectures, focusing on
aspects that have received limited attention. We argue that hardware disaggregation has the
potential to reshape the entire DC ecosystem, impacting application design, resource scheduling,
hardware configuration, cooling, and power system optimization. Additionally, we present a numerical
study to illustrate several key aspects of these challenges.

### C415. Direct-to-Cell: A First Look into Starlink's Direct Satellite-to-Device Radio Access Network through Crowdsourced Measurements

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11278574
- Published: 2025-12-04

Abstract:

Low Earth Orbit (LEO) satellite mega-constellations have emerged as a viable access solution for
broadband connectivity in underserved areas. In 2024, Starlink, in partnership with T-Mobile, began
beta testing an SMS-only Supplemental Coverage from Space (SCS) service. This marks the first large-
scale deployment of Direct Satellite-to-Device (DS2D) communications, allowing unmodified
smartphones to connect directly to spaceborne base stations. This article presents the first
measurement study of deployed DS2D technologies. Using crowdsourced mobile network data from the
U.S. between October 2024 and July 2025, we provide evidence-based insights into the capabilities,
limitations, and future evolution of DS2D technologies for extending mobile connectivity. We find a
strong correlation between the number of satellites deployed, the number of unique cell identifiers
measured, and the volume of measurements, concentrated in accessible areas with poor terrestrial
network coverage, such as national parks and sparsely populated counties. Stable physical-layer
measurements were observed throughout the period, with a 24-dB lower median RSRP and a 3-dB higher
RSRQ compared to terrestrial networks, reflecting the SMS-only usage of the DS2D network during this
period. Based on the SINR measurements collected, we estimate the expected performance of the
announced DS2D mobile data service to be around 3 Mb/s per beam in outdoor conditions. We also
discuss strategies to expand this capacity up to 18 Mb/s in the future, depending on key regulatory
and business decisions, including allowable out-of-band emissions, permitted number of satellites,
and availability of spectrum and orbital resources.

### C416. On-Board Core Network for STIN System, Challenges, Application Paradigms and Enabling Technologies

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11251131
- Published: 2025-11-17

Abstract:

Integrating Non-Terrestrial Networks (NTN) into future communication systems is hindered by the
limitations of traditional satellite architectures in terms of design rigidity, autonomous network
management, and mobility management. To address these challenges, this article proposes a
comprehensive On-Board Core Network (OBCN) framework. Leveraging a cluster-based architecture
enabled by Software-Defined Networking (SDN) and Network Functions Virtualization (NFV), our
framework incorporates a Network Function Chain (NFC) method for autonomous networking and a
stateless Satellite Live Migration (SLM) mechanism for enhanced mobility management. The feasibility
and performance of the framework were validated on a hardware-in-the-loop (HIL) testbed emulating a
compute-constrained satellite environment. Experimental results demonstrate rapid automated network
deployment via NFC in approximately 23 seconds and highly efficient user context migration and
service restoration via SLM, which adds only about 1 second of overhead for 1000 users. This work
provides a validated engineering blueprint for future Satellite-Terrestrial Integrated Networks
(STINs), confirming that an autonomous, fully-featured OBCN is a feasible engineering reality. This
advancement enables enhanced service continuity, ubiquity, and scalability.
