# Paper Candidate Digest - 2026-07-27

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

- Candidates: 240
- Lookback days preference: 14

### C1. Randomized DFT Spread Spectrally Efficient Frequency Division Multiplexing

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11622694
- Published: 2026-07-23

Abstract:

This paper proposes a novel randomized discrete Fourier transform spread spectrally efficient
frequency division multiplexing (RDFT-s-SEFDM) system, which employs an expectation propagation
(EP)-based detection algorithm to achieve superior detection performance. Randomized discrete
Fourier transform (DFT) spreading is introduced to improve the performance of the EP-based algorithm
even under significant bandwidth compression. The simulation results demonstrate that the proposed
RDFT-s-SEFDM system achieves superior bit error rate (BER) performance compared to conventional
SEFDM in additive white Gaussian noise (AWGN). In addition, the proposed system exhibits robustness
against multipath frequency-selective fading channels by exploiting spreading and diversity gain,
making it suitable for wireless channels with large delay spreads.

### C2. A MIMO-Aided Semantic Covert Communication Approach Using Excess Distortion Exponent Optimization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11622693
- Published: 2026-07-23

Abstract:

Semantic communication (SemCom) is envisioned as a promising paradigm for realizing efficient and
intelligent connectivity in future wireless networks. However, the open nature of wireless channels
poses significant security risks. In this paper, we propose a novel multiple-input multiple-output
(MIMO) semantic covert communication system assisted by spatial modulation (SM) to improve both
security and transmission efficiency. First, we propose a novel scheme where a subset of transmit
antennas is selected to convey covert semantic information, and the remainder transmits artificial
noise (AN) to confuse the eavesdropper. Moreover, a closed-form lower bound of the optimal detection
error probability is derived based on the Kullback-Leibler divergence, which serves as the
covertness constraint for the formulated optimization problem. Simultaneously, the differentiable
lower bounds on the semantic excess distortion exponents, which indicate the probabilities of
exceeding the semantic distortion limit, are derived. With the derived bounds, we develop an
adaptive RoPE-Hierarchical Transformer network and a semantic-guided SM algorithm to improve the
performance of the SemCom and design an end-to-end loss function to optimize the joint semantic-
covert performance. Numerical and simulation results demonstrate that the proposed system achieves
20% higher semantic similarity and 15% higher covert semantic rate compared to state-of-the-art
SemCom methods, particularly under strict covertness constraints.

### C3. LiTCom: A Lightweight Transmitter and Inference-Capable Receiver Framework for 6G Uplink

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11622687
- Published: 2026-07-23

Abstract:

This paper introduces LiTCom, a lightweight transmitter and inference-capable receiver framework,
designed to enable robust 6G uplink communication under low signal-to-noise (SNR) conditions. It
embraces the resource asymmetry between edge devices and the network infrastructure. LiTCom
simplifies transmitter design by applying basic low-pass filtering for source coding and minimal
channel coding, significantly reducing the processing complexity. The receiver employs large-scale
generative artificial intelligence (GenAI) models to infer high semantic-fidelity content from
highly distorted and degraded signals beyond traditional decoding capabilities. Furthermore,
efficient power allocation strategies are developed by exploiting data importance to improve system
performance, which is measured by the introduced quality of experience (QoE) metric. Simulation
results validate the effectiveness of the proposed LiTCom framework and the lightweight coding
design. Compared with the 5G NR-like baseline (using JPEG source coding and LDPC channel coding) and
the Deep-JSCC baseline, LiTCom achieves SNR gains up to 8 dB and 2.5 dB, respectively, while
reducing over 95% transmitter-side computations.

### C4. Rate-Splitting for SIM-Enhanced Cell-Free Massive MIMO in High Speed Railway Scenarios

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11618418
- Published: 2026-07-22

Abstract:

To address the interference issues caused by channel aging in high-speed railway (HSR)
communications and further reduce the signal processing latency to meet the ultra-low latency
requirements of accelerating HSR speed, considering the native electromagnetic signal processing of
stacked intelligent metasurfaces (SIMs) and the interference cancellation capability of rate-
splitting multiple access (RSMA), we propose a novel RSMA-aided SIM-enhanced cell-free massive MIMO
architecture for HSR train-ground wireless communications. Based on the minimum mean square error
channel estimates, closed-form expressions for the spectral efficiency (SE) are derived for both
perfectly known and unavailable initial line-of-sight (LoS) phase conditions to delineate the
performance bounds of the system. Additionally, to address the challenge of communication quality
degradation caused by high-speed movement, a heuristic algorithm is developed to jointly optimize
the SIM beamforming matrix and the rate-splitting factor, thereby maximizing the sum SE. Moreover,
an access points (APs) selection based scheme on normalized channel estimation is proposed to
improve the scalability of HSR communication system. The simulation results demonstrate the
effectiveness of the proposed joint optimization algorithm. It is also shown that RSMA effectively
mitigates channel aging-induced interference, especially under a perfectly known LoS initial phase,
and that the proposed SIM-enhanced cell-free massive MIMO system, enabled by the beamforming
algorithm, outperforms the conventional system when the initial phase of LoS path is available at
APs.

### C5. Dependability Theory-Based Statistical QoS Provisioning of Fluid Antenna Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11616681
- Published: 2026-07-22

Abstract:

Fluid antenna systems (FAS) have recently emerged as a promising technology for next-generation
wireless networks, offering real-time spatial reconfiguration to enhance reliability, throughput,
and energy efficiency. Nevertheless, existing studies often overlook the temporal dynamics of
channel fading and their implications for mission-critical operations. In this paper, we propose a
dependability-theoretic framework for statistical quality-of-service (QoS) provisioning of FAS under
finite blocklength (FBL) constraints. Specifically, we derive new closed-form expressions for the
level-crossing rate (LCR) and average fade duration (AFD) of an $N$ -port FAS over Nakagami- $m$
fading channels. Leveraging these second-order statistics, we introduce two key dependability
metrics, such as mission reliability and mean time-to-first-failure (MTTFF), to quantify the
probability of uninterrupted operation over a defined mission duration. We further extend the
classical effective capacity (EC) concept to incorporate mission reliability in the FBL regime,
yielding a new performance metric, mission EC (mEC). To capture energy efficiency under bursty
traffic and latency constraints, we also develop the mission effective energy efficiency (mEEE)
metric and formulate its maximisation as a non-convex fractional optimisation problem. This problem
is then solved via a modified Dinkelbach’s method with an embedded line search. Extensive
simulations uncover critical trade-offs among port count, QoS exponent, signal-to-noise ratio, and
mission duration, offering insights for the design of ultra-reliable, low-latency, and energy-
efficient industrial Internet of Things (IIoT) systems.

### C6. Transmission Games in RIS-Aided MIMO Interference Channels With Nonlinear Energy Harvesting

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11618420
- Published: 2026-07-22

Abstract:

This paper proposes game-theoretic transmission strategies for reconfigurable intelligent surface
(RIS)-aided MIMO interference channels with nonlinear RF energy harvesting under imperfect CSI. A
practical sigmoidal energy harvesting model captures rectenna saturation, and a bounded error model
enables robust design against CSI uncertainty of the RIS-cascaded and harvester channels. In the
non-cooperative game, each transmitter’s best response extends multi-level water-filling to
incorporate the RIS-enhanced channels and the nonlinear harvesting constraint; a pure-strategy Nash
equilibrium is shown to exist under perfect harvester CSI, and a sequentially convexified game
handles the imperfect-CSI case. In the cooperative game, the transmitters bargain over a unit-reward
for energy contribution; a rate approximation decomposes the sum-rate maximization into local convex
subproblems solved distributively via dual decomposition, while successive convex approximation
handles the nonlinear constraint and CSI errors. The RIS phase shifts are jointly optimized via
Riemannian conjugate gradient on the unit-modulus manifold. Simulations with up to $N=128$ RIS
elements show that the cooperative game with RIS achieves up to 33% higher sum rate than without RIS
and nearly eliminates the rate–energy harvesting tradeoff, that the nonlinear model avoids the over-
provisioning of the linear model, and that the robust design substantially improves energy
harvesting constraint satisfaction under imperfect CSI.

### C7. Soft-Partition Environment Division Multiple Access via Movable-Signals and Pinching Antennas

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11618929
- Published: 2026-07-22

Abstract:

Environment division multiple access (EDMA) provides a propagation-centric multiple-access framework
for pinching-antenna systems (PASS) by using segmented waveguides and line-of-sight (LoS) blockage
to partition the service area and reduce inter-region interference. Recent PASS–movable-signal (MS)
studies further suggest that carrier-domain actuation can reshape delay-dependent channel responses.
Motivated by these developments, this paper studies segmented PASS–MS–EDMA under explicit LoS+NLoS
propagation. Unlike earlier PASS–MS works that optimize a generic user-channel matrix for fairness,
reliability, beamforming, or sensing, the present work focuses on the EDMA-specific region-to-region
coupling matrix induced by one segment, one feed/RF chain, one active pinching point, and one
scheduled user per region. We adopt a guided-delay plus radiated LoS/NLoS delay-superposition
channel model and show that each diagonal and off-diagonal coupling entry becomes a finite
trigonometric polynomial of the common carrier. This yields a soft-partition interpretation of NLoS
EDMA: PASS shapes a diagonally favored coupling structure, while MS searches the carrier domain for
operating points that reduce cross-region leakage more than they perturb desired in-region links. We
identify the delay-visibility boundary under which MS is ineffective, characterize the diagonal/off-
diagonal carrier-sensitivity asymmetry, and derive leakage valleys and critical carriers from off-
diagonal delay differences. Building on these insights, we develop a two-timescale solver with an
inner scalar-link power update and an outer PASS–MS update using adaptive soft-partition
certification, critical-carrier refinement, and segment-wise proximal geometry ascent. Numerical
results validate the proposed theory under both favorable and weak-asymmetry regimes and show
consistent weighted-sum-rate gains over LoS-only EDMA, fixed-carrier NLoS EDMA, and grid-based
carrier-search baselines.

### C8. 6-D Movable Antenna-Enabled Wideband THz Communications

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11616714
- Published: 2026-07-21

Abstract:

In this paper, we investigate a six-dimensional movable antenna (6DMA)-enabled wideband terahertz
(THz) communication system with sub-connected hybrid beamforming architecture at the base station
(BS). In particular, the three-dimensional (3D) position and 3D rotation of each 6DMA surface can be
flexibly reconfigured to mitigate the beam squint effects instead of introducing costly true-time-
delay devices. We first analyze the normalized array gain in the 6DMA-enabled wideband THz systems
based on the beam squint effects. Then, we formulate a sum-rate maximization problem via jointly
optimizing 3D positions, 3D rotations, and hybrid analog/digital beamforming. To solve the non-
convex problem, an alternating optimization algorithm is developed that decomposes the original
problem into three subproblems, which are solved alternately. Specifically, given the positions and
rotations of 6DMA surfaces, we first reformulate the objective function and design a semidefinite
relaxation-based alternating minimization scheme to obtain the hybrid analog/digital beamforming.
Then, the positions and rotations of the 6DMA surfaces are further optimized through a feasible
gradient descent procedure. The final solutions are obtained by repeating the above procedure until
convergence. Numerical results demonstrate the superior performance of the proposed scheme compared
with conventional fixed-position antenna architectures.

### C9. Large Multimodal Model-Based Environment-Aware Mobility Management

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11614595
- Published: 2026-07-20

Abstract:

Recently, large language models (LLMs) have been successfully adopted in various fields, including
wireless communications, robotics, and autonomous vehicles, owing to their outstanding adaptability
and reasoning abilities. Despite their huge potential, the application of LLMs for mobility
management is relatively scarce since it requires not only analyzing wireless measurements but also
predicting dynamic user trajectories and making real-time handover decisions across densely deployed
small base stations (SBSs). In this paper, we propose an environment-aware mobility management
scheme based on large multimodal models (LMMs), which extend capabilities of LLMs to process
multimodal sensing data. By leveraging LMMs, the proposed scheme extracts contextual information on
the surrounding environments from RGB-D images to capture user equipment (UE) mobility patterns and
identify signal reflections and blockages caused by static reflectors and dynamic obstacles. Using
the extracted environmental information, the proposed scheme learns the intrinsic mapping from UE
and SBS positions to channel capacity, referred to as channel capacity map (CCM), from which future
channel capacities along UE trajectories are predicted. Based on the predicted channel capacities,
we determine proactive handover decisions maximizing the cumulative channel capacities. Simulation
results demonstrate that the proposed scheme achieves substantial channel capacity improvements over
conventional deep learning (DL)-based approaches.

### C10. Outage Analysis for Pinching-Antenna and Movable-Signals Enabled Wireless Communication

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11614968
- Published: 2026-07-20

Abstract:

Pinching-antenna systems (PASS) reconfigure an aperture by discretely activating a small set of
pinching points along one or more dielectric waveguides. Each activation samples and reradiates a
guided field, so the selected points naturally create multiple propagation delays under a compact,
hardware-light control interface. Movable signals (MS) provide a complementary “one-knob” actuation
by tuning a common RF carrier within a narrow permissible span around a nominal center, which
rotates the relative phases among delay-separated components without changing the baseband waveform.
This paper develops an outage framework for joint PASS–MS operation in the common-carrier regime of
practical interest, where all activated points share the same tunable carrier. We first study the
minimal nontrivial case of two activated pinching points and reveal a sharp coverage transition
governed by the interplay between the tuning span and the dominant delay gap: beyond a critical
span, perfect coherent alignment is deterministically reachable by tuning; below it, the best
achievable alignment is random. We derive an explicit mixed distribution for the frequency-optimized
line-of-sight gain (a point mass plus an arcsine continuous part) and map it to a semi-closed-form
Rician outage expression through a monotone Marcum Q transform. We then extend to best-pair
selection across many candidates using dependency-graph-based bounds, and to multi-point activation
via computable gain and outage bounds under a single tuning variable. The analytical treatment
therefore concentrates on the two-point activation primitive, while the $L\gt 2$ case is handled
through certified extensions rather than through a fully closed-form general outage law. This paper
also discusses the general phase laws, oracle-surrogate gap control, phase-dominant perturbation
analysis, and the far-field versus spherical-wave boundary. Simulations validate the predicted
transition and quantify reliability improvements over fixed-carrier and PASS-only baselines.

### C11. Enabling Terahertz Communications in Vehicular Networks: Continuous Beam Coverage and Semantic NOMA

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11611585
- Published: 2026-07-17

Abstract:

In the 6G era, autonomous driving and immersive applications demand ultra-high-speed communication
with data rates exceeding tens of Gbps, necessitating terahertz (THz) frequencies for their
unprecedented bandwidth. However, THz communication challenges such as severe path loss and beam
alignment complexity pose significant barriers to practical deployment, particularly in dynamic
vehicular networks. This paper introduces a Continuous Beam Coverage Scheme combined with a Semantic
Non-Orthogonal Multiple Access (NOMA) framework to address these challenges. By controlling the beam
tilt angle, we enlarge the beam projection area on the road, enabling kilometer-scale beam coverage.
Given the limited gain of antenna deployed in vehicles and significant path loss, we pioneer the use
of semantic communication to enhance THz system performance. To strengthen orthogonality between
semantic models of each users, we propose a data-transformation-based Semantic NOMA (DTSe-NOMA)
scheme that can decodes superimposed signals by multiple arbitrary encoders. We demonstrate the
first THz-band (220 GHz) semantic-analog communication test, successfully decoding dual-user DTSe-
NOMA signals, and the experiments results are consistent with the theoretical values. Moreover, we
extended the evaluation through system level simulations in comprehensive scenario. Theoretical
simulations demonstrate that the continuous beam coverage can achieve a kilometer-level range. DTSe-
NOMA also yields a PSNR gain of up to 10 dB compared to the direct superposition scheme.

### C12. Mitigating Mixed-Field Interference in Near-Field and Far-Field Communications: An Antenna Selection Approach

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11614074
- Published: 2026-07-17

Abstract:

In mixed near-field and far-field systems, the non-orthogonality between near-field and far-field
channels may cause severe inter-user interference and hence degrade rate performance, when the
analog beamforming is designed based on the low-complexity full-array maximum ratio transmission
(MRT). To tackle this issue, we propose in this paper an antenna-selection-based transmission
framework to effectively suppress mixed-field interference without mechanically altering antenna
structures. To this end, an optimization problem is formulated to maximize the sum-rate of mixed-
field systems, by jointly designing antenna selection and power allocation under the MRT-based
analog beamforming. As the problem is non-convex and generally difficult to solve optimally, we
first consider a typical two-user scenario to obtain useful insights. Interestingly, we analytically
show that the strong mixed-field interference can be substantially mitigated by deactivating only a
small portion of antennas, yet without compromising array gains too much. Moreover, an inherent
trade-off is revealed in antenna selection between interference suppression and array-gain
enhancement, based on which a suboptimal number of deactivated antennas for achieving the maximum
sum-rate is obtained. Next, for the general multi-user case, we develop an efficient penalty dual
decomposition (PDD)-based two-layer framework to obtain its high-quality solution by using the block
coordinate descent (BCD) and successive convex approximation (SCA) techniques. To further reduce the
computational complexity, a low-complexity antenna-deactivation strategy is proposed capitalizing on
an interference-suppression criterion. Last, numerical results demonstrate that the proposed scheme
achieves a favorable trade-off between interference suppression and array gain loss, hence achieving
significant performance gains over various baseline schemes.

### C13. Service Caching in UAV-Enabled Wireless Networks With Coupled Uplink and Downlink: Performance Analysis and Optimization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11613941
- Published: 2026-07-17

Abstract:

In this paper, we investigate the service caching performance in a large-scale unmanned aerial
vehicle (UAV)-enabled wireless network, in which multiple UAVs equipped with caching and computation
capabilities are deployed to support multiple types of tasks generated by the terrestrial user
equipments (UEs). We consider a practical-yet-challenging scenario where the uplink transmission for
task offloading and the downlink transmission for results receiving are coupled, and derive
analytical expressions of the successful transmission probability (STP) and successful service
probability (SSP), demonstrating how they are determined by the density, altitude, as well as the
service caching scheme of the UAVs. We also derive the asymptotic expression of SSP, enabling us to
formulate an SSP maximization problem, subject to practical constraints on computing and service
caching capabilities of the UAVs. To solve this problem, we jointly optimize the UAVs’ density,
computation resource allocation, and service caching scheme, utilizing the successive convex
approximation method. Through numerical results, we verify the correctness of our analysis and
demonstrate how the system performance can be significantly improved by employing our proposed
optimization scheme.

### C14. Dynamic Resource Allocation for RIS-Assisted Full-Duplex ISAC via Hybrid Lagrangian-DRL Approach

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11614187
- Published: 2026-07-17

Abstract:

Integrated Sensing and Communication (ISAC) is emerging as a key technology for next-generation
wireless networks, enabling simultaneous communication and sensing functionalities. This paper
focuses a RIS-assisted full-duplex (FD) ISAC system, in which a multi-antenna base station (BS)
concurrently performs multi-user uplink and downlink transmission while also carrying out radar
sensing. To maximize the joint uplink–downlink sum rate, an optimization problem is formulated under
practical constraints, such as radar detection SINR, self-interference, BS transmit power, user
power budgets, and RIS unit-modulus conditions. To address the nonconvexity of this problem, a two-
stage hybrid optimization approach is developed. In the first stage, the augmented Lagrangian
technique decomposes the complex problem into simpler subproblems involving beamforming, power
allocation, and RIS phase optimization, leading to a feasible initial solution. The second stage
employs a Multi-Agent Deep Deterministic Policy Gradient (MADDPG) framework to refine this solution
adaptively, enabling the system to respond effectively to variations in the channel environment,
mobility patterns, and interference levels. The proposed hybrid framework achieves optimal resource
allocation while maintaining feasibility, robustness, and adaptability. Analytical results confirm
its convergence behavior, and extensive simulation results confirm that the proposed scheme
consistently outperforms conventional optimization and single-agent DRL baselines in sum-rate
maximization, interference mitigation, and sensing accuracy, confirming its effectiveness for RIS-
assisted full-duplex ISAC systems.

### C15. Mutual Coupling in Continuous Aperture Arrays: Physical Modeling and Beamforming Design

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11613016
- Published: 2026-07-17

Abstract:

The phenomenon of mutual coupling in continuous aperture arrays (CAPAs) is studied. First, a general
physical model for the phenomenon that accounts for both polarization and surface dissipation losses
is developed. Then, the uni-polarized coupling kernel is characterized, revealing that polarization
induces anisotropic coupling and invalidates the conventional half-wavelength spacing rule for
coupling elimination. Next, the beamforming design problem for CAPAs with coupling is formulated as
a functional optimization problem, leading to the derivation of optimal beamforming structures via
the calculus of variations. To address the challenge of inverting the coupling kernel in the optimal
structure, two methods are proposed: 1) the kernel approximation method, which yields a closed-form
solution via wavenumber-domain transformation and Gauss-Legendre quadrature, and 2) the conjugate
gradient method, which addresses an equivalent quadratic functional optimization problem
iteratively. Furthermore, the optimal array gain and beampattern are analyzed at the large-aperture
limit. Finally, the proposed continuous mutual coupling model is extended to spatially discrete
arrays (SPDAs), and comprehensive numerical results are provided, demonstrating that: 1) coupled
SPDA performance correctly converges to the CAPA limit, while uncoupled models are shown to violate
physics, 2) polarization results in anisotropic array gain behavior, and 3) the coupled beampattern
exhibits higher directivity than the uncoupled beampattern.

### C16. GenAlg-Based Multi-Objective Optimization of LDPC Codes for Multi-Level Coded Modulation

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11612879
- Published: 2026-07-17

Abstract:

This paper proposes a multi-stage multi-objective optimization framework based on a genetic
algorithm for constructing rate-compatible low-density parity-check (LDPC) codes tailored for multi-
level coded modulation (MLCM) schemes. The methodology establishes a hierarchical rate-compatible
construction through successive rate-specific optimization stages, each employing a weighted
modulation-aware fitness function according to the target operating regime. This enables
optimization for specific modulation orders and code rates while maintaining rate compatibility
among the LDPC base matrices through a freezing-inheritance rule. The fitness evaluation is guided
by an extended protograph-based extrinsic information transfer (PEXIT) analysis for MLCM schemes,
which enables computationally efficient genetic optimization without relying on exhaustive Monte
Carlo simulations during the search process. To mitigate the tendency of threshold-based
optimization to favor overly light column connections, decoding performance for finite block lengths
is further evaluated through decoding-assisted feasibility checks, to verify the consistency between
PEXIT threshold and practical decoding performance. Simulation results show that the optimized MLCM
schemes with LDPC-coded least significant bit streams significantly outperform conventional LDPC-
coded bit-interleaved coded modulation schemes across different code rates and modulation orders in
the 5G New Radio standard. The proposed framework enables seamless rate–modulation adaptation for
achieving highly spectrally efficient transmission, making it well suited for next-generation
wireless communication systems.

### C17. ORBGRAND Is Exactly Capacity-Achieving via Rank Companding

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11612946
- Published: 2026-07-17

Abstract:

Within the family of guessing-based decoding algorithms, ordered reliability bits GRAND (ORBGRAND)
has attracted considerable attention due to its efficient use of soft information and suitability
for hardware implementation. It has also been shown that ORBGRAND achieves a rate very close to the
capacity of an additive white Gaussian noise channel under antipodal signaling. In this work, it is
further established that, for general binary-input memoryless channels under symmetric input
distribution, via suitably companding the ranks in ORBGRAND according to the inverse cumulative
distribution function (CDF) of channel reliability, the resulting CDF-ORBGRAND algorithm exactly
achieves the mutual information, i.e., the symmetric capacity. This result is then applied to bit-
interleaved coded modulation (BICM) systems to handle high-order input constellations. Via
considering the effects of mismatched decoding due to both BICM and ORBGRAND, it is shown that CDF-
ORBGRAND is capable of achieving the BICM capacity, which was initially derived in the literature by
treating BICM as a set of independent parallel channels.

### C18. Wideband Near-Field Velocity Estimation for Terahertz Systems With Sparse Arrays: A Tensor-Based Analytical Approach

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11612872
- Published: 2026-07-17

Abstract:

Near-field sensing at the terahertz (THz) band enables ultra-high resolution by exploiting spherical
wavefronts and high carrier frequency. However, the high THz carrier frequency inherently restricts
the unambiguous velocity range, leading to ambiguity issues in velocity estimation, while near-field
channel coupling further complicates the estimation. In this paper, we exploit tensor decomposition
(TD) to decouple the near-field channel. Tailored for THz systems, we propose a novel TD-based
wideband near-field velocity estimation framework that explicitly addresses the intrinsic THz
ambiguity issue. By reformulating the near-field channel, we isolate the carrier-frequency-dependent
ambiguity component from the bandwidth-dependent component, facilitating a coarse-to-fine estimation
strategy. Specifically, the coarse stage exploits the THz wide bandwidth to resolve the ambiguity
caused by phase wrapping, while the refinement stage leverages the high THz frequency for high-
precision estimation. We further derive a closed-form expression for the velocity estimation
variance, which facilitates joint optimization of array sparsity, aperture, signal duration, and
bandwidth to jointly satisfy sensing accuracy and communication rate requirements. Simulation
results validate that the proposed scheme achieves near-CRB estimation accuracy over a significantly
widened unambiguous velocity range. We further reveal that sparse large-aperture arrays, combined
with adaptive adjustment of signal duration and bandwidth, provide a more effective strategy for
enhancing estimation accuracy than increasing antenna density, enabling high-accuracy ISAC under
limited computational and time-frequency resources.

### C19. A Low-Complexity Sensing Framework for ODDM-Based ISAC Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11612978
- Published: 2026-07-16

Abstract:

Orthogonal delay–Doppler division multiplexing (ODDM) is considered as a candidate waveform for
integrated sensing and communication (ISAC) systems due to its robustness in high-mobility
scenarios. Nevertheless, existing ODDM-based sensing schemes either require high computational
complexity or suffer from a limited unambiguous sensing region (USR). This work first analyzes the
ambiguity limits of ODDM in range and velocity estimation, and shows that an extended USR can be
achieved by exploiting i.i.d. random information symbols. Next, to enable a flexible USR for diverse
sensing requirements, we propose a low-complexity sensing framework in which an ODDM frame is
divided into multiple single-carrier (SC) blocks for radar channel extraction. To reduce inter-block
interference (IBI) and inter-carrier interference (ICI) within each block, we adjust both the block
duration and the intended delay–Doppler offset applied to the reference signal, and derive optimal
adjustment parameters for both discovery and tracking modes. Furthermore, we develop a high-
precision delay–Doppler estimator that successively suppresses IBI and ICI to eliminate the
estimation error floor. Finally, simulation results demonstrate the superior performance of the
proposed sensing framework compared to state-of-the-art baselines.

### C20. Reassembled Sparsity Learning Approach for Downlink Massive MIMO-OFDM Channel Estimation

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11612993
- Published: 2026-07-16

Abstract:

Accurately acquiring downlink channel state information (CSI) in massive multiple-input multiple-
output orthogonal frequency division multiplexing (MIMO-OFDM) systems is challenging, as the
training overhead scales with the number of antennas and the channel sparsity is highly coupled
across the angular and delay domains. Existing methods either rely on unreliable sparse reciprocity
between uplink and downlink channels or separate the coupled sparse recovery problem into a two-
stage process that suffers from error accumulation. To overcome these limitations, this paper
proposes a novel sparse recovery algorithm for downlink MIMO-OFDM channel estimation that jointly
exploits angular-delay domain sparsity without assuming reciprocity. The proposed method features
two main innovations: 1) a general and efficient two-dimensional (2D) sparse channel recovery
formulation that directly captures the joint sparsity of the downlink channel in both domains and
can be easily extended to various modulation types; and 2) a reassembled sparsity learning framework
that integrates expectation propagation approximation (EPA) with a message reassembly mechanism,
enabling flexible Bayesian inference across the angular and delay domains while avoiding
vectorization. Simulation results demonstrate the effectiveness and superiority of the proposed
method.

### C21. Joint Scheduling, O-RU Association, and Power Allocation in O-RAN via Model-Based Optimization and PPO-Based Reinforcement Learning

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11612999
- Published: 2026-07-16

Abstract:

In contrast to traditional radio access network (RAN) architectures, open radio access networks
(O-RAN) introduce standardized open interfaces and enable the implementation of control loops
through RAN intelligent controllers (RICs), creating new opportunities for intelligent and
coordinated resource management. This work proposes a joint optimization framework for user
scheduling, O-RAN radio unit (O-RU) cooperation, and power allocation, leveraging the architectural
advantages introduced by O-RAN. Specifically, we design a dynamic power allocation algorithm that
exploits real-time data exposure via O-RAN interfaces to coordinate transmission power across
multiple O-RUs. Additionally, recognizing that multiple O-RUs can be managed via a shared O-RAN
distributed unit (O-DU), we propose a RIC-assisted cooperation strategy that adaptively assigns
O-RUs to users, improving signal quality and throughput. Furthermore, to ensure fairness under
varying channel conditions and user distributions, we incorporate a proportional fairness scheduler
that balances user rates based on historical throughput, preventing service starvation. The resource
allocation problem is formulated as a non-convex, mixed-integer optimization problem, for which we
propose both a model-based and a deep reinforcement learning (DRL) solution. The model-based
approach leverages fractional programming to reformulate the problem into a more tractable form,
enabling alternating optimization. The DRL approach adopts proximal policy optimization (PPO), where
DRL agents deployed on the RIC learn effective scheduling and association policies through
interaction with the environment. Simulation results show that the proposed framework yields
significant improvements in spectral efficiency, fairness, and resource utilization over
conventional baselines, demonstrating its effectiveness within the O-RAN architecture.

### C22. Digital-Twin-Aided Dynamic Spectrum Sharing and Resource Management in Integrated Satellite–Terrestrial Networks

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11610584
- Published: 2026-07-16

Abstract:

The explosive growth in wireless service demand has prompted the evolution of integrated satellite-
terrestrial networks (ISTNs) to overcome the limitations of traditional terrestrial networks (TNs)
in terms of coverage, spectrum efficiency, and deployment cost. Particularly, leveraging LEO
satellites and dynamic spectrum sharing (DSS), ISTNs offer promising solutions but face significant
challenges due to diverse terrestrial environments, user and satellite mobility, and long
propagation LEO-to-ground distance. To address these challenges, digital-twin (DT) has emerged as a
promising technology to offer virtual replicas of real-world systems, facilitating prediction for
resource management. In this work, we study a time-window-based DT-aided DSS framework for ISTNs,
enabling joint long-term and short-term resource decisions to reduce system congestion. Based on
that, two optimization problems are formulated, which aim to optimize resource management using DT
information and to refine obtained solutions with actual real-time information, respectively. To
efficiently solve these problems, we proposed algorithms using compressed-sensing-based and
successive convex approximation techniques. Simulation results using actual traffic data and the
London 3D map demonstrate the superiority in terms of congestion minimization of our proposed
algorithms compared to benchmarks. Additionally, it shows the adaptation ability and practical
feasibility of our proposed solutions.

### C23. Stochastic Quantum Spiking Neural Networks With Quantum Memory and Local Learning

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11611876
- Published: 2026-07-16

Abstract:

Neuromorphic and quantum computing have recently emerged as promising paradigms for advancing
artificial intelligence, each offering complementary strengths. Neuromorphic systems built on
spiking neurons excel at processing time series data efficiently through sparse, event-driven
computation, consuming energy only upon input events. Quantum computing, on the other hand, operates
on state spaces that grow exponentially in dimension with the number of qubits — as a consequence of
tensor-product composition — with quantum states admitting superposition across basis states and
entanglement between subsystems. Hybrid approaches combining these paradigms have begun to show
potential, but existing quantum spiking models have important limitations. Notably, they implement
classical memory mechanisms on single qubits, requiring repeated measurements to estimate firing
probabilities, while relying on conventional backpropagation for training. In this paper, we propose
a novel stochastic quantum spiking (SQS) neuron model that addresses these challenges. The SQS
neuron uses multi-qubit quantum circuits to realize a spiking unit with internal quantum memory,
enabling event-driven probabilistic spike generation in a single shot during inference. Furthermore,
we study networks of SQS neurons, dubbed SQS neural networks (SQSNN), and demonstrate that they can
be trained via a hardware-friendly local learning rule, eliminating the need for global classical
backpropagation. The proposed SQSNN model is shown via experiments with both conventional and
neuromorphic datasets to improve over previous quantum spiking neural networks, as well as over
classical counterparts, when fixing the overall number of trainable parameters, highlighting its
potential for event-driven applications such as neuromorphic integrated sensing and communications
(N-ISAC).

### C24. Uplink Transmission Design for Fluid Antenna-Enabled Multiuser MIMO Systems With Imperfect CSI

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11612893
- Published: 2026-07-16

Abstract:

This paper investigates a two-timescale uplink transmission framework for a fluid antenna-enabled
multiuser multiple-input multiple-output system (MIMO-FAS). In the uplink two-timescale transmission
framework, antenna positions are optimized based on statistical channel state information (CSI),
while receive beamforming vectors at the base station (BS) adapt to instantaneous CSI. This design
effectively mitigates high latency overhead and motion energy consumption caused by frequent antenna
repositioning, while also significantly reducing the pilot overhead from channel estimation, thereby
achieving a balance between practical deployment challenges and performance. Under a Rician fading
channel with imperfect CSI, we establish a linear minimum mean square error (LMMSE)-based channel
estimation approach and derive a closed-form expression for the achievable uplink rate for both
maximal-ratio-combining (MRC) and zero-forcing (ZF) receivers. The optimization problem is
formulated as a minimum user rate maximization problem by optimizing the fluid antenna positions,
subject to the feasible region and the minimum spacing distance constraints. To address this non-
convex problem, a genetic algorithm (GA) method is proposed, encoding antenna configurations as
population individuals. Additionally, a projected accelerated gradient algorithm (PAGA) is proposed
to enhance computational efficiency. Numerical results validate the mathematical derivations and
demonstrate that the proposed two-timescale transmission strategy of MIMO-FAS significantly
outperforms traditional fixed-position antenna (FPA) systems and instantaneous CSI-based schemes,
with both algorithms achieving enhanced gains but PAGA featuring lower computational costs.

### C25. Semantic Communications With World Models

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11612870
- Published: 2026-07-16

Abstract:

Semantic communication is a promising technique for emerging wireless applications, which reduces
transmission overhead by transmitting only task-relevant features instead of raw data. However,
existing methods struggle under extremely low bandwidth and varying channel conditions, where
corrupted or missing semantics lead to severe reconstruction errors. To resolve this difficulty, we
propose a world foundation model (WFM)-aided semantic video transmission framework that leverages
the predictive capability of WFMs to generate future frames based on the current frame and textual
guidance. This design allows transmissions to be omitted when predictions remain reliable, thereby
saving bandwidth. Through WFM’s prediction, the key semantics are preserved, yet minor prediction
errors tend to amplify over time. To mitigate issue, a lightweight depth-based feedback module is
introduced to determine whether transmission of the current frame is needed. Apart from transmitting
the entire frame, a segmentation-assisted partial transmission method is proposed to repair degraded
frames, which can further balance performance and bandwidth cost. Furthermore, an active
transmission strategy is developed for mobile scenarios by exploiting camera trajectory information
and proactively scheduling transmissions before channel quality deteriorates. Simulation results
show that the proposed framework significantly reduces transmission overhead while maintaining task
performances across varying scenarios and channel conditions.

### C26. HAFLQ: Heterogeneous Adaptive Federated LoRA Fine-Tuned LLM With Quantization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11611580
- Published: 2026-07-15

Abstract:

Federated fine-tuning of pre-trained Large Language Models (LLMs) enables task-specific adaptation
across diverse datasets while preserving privacy. However, challenges such as high computational and
memory demands, heterogeneous client resources, bandwidth constraints, and ineffective global
aggregation hinder its efficiency. To address these issues, we propose HAFLQ (Heterogeneous Adaptive
Federated LoRA Fine-tuned LLM with Quantization), featuring four technical innovations. First, a
salience-driven adaptive quantization scheme ranks transformer blocks by Hessian-based importance
scores, applying block-wise quantization (e.g., INT8 for low-salience blocks, FP32 for critical
ones) tailored to each client’s GPU capacity. Second, an importance-based parameter management
mechanism enables clients with limited resources to selectively freeze low-importance LoRA rank-1
matrices (identified via gradient-sensitivity metrics) while training only critical ones, avoiding
truncation-induced performance loss. Third, bandwidth-adaptive communication quantization allocates
higher precision (32/16-bit) to important parameters and lower precision (8/4-bit) to less critical
ones based on wireless channel conditions, prioritizing transmission of high-impact rank-1 matrices.
Fourth, adaptive rank-1 matrix-level aggregation weights client contributions by Frobenius norm and
aggregates only updated matrices, preventing information dilution from zero-padding approaches.
Experiments on text classification tasks show that HAFLQ outperforms existing heterogeneous
federated learning baselines in convergence speed and accuracy under bandwidth-sufficient
conditions. Under bandwidth-constrained scenarios, HAFLQ reduces memory usage by 31% via adaptive
LLM quantization and communication cost by 49% via adaptive communication quantization, while the
complete framework achieves 50% relative accuracy improvement over the zero-padding aggregation
baseline (from 59% to 89%).

### C27. Flexible Coupler Antenna Enhanced Wireless Communication: Modeling and Coupler Position Optimization

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11611584
- Published: 2026-07-15

Abstract:

This paper proposes a novel flexible coupler antenna (FCA) that translates passive coupling elements
around a fixed-position active antenna to reshape the induced currents on the passive elements for
radiation. A new form of mechanical beamforming is achieved by moving only the passive coupling
elements while keeping the active antenna stationary. The proposed design significantly reduces the
antenna and radio-frequency (RF) chain costs of conventional active array beamforming with low
mechanical control complexity and energy consumption. For the purpose of exposition, we consider a
point-to-point communication system with one FCA at the transmitter and one fixed antenna at the
receiver. Specifically, based on multi-port circuit theory, we establish both the line-of-sight
(LoS) and multipath channel models and derive the mechanical beamforming weights of the passive
couplers as functions of their positions. Then, we formulate a new problem to maximize the received
signal-to-noise ratio (SNR) by optimizing the positions of passive couplers at the transmitter,
subject to coupler movement and transmit power constraints. Solving the resulting problem is
inherently difficult because coupled channel and mechanical beamforming create non-linearity in the
objective function. To tackle this problem, we propose an efficient block-coordinate conditional
gradient method to search for the best positions of all passive couplers by sequentially optimizing
the position of each coupler with those of the other couplers fixed in an iterative manner.
Simulation results demonstrate that the proposed system significantly outperforms benchmark schemes
in terms of achievable rate, but with significantly reduced active antennas and RF chains. It is
validated that position reconfiguration of passive couplers provides a new and cost-effective means
of enhancing wireless communication performance without the need to move active antennas.

### C28. Interference in Spectrum-Sharing Integrated Terrestrial and Satellite Networks: Modeling, Approximation, and Robust Transmit Beamforming

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11609748
- Published: 2026-07-14

Abstract:

This paper investigates robust transmit (TX) beamforming from the satellite to user terminals, based
on statistical channel state information (CSI). The proposed design specifically targets the
mitigation of satellite-to-terrestrial interference in spectrum-sharing integrated terrestrial and
satellite networks. By leveraging the base station (BS) positions and terrestrial user distribution,
we first establish an interference model from the satellite to terrestrial systems without shared
CSI. Based on this, robust TX beamforming schemes are developed under both the interference
threshold and the power budget. Two optimization criteria are considered: satellite weighted sum
rate maximization and mean square error minimization. The former achieves a superior achievable rate
performance through an iterative optimization framework, whereas the latter enables a low-complexity
closed-form solution at the expense of reduced rate, with interference constraints satisfied via a
bisection method. To avoid complex integral calculations and the dependence on user distribution in
the inter-system interference model, we propose a terrestrial BS position-aided approximation
method, and the approximation errors are subsequently analyzed. Numerical simulations validate the
effectiveness and robustness of our proposed schemes.

### C29. Detection of ISAC-Enabled Rogue Base Stations With Distributed Sensor Networks

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11609750
- Published: 2026-07-14

Abstract:

Integrated sensing and communications (ISAC) is envisioned as a core technology in 6G, enabling base
stations to jointly support radar and communication functions. However, this dual capability exposes
opportunities for exploitation by malicious adversaries, thereby threatening the integrity and
reliability of 6G cellular networks. To tackle this challenge, we propose a sensor network-based
framework to detect and monitor unauthorized ISAC-based transmissions originating from a rogue base
station within a restricted coverage area. Our method employs a novel signal-to-interference-plus-
noise ratio (SINR)-based test statistic, which is then used by a classification filter to
discriminate between ISAC and non-ISAC based signalling. Since the distribution of the test
statistic is mathematically intractable, we instead derive closed-form expressions for the SINR
coverage probability and establish its relationship to the detection performance. We analyze the
impact of different point process-based sensor distributions on coverage probability and demonstrate
that it serves as a robust indicator of the presence of ISAC-based transmissions. Extensive
simulations demonstrate how detection performance depends on sensor network configurations, channel
conditions, and system imperfections.

### C30. Active IRS-Assisted Joint Uplink and Downlink Communications

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11609749
- Published: 2026-07-14

Abstract:

In this paper, we investigate an intelligent reflecting surface (IRS) aided wireless communication
system, where active IRSs (AIRSs) are deployed to assist communication between a base station (BS)
and users of both the uplink (UL) and downlink (DL). We aim to maximize the weighted sum rate (WSR)
of UL and DL communications through joint optimization of BS, AIRS beamforming, and AIRS element
allocation. First, we study three deployment schemes, namely distributed AIRSs, BS-side AIRS, and
user-side AIRS. For distributed AIRSs, both optimal and near-optimal solutions are derived in closed
form. To draw useful insights, we analytically compare the deployment schemes in terms of the rate
performance under the single-user setup. For the multi-user case, we consider two beamforming setups
at the distributed AIRSs to balance performance and complexity tradeoffs. Regarding the user-
adaptive AIRS beamforming, different AIRS beamforming vectors are adopted for each user, while for
the static AIRS beamforming, all users share the same beamforming vectors, with identical phase
shifts but different amplification factors for UL and DL. With the user-adaptive AIRS beamforming,
we focus on the optimization of element allocation for rate maximization. With static AIRS
beamforming, we solve the rate maximization problem by optimizing the BS transmit/receive
beamformers, user beamforming, and AIRS beamforming. Despite its non-convexity, we develop an
efficient alternating optimization (AO) based algorithm that solves each sub-problem optimally.
Numerical results validate the practical advantages of distributed AIRSs compared to passive IRS
(PIRS), BS-side AIRS, and user-side AIRS, and highlight the benefits of dynamic IRS beamforming.

### C31. CRB-Rate Bound and Bound-Achieving Inputs for ISAC Systems With Amplitude Constraints

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11609744
- Published: 2026-07-14

Abstract:

A fundamental challenge in integrated sensing and communication (ISAC) is to characterize the
tradeoff between sensing and communication performance and identify the input distributions that
achieve the performance bounds. Most existing studies focus on ISAC systems with unbounded input
models, whereas signals in practical systems are inherently amplitude-constrained due to hardware
limitations. Motivated by this issue, this paper investigates an amplitude-constrained ISAC system,
where a base station transmits a unified waveform to simultaneously serve a communication user and
estimate target parameters. An analytical framework is developed to quantify the fundamental
tradeoff between sensing Cramér-Rao bound (CRB) and communication rate under amplitude limitations.
With this framework, we prove that the optimal input distribution achieving the CRB-rate Pareto
boundary is discrete, consisting of a finite number of concentric rings with circular symmetry phase
and discrete amplitudes. To further characterize these amplitude mass points, we derive closed-form
upper and lower bounds on their number using variational analysis and Tijdeman’s lemma. Leveraging
the upper bound, the functional optimization problem to search for the bound-achieving input is
reduced to a finite-dimensional problem with an $L_{0}$ -norm sparsity constraint. This non-convex
problem is reformulated with penalty functions and auxiliary variables, and efficiently solved via a
proposed alternating direction method of multipliers (ADMM)-based algorithm. Numerical results
validate the proposed framework against benchmark schemes with amplitude constraints and illustrate
how system parameters such as amplitude thresholds, power budgets, and CRB constraints shape both
the CRB-rate tradeoff and the structure of the optimal input. The results further reveal that as
amplitude and CRB constraints become more stringent, the number of amplitude mass points decreases,
with the optimal input eventually converging to a deterministic single-mass-point distribution.

### C32. Wide-Area Distributed RIS-Assisted SATCOM RFI Suppression at Large Radio Telescope Arrays for 6G Spectrum Coexistence

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11609747
- Published: 2026-07-14

Abstract:

The rise of 6G and its integration with low Earth orbit (LEO) satellite networks increases spectrum
congestion, heightening radio-frequency interference (RFI) risks for radio telescopes. While methods
like boresight avoidance reduce direct interference, they do not provide protection against side-
lobe signals in the face of growing satellite deployments. In this work, we propose and evaluate a
novel method that leverages distributed Reconfigurable Intelligent Surfaces (RISs) to enhance RFI
mitigation at wide-area radio-telescope arrays (RTAs). Our solution jointly optimizes RTA
beamforming weights and RIS reflection coefficients, while incorporating dynamic main/side lobe
analysis and boresight avoidance mechanisms. Simulation results show substantial gains in signal-to-
interference-plus-noise ratio (SINR) under both ideal and realistic channel conditions, especially
when the number of interference sources exceeds the RTA’s degrees of freedom (DoF), particularly in
the post-DoF regime. The proposed distributed RIS-assisted architecture offers a scalable and robust
strategy for protecting radio astronomy from the growing spectral congestion introduced by next-
generation satellite communications (SATCOM) systems.

### C33. Wireless Fronthauls in Full-Duplex Cell-Free Massive MIMO Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11609745
- Published: 2026-07-14

Abstract:

In this paper, we investigate a full-duplex (FD) cell-free massive multiple-input multiple-output
(CF mMIMO) architecture with millimeter wave (mmWave) fronthaul, where uplink (UL) and downlink (DL)
payload data and control signaling must be simultaneously supported. We first revisit the fronthaul
requirements of representative wired low physical layer functional splits and show that the FD
operation further aggravates the wired fronthaul bottleneck. To improve scalability beyond purely
wired deployments, we propose a wireless fronthaul architecture in which the fronthaul links between
access points (APs) and the central processing unit (CPU) operate over mmWave bands that are
spectrally disjoint from the sub-6 GHz access links. Then, instead of forwarding antenna-domain
baseband samples, we exploit low-dimensional sufficient statistics and develop a wireless fronthaul
transmission framework. For the DL, Gram-regularized zero-forcing (Gram-RZF) and Gram-weighted
minimum mean-square error (Gram-WMMSE) beamforming methods are designed using user-domain Gram
matrices, thereby avoiding the transport of instantaneous channel state information. For the UL, the
remaining two phases convey local UL signal estimates and slow-timescale second-order moments,
enabling centralized large-scale fading decoding (LSFD) at the CPU. All UL information is delivered
through subspace-domain wireless fronthaul transmission, together with a receive-subspace
demultiplexing mechanism at the CPU for reliable packet recovery. Numerical results validate the
proposed framework, demonstrating remarkable improvements over conventional half-duplex CF mMIMO.

### C34. Task-Oriented Multimodal Edge Intelligence via Integrated Sensing-Communication-Computation

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11610640
- Published: 2026-07-14

Abstract:

Integrated sensing, communication, and computation (ISCC) has recently emerged as a unified
framework for enabling edge intelligence. However, existing ISCC designs predominantly rely on
single-modal sensing, which is inherently vulnerable to occlusions, environmental uncertainties, and
modality-specific failures, leading to degraded robustness in real-world deployments. This motivates
the need for multi-modal ISCC, yet its design remains insufficiently explored. Compared with the
single-modal case, multi-modal ISCC is more challenging because heterogeneous modalities enlarge
data dimensionality and tighten communication/computation/energy budgets, while inter-modal
correlations further complicate performance characterization. To address these challenges, we
propose a task-oriented multi-modal ISCC framework that integrates device-side feature extraction
with edge-side joint multi-modal inference. A central component of our approach is the maximal
coding rate reduction (MCR2) criterion, which enables each device to learn compact and
discriminative task-relevant features, offering clear advantages over conventional cross-
entropy–based extractors. We further leverage MCR2 as a principled metric for edge-side sensing
evaluation. On this basis, we formulate a sensing accuracy maximization problem under delay and
resource constraints and develop an efficient block coordinate descent (BCD) algorithm after
transforming the problem into a more tractable equivalent form. Focusing on a human activity
recognition task, we conduct extensive experiments on publicly available datasets to evaluate the
performance of the proposed ISCC framework. The results demonstrate that our approach consistently
outperforms three baseline schemes under limited resource conditions.

### C35. Multi-User Holographic Beamforming for Near-Field Wideband OFDM Communications

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11610627
- Published: 2026-07-14

Abstract:

The industrial Internet of Things (IIoT) is one of the key use cases of 6G, which demands high-
throughput wireless connectivity enabled by large-scale antenna arrays. Recently, reconfigurable
holographic surfaces (RHSs) have emerged as an energy-efficient solution for achieving large-scale
transceiver arrays and fulfilling such requirements. In RHSs, electromagnetic (EM) waves propagate
along the surface and sequentially excite the elements, enabling directional holographic beamforming
through amplitude control. However, the inter-element coupling caused by the serial transmission
mode of RHSs poses challenges for wideband holographic beamforming. These difficulties become more
pronounced for large-scale RHS deployments, especially at high frequencies due to the near-field
beam split effect in indoor industrial scenarios. In this paper, we propose an RHS-aided holographic
beamforming scheme for wideband near-field multi-user communication systems deployed within an
indoor environment. A theoretical approximation of the RHS model is first introduced to handle the
inter-element coupling and capture the serial transmission feature of RHSs. A joint digital and
holographic beamforming algorithm is then proposed to maximize the system spectral efficiency (SE).
By leveraging the frequency-dependent phase variations of the reference wave in RHSs, the beam split
effect is mitigated through amplitude control without requiring additional time delay components. We
prove that for large-scale RHS-enabled holographic beamforming, 1-bit amplitude control can achieve
near-optimal SE performance in multi-user communication. A subarray-based holographic beamforming
algorithm is also proposed by leveraging the near-field spatial non-stationarity to reduce
computational complexity. Simulation results verify that the proposed scheme effectively mitigates
the beam split effect and outperforms existing schemes in terms of SE.

### C36. Breaking the Information-Energy Interdependence: Joint WPT and Semantic Codec Adaptation for Sustainable NTN Voice Services

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11608942
- Published: 2026-07-14

Abstract:

Wireless Power Transfer (WPT) enables sustainable voice services in Non-Terrestrial Networks (NTN),
yet it introduces a critical interdependence between information and energy. High-power charging
could degrade communication quality, while high-quality semantic codecs increase energy consumption.
To navigate this trade-off, we propose an online joint adaptation mechanism for NTN voice services
that adjusts WPT power levels and semantic codec bitrates dynamically. We formulate an optimization
objective to maximize long-term perceptual voice quality under queueing stability, energy
sustainability, and receiver-side protection constraints. Our approach uses the Lyapunov
optimization to decompose this stochastic problem into per-slot decision-making. These decisions
remain nonlinear because the voice-quality response is unknown and safety constrained. To address
this, our safe low-rank bilinear upper confidence bound algorithm, termed SR-BiUCB, integrates a
conservative safe-action filter and frequent-directions sketching, decoupling the information-energy
interdependence in a computationally efficient manner. We implement a multi-rate semantic codec on a
live Tiantong narrowband voice link and emulate the WPT-induced impairment. Prototype traces and
trace-driven simulations show that SR-BiUCB achieves over 22% higher lower-tail perceptual voice
quality than representative state-of-the-art benchmarks, while maintaining bounded reported backlogs
and near-zero receiver-side protection exceedances. These results support safe, high-quality,
energy-sustainable voice services in future NTN.

### C37. DGSemCom: Digital Generative Semantic Communications via Discrete Denoising Diffusion Model for Latent Error Correction

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602767
- Published: 2026-07-13

Abstract:

The hardware incompatibility of continuous-valued semantic representations and the vulnerability of
discrete semantic transmissions to channel noise are key bottlenecks in semantic communications
(SemComs). This paper proposes a digital generative SemCom (DGSemCom) framework, which incorporates
product quantization (PQ) for efficient discrete feature representation and a discrete denoising
diffusion model for latent error correction. First, to achieve efficient discrete semantic
representation, PQ decomposes high-dimensional semantic space into independent low-dimensional
subspaces, each discretized by a compact codebook. Second, to mitigate the vulnerability of discrete
semantic transmission, DGSemCom reformulates error correction as a posterior decoding process by
decoupling semantic priors and channel likelihood modeling. Specifically, a discrete denoising
diffusion model is adopted to model semantic priors, and the posterior sampling process is guided by
received corrupted discrete semantic representations as constraints. Meanwhile, channel likelihoods
are dynamically adapted to real-time channel states, effectively avoiding the overfitting problems
of existing error correction schemes and enhancing generalization across diverse channels. Extensive
experiments demonstrate that DGSemCom achieves superior performance compared to baselines, with a 2
dB higher peak signal-to-noise ratio (PSNR) and a 36.1% reduction in Learned Perceptual Image Patch
Similarity (LPIPS) in terms of representation capability, along with a gain of over 2 dB in noise
robustness.

### C38. Low-Complexity ADMM-Based Multicast Beamforming in Cell-Free Massive MIMO Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11606324
- Published: 2026-07-13

Abstract:

The growing demand for efficient delivery of common content to multiple user equipments (UEs) has
motivated significant research in physical-layer multicasting. By exploiting the beamforming
capabilities of massive MIMO, multicasting provides a spectrum-efficient solution that avoids
unnecessary intra-group interference. A key challenge, however, is solving the max-min fair (MMF)
and quality-of-service (QoS) multicast beamforming optimization problems, which are NP-hard due to
the non-convex structure and the requirement for rank-1 solutions. Traditional approaches based on
semidefinite relaxation (SDR) followed by randomization exhibit poor scalability with system size,
while state-of-the-art successive convex approximation (SCA) methods only guarantee convergence to
stationary points. In this paper, we propose an alternating direction method of multipliers
(ADMM)-based framework for MMF and QoS multicast beamforming in cell-free massive MIMO networks. The
algorithm leverages SDR but incorporates a novel iterative elimination strategy within the ADMM
updates to efficiently obtain near-global optimal rank-1 beamforming solutions with reduced
computational complexity compared to standard SDP solvers and randomization methods. Numerical
evaluations demonstrate that the proposed ADMM-based procedure not only achieves superior spectral
efficiency but also scales favorably with the number of antennas and UEs compared to state-of-the-
art SCA-based algorithms, making it a practical tool for next-generation multicast systems.

### C39. Efficient LLM Inference Over Heterogeneous Edge Networks With Speculative Decoding

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605134
- Published: 2026-07-13

Abstract:

Existing edge-based LLM inference systems typically adopt autoregressive decoding (AD), which
generates only one token per forward pass. This iterative process, compounded by the limited
computational resources of edge nodes, results in high serving latency and constrains the system’s
ability to support multiple users under growing demands. Speculative decoding (SD) has emerged as a
promising approach for accelerating inference by enabling multi-token generation per forward pass.
However, existing SD-based edge inference systems primarily lack an integrated framework that
jointly considers SD, batching, pipeline execution, and wireless communication, which may hinder the
effectiveness of SD in providing low-latency LLM services in edge networks. To address this
challenge, we develop a unified analytical framework for SD-based LLM inference systems over
heterogeneous edge networks, where the draft and target models are deployed across different edge
nodes and a pipeline-parallel serving mechanism is employed to overlap draft speculation and target
verification across inference tasks. Building on this framework, we derive a comprehensive serving
latency model that captures wireless communication latency, fronthaul transmission latency, and
inference latency. Then, we formulate a joint optimization problem for speculation length, task
batching, and wireless communication resource allocation to minimize total serving latency. To
address this problem, we derive the closed-form solutions for wireless communication resource
allocation, and develop a dynamic programming algorithm for joint batching and speculation control
strategies. Experimental results demonstrate that the proposed framework achieves lower serving
latency compared to AD-based serving systems. In addition, the proposed joint optimization method
delivers up to 44.1% latency reduction compared to benchmark schemes.

### C40. Robust Beamforming Design for RHS-Enhanced Uplink Covert Satellite Communications

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605963
- Published: 2026-07-13

Abstract:

In this paper, we propose a robust beamforming algorithm for reconfigurable holographic surface
(RHS)-enhanced uplink covert satellite communication systems. Specifically, the jamming signal is
utilized to confuse multiple eavesdropping satellites. We derive the minimum detection error
probability (DEP) and the optimal noise parameters to maximize the ability of noise to mask covert
transmission. Under this paradigm, we formulate a covert sum rate maximization problem by jointly
optimizing the digital beamforming and holographic radiation coefficient while satisfying the
transmit power budget, covertness constraints, and radiation coefficient constraints. The problem is
inherently non-convex and presents challenges due to the imperfect channel state information (CSI)
and the high coupling among variables. Hence, we transform the original non-convex problem into a
series of convex approximations by utilizing the Lagrangian duality, quadratic transformation, and
alternating optimization. We then propose a robust joint covert beamforming algorithm (RJCB) to
achieve near-optimal solutions for holographic and digital beamforming vectors. Finally, simulation
results demonstrate that the proposed algorithm exhibits superior robustness and significantly
enhanced covert communication capacity compared to benchmark schemes.

### C41. Packet Splitting Enabled Multi-Stream Transmission for E-SDM MIMO Systems With Finite Blocklength

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605943
- Published: 2026-07-13

Abstract:

To meet the stringent requirements of ultra-reliable and low latency communications (URLLC), this
paper investigates multi-stream transmission schemes for short packet communications. Specifically,
we consider a multiple-input multiple-output (MIMO) eigenbeam-space division multiplexing (E-SDM)
architecture operating over quasi-static fading channels. To minimize transmission latency while
maintaining high reliability, we propose a packet splitting strategy that activates dominant
eigenbeams. We then derive analytical expressions to evaluate the system reliability in the finite
blocklength regime by leveraging the eigenvalue distributions of complex Wishart matrices.
Crucially, to characterize the performance across different codeword spatial spans, we investigate
two distinct transmission frameworks encompassing independent stream encoding over distinct
eigenmodes and joint encoding across parallel subchannels. Furthermore, we derive closed-form
asymptotic expressions for the decoding error probability in the high signal-to-noise ratio (SNR)
regime to extract the achievable diversity and array gains. Extensive simulations validate the
accuracy of our theoretical derivations and demonstrate that the proposed selected multi-stream
transmission (SMST) strategy outperforms strategies without eigenbeam selection. Notably, the joint
encoding scheme maintains a distinct reliability advantage over independent encoding, enabling the
system to balance spatial multiplexing and reliability gain under strict quality of service (QoS)
constraints.

### C42. A Dual-Band Full-Duplex MAC for Infrastructure mmWave Networks: Protocol Design and Analysis

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605961
- Published: 2026-07-13

Abstract:

This paper proposes a dual-band full-duplex media access control (DB-FD MAC) protocol for
infrastructure networks. Existing studies have adopted the dual-band strategy, separating control
and data transmission to alleviate “deafness” problem in millimeter-wave communications. However, it
remains challenging to effectively coordinate dual-band resources and optimize full-duplex
efficiency. To increase the total number of uplink access opportunities under a fixed contention-
time budget, we propose a contention-budget allocation mechanism between the $\mu $ Wave and mmWave
bands. To address inter-station interference and fairness issues in full-duplex communications, we
develop an interference-aware station selection algorithm. In addition, we establish an enhanced
Markov-chain-based analytical framework to derive closed-form throughput expressions under a finite
contention-time budget. The simulation results demonstrate that the proposed DB-FD MAC protocol
achieves a 44% throughput gain over the multi-band full-duplex MAC protocol, with improvements
compared to other existing protocols.

### C43. Artificial Noise-Aided Integrated Sensing and Communication Networks: Performance Analysis and Security Enhancement

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11604581
- Published: 2026-07-13

Abstract:

Despite its great potential in next-generation network applications, the integrated sensing and
communication (ISAC) network suffers from security challenges stemming from shared spectrum and the
inherent openness of wireless channels. To tackle this emerging challenge, this paper investigates
the integration of artificial noise (AN) security technology into ISAC networks. A unified
analytical framework utilizing stochastic geometry is developed to analyze the trade-offs between
sensing and communication performance. The framework incorporates comprehensive 3D spatial modeling
essential for aerial-terrestrial integration scenarios. Closed-form expressions for the probability
of detection and coverage are derived, enabling quantitative analysis of performance limits under
constrained wireless resources. The proposed AN-ISAC architecture incorporates artificial noise for
enhanced security, addressing privacy leakage and eavesdropping threats without complex key
management. Simulation results validate the theoretical models, highlighting the architecture’s
effectiveness in maintaining high security and performance standards in dynamic network
environments. Analysis reveals optimal operating boundaries where artificial noise strategically
balances security enhancement against sensing and communication functionality. Distance-optimized AN
deployment and height-aware resource allocation demonstrate significant performance improvements
over conventional approaches. This work establishes critical foundations for practical secure ISAC
deployments, with future research extending to mobile aerial networks and adaptive interference
management.

### C44. Performance Analysis of Multiple Reconfigurable Intelligent Surface-Assisted NOMA Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605129
- Published: 2026-07-13

Abstract:

Reconfigurable intelligent surfaces (RISs) can effectively enhance wireless coverage, yet a single
RIS may be insufficient in blocked multi-user scenarios. This paper investigates a distributed
multi-RIS-assisted downlink NOMA network with two representative transmission schemes. In
comprehensive RIS-assisted NOMA (CRN), multiple RISs jointly assist transmission. In selective RIS-
assisted NOMA (SRN), only the most suitable RIS is activated. Unlike idealized multi-RIS models, the
proposed framework incorporates transmitter/receiver hardware impairments, RIS phase errors modeled
by the von Mises distribution, imperfect channel state information (ipCSI), and imperfect successive
interference cancellation (ipSIC). Under independent but not identically distributed Nakagami- $m$
cascaded channels, the end-to-end gains of CRN and SRN are characterized by moment-based Gamma
approximations, from which tractable closed-form approximations for outage probability (OP) and
ergodic capacity (EC) are derived. High-SNR asymptotic expressions and diversity-order results are
also obtained, showing that imperfect CSI/SIC leads to OP floors, whereas practical impairments
impose finite capacity ceilings at high SNR. An overhead-aware net energy-efficiency model is
further developed by accounting for channel estimation, feedback/configuration, inter-RIS
coordination, and RIS-selection overheads. Numerical results verify the analysis and reveal clear
design tradeoffs: CRN achieves lower OP and higher EC, whereas SRN can be more energy efficient in
low-rate or complexity-constrained regimes.

### C45. Joint Beamforming and Position Optimization for Fluid RIS-Aided ISAC Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605148
- Published: 2026-07-13

Abstract:

A fluid reconfigurable intelligent surface (fRIS)-aided integrated sensing and communication (ISAC)
system is proposed to enhance multi-target sensing and multi-user communication. Unlike the
conventional RIS, the fRIS employs movable elements with adjustable positions, offering additional
spatial degrees of freedom. In this system, a joint optimization problem is formulated to minimize
sensing beampattern mismatch and symbol estimation error. An algorithm based on alternating
minimization is devised to handle the resultant non-convex problem, where the subproblems are solved
via augmented Lagrangian method, quadratic programming, semidefinite relaxation, and majorization-
minimization. A key challenge is that the element positions affect both incident and reflective
channels, leading to the high-order composite objective functions. As a remedy, the high-order terms
are transformed into linear and linear-difference forms by exploiting the structural characteristics
of fRIS and the channels. Numerical results demonstrate the superiority of the proposed scheme over
conventional RIS-aided ISAC and other benchmarks.

### C46. Minimal Distance Strategies for Sorting and Search-Based Approaches to Achieve Nearly Max-Log MAP Detection of Irregular APSK Signals

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605140
- Published: 2026-07-13

Abstract:

Irregular constellation points and labeling of the amplitude phase shift keying (APSK) constellation
lead the problem of soft-output detection of APSK signals to be very challenging. To fight against
such irregular APSK constellations, we previously took advantage of the concentric rings of
constellation points of APSK constellations and developed a low-complexity sorting and search (SAS)
detector to achieve exactly the maximum log-likelihood maximum a posteriori probability (max-log-
MAP) detection of arbitrary APSK signals. In this paper, we further exploit the nearly Gray labeling
of APSK constellations to propose three soft-output APSK detectors. Compared with the SAS detector,
our proposed detectors only need to traverse small numbers of APSK constellation points around the
received signals at insignificant error rate degradation. Our nearly max-log-MAP detectors are
demonstrated to require very low complexity in detecting the 16, 32, 64, 128-APSK signals adopted by
the DVB-S2X standard. Particularly, compared with the brute-force detector, our proposed L-best-SAS
detector is of fixed complexity and requires roughly about 10% of the computational complexity in
detecting the high-order 128-APSK signals. The feature of fixed and low complexity makes our
proposed nearly max-log-MAP APSK detectors attractive for efficient hardware implementation.

### C47. CSI Ratio Linearization for Accurate Water-Level Sensing Using Communication Signals

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605966
- Published: 2026-07-13

Abstract:

Accurate and real-time water level sensing is of critical importance to managing water-related
risks, such as flooding. The feasibility of using communication signals for water-level sensing has
recently been validated; however, significant challenges, including clock asynchrony and the low
signal power of water-surface reflections, remain. This paper proposes a novel water sensing scheme
based on channel state information (CSI) ratio to address these challenges. Based on rigorous
mathematical derivations and validation, we first introduce a novel linearization technique to the
conventional CSI ratio method. We then develop efficient estimation methods for Doppler and angle
parameters based on the Multiple Signal Classification algorithm, achieving significant coherent and
diversity processing gain. We further derive the Cramér-Rao lower bound for the multi-subcarrier-
based Doppler estimation, characterizing the system performance. Corroborated by extensive
simulation and experimental results, the proposed estimation methods not only approach performance
bounds but also outperform prior art by up to 93.4 percent in water level estimation, in emulated
real-world water environments.

### C48. Twin-Timescale 3C Resource Allocation for Semantic-Aware Vehicular Edge Computing Using Multi-Agent Graph Reinforcement Learning

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605139
- Published: 2026-07-13

Abstract:

Semantic-aware edge computing has exhibited tremendous potential for reducing communication-
computing-caching (3C) resource costs in vehicular networks through task-oriented semantic
extraction. However, environmental dynamics and uncertainties across heterogeneous timescales pose
critical challenges for 3C resource allocation in semantic-aware vehicular edge computing (VEC)
networks. To this end, this paper investigates a joint semantic content caching and semantic task
offloading problem in twin-timescale semantic-aware VEC scenarios, aiming to maximize the long-term
utility tradeoff between task execution latency and semantic cache hit ratio. First, twin-timescale
Decentralized Partially Observable Markov Decision Processes (Dec-POMDPs) are established, where
semantic content caching is optimized on a large timescale, while semantic offloading and bandwidth
allocation policies are learned on a small timescale. Subsequently, a novel twin-timescale 3C
resource allocation solution based on multi-agent graph reinforcement learning method is proposed.
Specifically, a Graphical Partial Reward Decoupling-aided Multi-Agent Proximal Policy Optimization
(GPRD-MAPPO) algorithm is proposed, which incorporates graph attention networks (GAT) and credit
assignment mechanism to decouple the irrelevant agents in cooperative learning by dynamically
identifying inter-agent graphical dependencies. Our simulation results verify the superiority of the
proposed solution in reducing task execution latency and improving semantic cache hit ratio over the
benchmarks in varying numbers of vehicles and diverse task characteristics.

### C49. Learning Ocean Channel Cartography: A Digital Twin Approach to Communication-Aware Autonomy for Maritime 6G

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605147
- Published: 2026-07-13

Abstract:

Autonomous underwater vehicle (AUV) swarms are fundamentally constrained by communication channels
whose quality varies sharply with position and depth. Conventional path planning treats connectivity
as a reactive constraint, causing mission failures when vehicles encounter dead zones from multipath
fading, thermal stratification, or acoustic shadowing. This paper presents Ocean Channel Cartography
(OCC), a framework that constructs persistent 3D channel quality maps via cooperative sensing and
Gaussian Process (GP) interpolation with an oceanographically-structured composite kernel.
Contributions include: 1) a composite GP kernel combining squared-exponential, periodic, and Matérn
components to encode large-scale stratification, thermocline-related vertical periodicity, and
bathymetric irregularities; 2) a hierarchical deep reinforcement learning (DRL) controller jointly
optimizing mission coverage, communication reliability, and energy through uncertainty-aware
rewards; 3) an adaptive multi-modal switching mechanism for acoustic, Magnetic Induction, and
optical transceivers; and 4) a collaborative multi-mission learning protocol refining a shared,
persistent map across deployments. Relative to an acoustic-only baseline, the multi-modal scheme
yields an aggregate throughput gain of $3.87\times \pm 0.21\times $ through spatial offloading.
Monte Carlo simulations show that the composite GP kernel reduces channel-map RMSE to 2.65 dB versus
3.52 dB (SE-only) and 3.57 dB (Matérn-only) averaged across eight environments (a $\approx 25\%$
reduction), with the largest environment-specific gain reaching $3.3\times $ in thermocline-
dominated regimes. Under the simulated evaluation setting, the hierarchical DRL controller retained
48.2% of the initial energy budget compared with 9.9% for a Flat MARL baseline (Table III), at 82.4%
vs. 86.4% mission progress. Multi-mission learning across three environments improves mission
completion from 36.0% to 70.0%. These results suggest OCC as a direction worth further study for
maritime 6G, with field validation identified as the essential next step.

### C50. Covert Performance Evaluation of Integrated OTFS Waveform Based on WFRFT and WFRWHT

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605138
- Published: 2026-07-13

Abstract:

Orthogonal Time Frequency Space (OTFS) modulation has been extensively researched for high-mobility
scenarios, where security and covertness become particularly critical due to their broad
applicability. In this paper, covert performance evaluations of an integrated OTFS waveform
framework are conducted, where low probability of intercept (LPI) and low probability of detection
(LPD) performance are revealed. Firstly, we propose an integrated OTFS waveform framework based on
Weighted Fractional Fourier Transform (WFRFT) and Weighted Fractional Walsh-Hadamard Transform
(WFRWHT), named as WFRFT-WFRWHT-OTFS, in order to include a wide range of waveform modes in a
unified framework such as OTFS, Orthogonal Time Sequency Modulation (OTSM), single carrier, as well
as other fractional domain modes. According to the dual-parameter adjustable characteristics, the
proposed waveform framework has stronger LPI performance than traditional single-mode waveforms.
Secondly, in order to enhance LPD performance, two spread spectrum modules including Direct Sequence
Spread Spectrum (DSSS) and self-encoded spread spectrum (SESS) are introduced in the integrated OTFS
framework, where power spectrum and cepstrum are deeply analyzed. Finally, a novel evaluation model
is also established to achieve a comprehensive evaluation for covert performance of the proposed
WFRFT-WFRWHT-OTFS framework as well as its spread spectrum pattern, where indicator selection,
weight calculation and ranking algorithm are sequentially implemented. Simulation results
demonstrate that, at the LPI level, third parties can not demodulate data effectively without the
exactly right dual-parameter of the proposed integrated framework. At the LPD level, the proposed
SESS extended integrated waveform exhibits significantly advantages in power spectrum and cepstrum.
In addition, taking more indicators into consideration, evaluation results are given according to
the constructed model, and thus more comparisons of covert performance under different conditions
can be achieved. In comparison with the latest advanced OTFS covert communication schemes, the
evaluation model proposed in this paper not only enables quantitative comparison of covert
performance, but also demonstrates the superiority of the proposed waveform framework.

### C51. Reduced Complexity Layered CPA List Decoders for Reed–Muller Codes

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605127
- Published: 2026-07-13

Abstract:

The recently proposed projection-aggregation (PA) decoder achieves near maximum-likelihood decoding
performance for decoding short-length and low-rate Reed-Muller (RM) codes. However, the high
computational complexity has a negative impact on the practicality of its implementation. This paper
proposes techniques, which are inspired by the layered decoding and the broadcast modification for
the belief propagation decoder used by the low-density parity-check codes, for the collapsed PA
(CPA) decoder. Proposed techniques have a negligible impact on the decoding performance while having
a 47% reduction in the average complexity at $E_{b}/N_{0}=2.5$ dB when decoding RM $(8,3)$ codes.
When extending the layered decoder to the Chase list decoder, reductions in the average complexity
(up to 40%) and the number of iterations (at least one iteration) are observed. Additionally, we
propose a quantized and normalized fast Hadamard transform (FHT), which reduces the bit-width from a
number equal to the number of stages in the FHT to a constant of 2, and a reformulated list decoding
metric, which reduces the bit-width by at least $5-r$ bits for RM $\left ({ m=7,r=3}\right)$ , RM
$\left ({ 7,4}\right)$ , and RM $\left ({ 8,3}\right)$ codes where $m$ is the code-length parameter
and $r$ is the order of RM codes, for the quantized layered CPA and the list decoders with less than
0.1 dB loss in decoding performance.

### C52. A SIC-Free Dual-Domain RSMA Strategy via AFDM–OFDM Coexistence for 6G Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605945
- Published: 2026-07-13

Abstract:

The integration of diverse waveforms and the development of non-orthogonal multiple access schemes
are essential to achieve the spectral efficiency and flexibility required in future 6G wireless
networks. Nevertheless, the joint design of waveform coexistence and multiple access remains
relatively unexplored. To address this gap, this paper introduces a novel rate-splitting multiple
access (RSMA) framework that avoids reliance on successive interference cancellation (SIC) by
separating signals directly in the waveform domain. Specifically, common messages are transmitted
using affine frequency division multiplexing (AFDM) and decoded in the affine domain, while private
messages are conveyed via orthogonal frequency division multiplexing (OFDM) and decoded in the
frequency domain. To ensure accurate channel estimation, two pilot designs are proposed: a clean
pilot scheme designed for high estimation accuracy, and a mixed pilot approach that integrates
pilots with data transmission to enhance spectral efficiency (SE). Furthermore, the proposed
approach is thoroughly evaluated in terms of peak-to-average power ratio, where a tailored power
allocation strategy is introduced, as well as SE and computational complexity. Simulation results
under diverse channel conditions, including multipath delay, Doppler spreads, and varying modulation
orders, demonstrate notable gains in bit error rate and computational complexity when compared with
existing SIC-free RSMA techniques.

### C53. Domain-Guided Soft Actor–Critic for Network Slicing in Cell-Free Massive MIMO Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605144
- Published: 2026-07-13

Abstract:

Cell-free massive multiple-input multiple-output (mMIMO), which eliminates cell edge effects and
enhances coverage and resource utilization, is suited for industrial Internet of things (IIoT)
applications. In user-centric cell-free mMIMO-based IIoT networks, joint optimization of network
slicing and access point (AP) selection is crucial for meeting diverse quality-of-service (QoS)
requirements. However, the joint optimization is challenging due to the coupling of resource
allocation decisions and typically imperfect channel state information. In this paper, we formulate
the joint AP selection and network slicing problem as a constrained Markov decision process (CMDP)
with a hybrid action space, and propose a deep reinforcement learning (RL) algorithm, domain-guided
hybrid soft actor-critic for CMDP (DG-HSA2C), to maximize the long-term proportional fairness in UE
transmission rates while ensuring their QoS across slices. DG-HSA2C integrates CMDP-based RL into a
hybrid action space by extending the Lagrangian multiplier method. To mitigate reward hacking, our
algorithm incrementally predicts future states and incorporates a domain-adaptation mechanism,
enhancing fairness in resource allocation and balancing performance across slices. Simulations
verify our algorithm’s effectiveness in achieving rate fairness among UEs and mitigating reward
hacking under the balance of QoS and rewards.

### C54. Gaussian-Elimination-Free Ordered Statistics Decoding via Pre-Stored Systematic Matrices

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11605941
- Published: 2026-07-13

Abstract:

This paper proposes an improved ordered statistics decoding (OSD) algorithm, termed OSD with pre-
stored systematic matrices (PSM-OSD), which completely avoids online Gaussian elimination by pre-
storing multiple systematic generator matrices (SGMs) and selecting one based on the received
sequence for decoding. To further improve the search efficiency, the local-constraint mechanism is
combined with the PSM-OSD, resulting in the LC-PSM-OSD. We then address three critical questions for
design: how many SGMs should be pre-stored, how they should be constructed, and how to select one
for decoding. For the first question, we introduce the notion of maximum reliable-information
coverage, which characterizes how well the pre-stored SGMs match the reliable bit positions. For
construction and selection, we introduce a Reed-Muller-based design to ensure high basis diversity,
and the sum-reliability strategy provides superior decoding performance among the tested selection
criteria. A saddlepoint-based analytical framework is developed to estimate both the frame error
rate (FER) upper bound and the average number of searches, enabling pre-stored matrix design without
exhaustive decoding simulations. We also prove that, with tailored early stopping and unlimited
maximum number of searches, the proposed algorithm is a non-exhaustive-search ML decoding algorithm.
Numerical results and analysis demonstrate that the proposed decoding algorithms are effective
across various coding schemes, including random linear codes, BCH codes, and 5G polar codes.
Moreover, the results show that the proposed LC-PSM-OSD can closely approach the finite-length
capacity over almost all code rates for the considered codes, and outperforms conventional OSD,
guessing codeword decoding (GCD), and LC-GCD.

### C55. Space Computing Power Networks: A Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11606283
- Published: 2026-07-13

Abstract:

Space Computing Power Networks (SCPNs), also termed as Satellite Comptuting Power Networks, as an
integration of satellite networks, orbital computing, and terrestrial infrastructure, have been
becoming an emerging architecture and attracting growing research attention during the past few
years. Beyond meeting the differentiated intelligent communication, computing, and caching service
requirements from users and terminals across space, air, ground, and sea, SCPNs hold significant
importance for space exploration, earth observation, environment monitoring, remote user activities,
and so on. There is no doubt that SCPNs will be the critical part of 6G to realize the ubiquitous
and seamless intelligence. However, compared to traditional Terrestrial Computing Power Networks
(TCPNs) and Satellite Computing Networks (SCNs), SCPNs holds the uniqueness, such as the cycled node
movements, hierarchical network topology, extremely large network scalability, ubiquitous resource
heterogeneity and constraints, and particular space computing environment. The system integration,
protocol optimization, service orchestration, and sustainable operation of SCPN have inspired many
meaningful research and projects. Considering existing survey papers mainly focus on scenarios of
TCPNs carrying large-scale and complex computing tasks, this paper presents a comprehensive survey
of state-of-the-art research on SCPN, covering various aspects ranging from system architecture,
applications and challenges, and diversified Quality of Service (QoS) metric analysis and
optimization. Finally, a number of potential future research directions have also been discussed to
enlighten more innovative works.

### C56. Tutorial on Large Language Model-Enhanced Reinforcement Learning for Wireless Networks

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11606384
- Published: 2026-07-13

Abstract:

Reinforcement Learning (RL) has shown remarkable success in enabling adaptive and data-driven
optimization for various applications in wireless networks. However, classical RL suffers from
limitations in generalization, learning feedback, interpretability, and sample efficiency in dynamic
wireless environments. Large Language Models (LLMs) have emerged as a transformative Artificial
Intelligence (AI) paradigm with exceptional capabilities in knowledge generalization, contextual
reasoning, and interactive generation, which have demonstrated strong potential to enhance classical
RL. This paper serves as a comprehensive tutorial on LLM-enhanced RL for wireless networks. We
propose a taxonomy to categorize the roles of LLMs into four critical functions: state perceiver,
reward designer, decision-maker, and generator. Then, we review existing studies exploring how each
role of LLMs enhances different stages of the RL pipeline. Moreover, we provide a series of case
studies to illustrate how to design and apply LLM-enhanced RL in low-altitude economy networking,
vehicular networks, and space–air–ground integrated networks. Finally, we conclude with a discussion
on potential future directions for LLM-enhanced RL and offer insights into its future development in
wireless networks.

### C57. Land-Then-Transport: A Flow Matching-Based Generative Decoder for Wireless Image Transmission

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11604027
- Published: 2026-07-10

Abstract:

Due to stringent requirements on data rate and reliability, image transmission over wireless
channels remains challenging for both classical layered designs and joint source–channel coding
(JSCC), particularly under low-latency constraints. By leveraging powerful learned image priors,
diffusion-based generative decoders can achieve strong perceptual quality under limited channel
budgets. However, they normally have high decoding latency due to iterative stochastic denoising. To
overcome this limitation and enable low-latency decoding, we propose a flow-matching (FM)-based
generative decoder under a new land-then-transport (LTT) paradigm, which tightly integrates the
physical wireless channel into a continuous-time probability flow. We first construct a Gaussian
smoothing path for AWGN channels whose noise schedule monotonically indexes the effective noise
levels, and derive a closed-form analytical teacher velocity field along this path. A deep neural-
network based student vector field is then trained via conditional flow matching (CFM), yielding a
deterministic, channel-aware ordinary differential equation (ODE) decoder with complexity linear in
the number of ODE steps; at inference time, it only requires an estimate of the effective noise
variance to set the ODE initialization time. We further show that Rayleigh fading and MIMO channels
can be converted, via linear MMSE equalization and singular-value-domain processing, into AWGN-
equivalent channels with calibrated effective starting times (the time $t^{\star } $ on the Gaussian
path whose noise level matches the effective channel noise). Thus the same probability path and
trained velocity field of AWGN decoders can be reused for Rayleigh and MIMO channels without
retraining. For a fixed number of complex channel uses per image, experiments on MNIST, Fashion-
MNIST, and DIV2K over AWGN, Rayleigh, and MIMO channels demonstrate that the proposed decoder
consistently outperforms JPEG2000 +LDPC, DeepJSCC, and diffusion-based baselines, while achieving a
favorable perceptual visual quality with as few as a small number of ODE steps. The results show
that the proposed LTT framework provides a deterministic, physically interpretable, and computation-
efficient solution for generative wireless image decoding for various channels.

### C58. 3-D Trajectory Optimization for Robust Direction Sensing in Movable Antenna Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11603908
- Published: 2026-07-10

Abstract:

This paper presents a novel wireless sensing system where a movable antenna (MA) continuously moves
and receives sensing signals within a three-dimensional (3-D) region to enhance sensing performance
compared with conventional fixed-position antenna (FPA)-based sensing. We show that the performance
of direction vector estimation for a target is fundamentally related to the 3-D MA trajectory in
terms of the mean square angular error lower-bound (MSAEB), which is adopted as a coordinate-
invariant performance metric. In particular, the closed-form expression of the MSAEB is derived as a
function of the trajectory covariance matrix. Theoretical analysis shows that two-dimensional (2-D)
antenna movement suffers from performance divergence for target direction close to the endfire
direction of the 2-D MA plane, whereas 3-D movement can achieve isotropic sensing performance over
the entire angular region. To achieve robust sensing performance, we formulate a min-max
optimization problem to minimize the maximum (worst-case) MSAEB over a given continuous angular
region wherein the target is located. An efficient successive convex approximation (SCA) algorithm
is developed to optimize the 3-D MA trajectory and obtain a locally optimal solution. Numerical
results demonstrate that the proposed 3-D MA sensing scheme is able to significantly reduce the
worst-case mean square angular error (MSAE) compared with conventional arrays with FPAs and MA
systems with 2-D movement only, thus achieving more accurate and robust direction estimation over
the entire angular region.

### C59. 6G Space-Air-Ground-Sea Integrated Networks: Outage and Ergodic Capacity Analysis

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11603906
- Published: 2026-07-10

Abstract:

The evolution of sixth-generation (6G) networks increasingly demands seamless and reliable
connectivity across heterogeneous and geographically dispersed environments, with maritime regions
remaining a major challenge due to vast coverage areas, limited terrestrial infrastructure, and
complex propagation conditions. In this paper, we investigate the capacity characteristics of space-
air-ground-sea integrated networks (SAGSINs) for maritime communications. Specifically, we consider
a SAGSIN system comprising a terrestrial base station (BS), a geostationary satellite, a decode-and-
forward (DF) relay, and maritime users randomly distributed according to a Poisson point process
(PPP). The relay, implemented by either an uncrewed aerial vehicle (UAV) or a large ship, serves
multiple maritime users, providing a unified framework for comparing heterogeneous relay platforms
and backhaul options. Based on this model, the system performance is analyzed under two
representative fading regimes: 1) quasi-static fading, where analytical expressions and tight upper
bounds are derived for the outage probability and corresponding outage capacity; and 2) block
fading, where closed-form ergodic capacity formulations are obtained to evaluate the long-term
average throughput. Extensive Monte Carlo simulations validate the theoretical analysis and quantify
the effects of key system parameters. Our results offer insights into the design and optimization of
high-reliability maritime communication links, providing guidelines for practical implementation and
future 6G SAGSINs development.

### C60. Movable-Antenna Trajectory Optimization for Wireless Sensing: CRB Scaling Laws Over Time and Space

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11603909
- Published: 2026-07-10

Abstract:

In this paper, we present a new wireless sensing system utilizing a movable antenna (MA) that
continuously moves and receives sensing signals to enhance sensing performance over the conventional
fixed-position antenna (FPA) sensing. We show that the angle estimation performance is fundamentally
determined by the MA trajectory, and derive the Cramér-Rao bound (CRB) of the mean square error
(MSE) for angle-of-arrival (AoA) estimation as a function of the trajectory for both one-dimensional
(1D) and two-dimensional (2D) antenna movement. For the 1D case, a globally optimal trajectory that
minimizes the CRB is derived in closed form. Notably, the resulting CRB decreases cubically with
sensing time in the time-constrained regime, whereas it decreases linearly with sensing time and
quadratically with the movement line segment’s length in the space-constrained regime. For the 2D
case, we aim to achieve the minimum of maximum (min-max) CRBs of estimation MSE for the two AoAs
with respect to the horizontal and vertical axes. To this end, we design an efficient alternating
optimization algorithm that iteratively updates the MA’s horizontal or vertical coordinates with the
other being fixed, yielding a locally optimal trajectory. Numerical results show that the proposed
1D/2D MA-based sensing schemes significantly reduce both the CRB and actual AoA estimation MSE
compared to conventional FPA-based sensing with uniform linear/planar arrays (ULAs/UPAs) as well as
various benchmark MA trajectories. Moreover, it is revealed that the steering vectors of our
designed 1D/2D MA trajectories have low correlation in the angular domain, thereby effectively
increasing the angular resolution for achieving higher AoA estimation accuracy.

### C61. 3D Extended Target Sensing in ISAC: Cramér-Rao Bound Analysis and Beamforming Design

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11603948
- Published: 2026-07-10

Abstract:

In high-resolution integrated sensing and communication (ISAC) systems, treating physically large
sensing targets as conventional point targets fails to capture their spatial shapes and leads to
severe sensing inaccuracies. To address this, this paper investigates a three-dimensional (3D)
extended target (ET) sensing framework in ISAC systems. We adopt a second-order truncated Fourier
series to model arbitrarily shaped 3D ET surfaces, and derive compact Cramér-Rao bounds (CRBs) for
estimating the ET’s parameters, including range, azimuth, elevation, orientation, and shape
coefficients. By revealing the explicit dependence of CRBs on the transmit covariance matrix, we
formulate two CRB-minimizing beamforming problems for multi-user ISAC with different communication
requirements: one subject to explicit per-user signal-to-interference-plus-noise ratio constraints,
and another governed by a system-level communication sum-rate constraint. These problems are solved
using semidefinite relaxation and successive convex approximation algorithms, respectively. To
reduce computational complexity, we further propose ISACBeam-GNN, a graph neural network featuring a
separate-then-integrate architecture to efficiently balance communication and sensing objectives.
Simulation results demonstrate that the proposed designs achieve superior trade-offs and improved
beampatterns compared to existing baselines, while ISACBeam-GNN provides an effective beamforming
alternative with good generalization capabilities.

### C62. Secure Degrees of Freedom for Wireless Networks With Multiple Full-Duplex Nodes Employing Variable Antennas and Collaborative Pilots

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11603937
- Published: 2026-07-10

Abstract:

This paper examines the secure degree of freedom (SDoF) bound of a wireless network, where multiple
legitimate full-duplex nodes communicate with each other while being wiretapped by a multiple
antenna eavesdropper. The network adopts the anti-eavesdropping channel estimation (ANECE) scheme to
realize physical security by using the channel estimation cost of Eve. Especially, the legitimate
node that completes channel estimation first begins receiving messages from its counterpart, such
that the eavesdropper requires more time for channel estimation. The secrecy rate and secret-key
rate (SKR) bound are shown to be equivalent to the sum of the transmission rate and channel-state-
information term. Then we employ the asymptotic limit analysis and properties of mutual information
to determine the optimal SDoF of the SKR upper and lower bounds, as well as the optimal SDoF of the
secrecy rate of the ANECE scheme. According to the analysis result, the secret-key generation scheme
is able to increase the achievable secrecy rate compared to secrecy message transmission. Besides,
by treating the number of the active transmit antennas on each node as a variable, the considered
scheme with the first-come first-served and feasible transmission antennas outperforms the ANECE
scheme with equal transmission and receive antennas. Especially, the SDoF of the considered scheme
increases with the number of legitimate nodes, while the existing ANECE scheme tends to zero due to
the effect of interference between the legitimate nodes.

### C63. Composable Multimodal Semantic Communication: A Lightweight Large AI Model Approach

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11603427
- Published: 2026-07-10

Abstract:

Multimodal semantic communication is a promising paradigm for enabling immersive intelligent
services in sixth-generation (6G) networks, yet existing studies lack flexible support for arbitrary
modality combinations and lightweight semantic knowledge modeling suitable for edge deployment. In
this paper, we investigate a lightweight large AI model (LAM)-empowered composable multimodal
semantic communication (CMSC) framework. Text is adopted as a semantic bridge to unify heterogeneous
modalities, while a flexible and learnable modality composition weighting mechanism enables
arbitrary combinations of image, audio, and video inputs to be aggregated into a communication-
oriented semantic representation. To enhance semantic robustness, a bottleneck-aware lightweight
semantic knowledge base is constructed by leveraging a frozen large language model with visual
prompts, where raw images or middle video frames are jointly used with textual semantics to mitigate
semantic ambiguity and compensate for semantic degradation caused by wireless channel impairments.
The enhanced semantics are encoded and transmitted over wireless channels, and multimodal signals
are reconstructed at the receiver via diffusion-based generation. Extensive experiments on real-
world datasets show that CMSC achieves a higher compression rate while maintaining comparable
transmission accuracy under both arbitrary and typical multimodal combinations, demonstrating its
effectiveness for flexible and lightweight multimodal semantic communication in 6G ubiquitous
intelligence.

### C64. Broad Beam Design for RIS-Assisted Massive MIMO Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602658
- Published: 2026-07-09

Abstract:

In reconfigurable intelligent surface (RIS)-assisted massive multiple-input multiple-output (MIMO)
broadcast systems, conventional narrow-beam designs fail when user locations are unknown and line-
of-sight (LoS) links are blocked. This paper investigates the design of spatially uniform broad
beams for both uni-polarized and dual-polarized RISs. Based on classical array theory, we model the
RIS power-domain array factor (PDAF) as the power spectrum of its configuration information, which
motivates us to propose an alternating direction method of multipliers (ADMM)-based optimization
framework. For active uni-polarized RIS, we minimize the mean square error (MSE) between the actual
and ideal omnidirectional PDAF under a tunable peak-to-average power ratio (PAPR) constraint,
considering both uniform linear array (ULA)- and uniform rectangular array (URA)-type RIS
configurations. For passive dual-polarized URA-type RIS, we minimize the complementary integrated
sidelobe level (CISL) in the frequency domain to synthesize phase-only configurations that achieve
spatially uniform coverage without amplitude control. All proposed algorithms can be efficiently
implemented using one-dimensional or two-dimensional fast Fourier transform (FFT) and inverse FFT
(IFFT) operations. Numerical experiments demonstrate that both proposed algorithms exhibit excellent
convergence and stability, and outperform state-of-the-art methods across multiple evaluation
metrics.

### C65. Two-Level Distributed Interference Management for Large-Scale HAPS-Empowered vHetNets

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602654
- Published: 2026-07-09

Abstract:

High altitude platform stations (HAPS) offer a promising solution for achieving ubiquitous
connectivity in next-generation wireless networks (xG). Integrating HAPS with terrestrial networks,
creating HAPS-empowered vertical heterogeneous networks (vHetNets), significantly improves coverage
and capacity and supports emerging novel use cases. In HAPS-empowered vHetNets, HAPS and terrestrial
network tiers can share the same spectrum, forming harmonized spectrum vHetNets that enhance
spectral efficiency (SE). However, harmonized spectrum vHetNets face major challenges, including
severe co-channel interference and scalability in large-scale deployments. To address the first
challenge, we adopt a cell-free multiple-input multiple-output (MIMO) network architecture in which
users are simultaneously served by multiple base stations using beamforming. However, beamforming
weight design leads to a nonconvex, high-dimensional optimization problem, highlighting the
scalability challenge. To address this second challenge, we develop a two-level distributed
proportional fairness beamforming weight design (PFBWD) algorithm. This algorithm combines the
augmented Lagrangian method (ALM) with a three-block ADMM framework. Simulation results demonstrate
the performance improvements achieved by integrating HAPS with standalone terrestrial networks, as
well as the reduced complexity and signaling overhead of the distributed algorithm compared to
centralized algorithms.

### C66. Outage Constrained Robust Transmission Design for RIS-Assisted Jittering UAV Communication

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602662
- Published: 2026-07-09

Abstract:

Uncrewed aerial vehicle (UAV) jitter reduces the accuracy of instantaneous channel state information
(CSI) estimation, thus degrading system performance. Meanwhile, although reconfigurable intelligent
surfaces (RISs) enhance system performance through a large number of low-cost passive elements,
acquiring instantaneous CSI for the RIS link demands significant pilot overhead. Consequently, in
RIS-assisted UAV communication systems, statistical CSI-based transmission schemes are essential for
practical operation. In this study, we propose a jitter-robust transmission design under an outage
constraint exploiting statistical CSI for an RIS-aided UAV-based system. The formulated problem is
decomposed into a joint beamforming problem and a scheduling problem. The joint beamforming problem
is intractable due to the probabilistic constraint. To convert it into a tractable form, we regard
the beam gain as a log-normal random variable and introduce the auxiliary constraints including the
closed-form expressions for beam gain moments. These closed-form expressions enable the reformulated
problem to be solved solely based on statistical CSI. Then, the non-convexity of the reformulated
problem is handled by an alternating optimization algorithm based on the penalty method and
successive convex approximation. Meanwhile, the scheduling problem is addressed via linear
programming. Finally, the proposed algorithm is completed by assigning the joint beamformers based
on the obtained scheduling variables. Numerical results demonstrate the validity of the
reformulation process and the strong robustness of the proposed scheme against jitter through the
significantly improved averaged outage constrained achievable rate.

### C67. Hybrid Precoding With Sub-6G and mmWave Cross-Band CSI Reconstruction via Deep Learning

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602656
- Published: 2026-07-09

Abstract:

Hybrid precoding is widely used in millimeter-wave (mmWave) multiple-input multiple-output (MIMO)
communication systems. However, its performance fundamentally relies on accurate channel state
information (CSI), which requires substantial pilot overhead to acquire. Additionally, existing
optimization- and search-based hybrid precoding schemes tend to be computationally complex,
especially in multiuser scenarios. To address these limitations, this paper proposes a multiuser
hybrid precoding (MHP) framework based on deep learning. This framework leverages the spatial
consistency between sub-6 GHz (sub-6G) and mmWave channels. It reduces pilot overhead and enables
efficient precoding design. The proposed framework comprises two cooperative subnetworks: HNet and
PNet. HNet is a U-Net-based architecture that employs convolutional neural network (CNN) modules
with hierarchical skip connections to integrate sub-6G CSI with a limited set of mmWave
measurements. This design facilitates the reconstruction of mmWave channels in a way that is both
structurally informed and physically consistent. Designed in accordance with the computational
structure of hybrid precoding, PNet learns to generate analog and digital precoders directly from
the reconstructed CSI. Simulation results demonstrate that the proposed approach significantly
reduces mmWave pilot overhead by up to 87.5%, requiring only about 10% of the high-frequency CSI
samples typically needed for full channel estimation. Despite this significant reduction in pilot
overhead, the proposed framework achieves hybrid precoding performance that remains close to that
obtained with full, high-frequency CSI under representative operating conditions.

### C68. Deep Learning-Enabled AFDM Receiver for Multi-Target Super-Resolution Sensing in High-Mobility ISAC Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602657
- Published: 2026-07-09

Abstract:

High-mobility wireless communication imposes stringent demands on Doppler resilience, driving
extensive research into robust waveforms. Affine frequency-division multiplexing (AFDM), a promising
integrated sensing and communication (ISAC) waveform, delivers superior communication performance in
large-Doppler channels, yet its native resolution in the discrete affine Fourier transform (DAFT)
domain often proves insufficient for high-precision sensing in dense-target scenarios. To address
this issue, we propose a deep learning-based oversampled AFDM receiver in the DAFT domain,
incorporating with cascaded neural networks to mitigate peak aliasing in dense-target environments.
We first derive the oversampled DAFT-domain signal model, then introduce a two-step framework, i.e.,
clustering followed by integrated target counting and peak estimation, each implemented by a
dedicated machine-learning module. Simulation results demonstrate that the proposed scheme
outperforms maximum-likelihood and sparse Bayesian learning baselines in ISAC metrics while reducing
computational complexity by at least twenty fold under multi-target sensing scenarios.

### C69. Affine-BCJR Detection for Affine Frequency Division Multiplexing

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602659
- Published: 2026-07-09

Abstract:

As an emerging waveform, affine frequency division multiplexing (AFDM) has shown great potential for
high-mobility communications by effectively combating doubly selective impairments caused by
multipath delay and Doppler shifts. However, fully exploiting its diversity gain critically relies
on efficient detection schemes. In this paper, we reveal that the AFDM channel in the affine domain
exhibits a sparse banded convolutional structure, which induces a finite-memory representation.
Leveraging this property, we reformulate the signal detection problem as a finite-state inference
task and establish a structure-driven detection framework, within which symbol-wise maximum a
posteriori (MAP) detection can be realized using BCJR algorithms. Building upon this framework, we
further propose a reverse Cuthill–McKee (RCM)-assisted BCJR algorithm to alleviate the high
detection complexity caused by large delay and Doppler spreads. By permuting the channel matrix, the
proposed method effectively reduces the memory length, thereby compressing the state space, while
preserving the MAP optimality, which is also theoretically justified. For channels with a larger
number of multipath components, we further develop a block partitioning strategy to enhance the
effectiveness of RCM-based reduction, along with an iterative detection scheme to compensate for the
performance loss due to matrix decoupling. Simulation results demonstrate that the proposed affine-
BCJR detection schemes significantly outperform existing methods in terms of error performance.

### C70. ISAC Systems With Realistic Compound-Gaussian Clutter: Detection Performance Analysis and Input Distribution Parameter Design

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602661
- Published: 2026-07-09

Abstract:

Integrated sensing and communication (ISAC) enables unified waveforms to simultaneously support
high-rate communication and high-precision sensing. However, the communication symbols are drawn
from a specific input distribution, whose inherent randomness inevitably degrades sensing accuracy,
resulting in a deterministic–random trade-off (DRT). Moreover, most existing analyses assume
clutter-free or idealized Gaussian environments, which diverge from realistic clutter conditions and
significantly compromise the reliability of performance characterization. To address these issues,
in this paper, we model clutter as a compound-Gaussian process that accounts for realistic amplitude
fluctuations. Under this model, we analyze both detection performance and achievable communication
rate. Specifically, we propose simplified likelihood ratio test (LRT)-based detectors for strong
clutter regimes and derive analytical expressions for the probability of detection (PD) and
probability of false alarm (PFA). In more general clutter scenarios, the analysis is extended to the
generalized LRT (GLRT) framework using both maximum likelihood (ML) and maximum a posteriori (MAP)
estimators. Since the MAP-GLRT distribution lacks a closed-form expression, a moment-matched
Gaussian approximation is adopted to enable analytical tractability. Then, to theoretically
substantiate the DRT, we investigate the impact of input distribution parameters on the average
sensing signal-to-clutter-plus-noise ratio (SCNR), which serves as a key metric for evaluating the
derived detection performance. Building on this relationship, we further formulate a joint
optimization over pilot power and data symbol statistics to enhance sensing performance under
communication rate constraints. Simulation results validate the theoretical analysis and the
performance advantage over conventional Gaussian-based detectors.

### C71. Variational Learning-Based Channel Estimators for Uplink Massive MIMO–OTFS Systems

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602660
- Published: 2026-07-09

Abstract:

We consider a massive multiple-input multiple-output orthogonal time-frequency space system with
fractional delay/Doppler, which induces block and burst sparsity respectively, along the delay-
Doppler (DD) and angular dimension of the delay-Doppler-angular (DDA) domain channel. This leads to
structured two-dimensional (2D) burst-block sparsity in the DDA channel. We capture this 2D sparsity
structure by constructing a novel user-coupled Gaussian mixture prior. We then use this 2D prior to
develop a coupled prior variational Bayesian learning (CPVBL) estimator for DDA channel, which
dynamically learns the coupling probabilities of neighboring channel entries in the burst. This
flexibility enables our prior to capture variable burst sizes, and effectively adapt to varying
burst sparsity patterns. The CPVBL has a high complexity due to high-dimensional covariance matrix
inversion. We then design a low-complexity fast CPVBL (F-CPVBL) algorithm, which updates parameters
of the significant channel entries alone. We numerically show that the CPVBL and F-CPVBL algorithms
vastly outperform their existing state-of-the-art counterparts. Crucially, F-CPVBL algorithm yields
this performance improvement by maintaining a similar runtime as that of the existing algorithms.

### C72. Accurate 4-D MIMO-OFDM ISAC Detection in V2X With Co-Channel Interference and Sensing Ghosts

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11602764
- Published: 2026-07-09

Abstract:

The integrated sensing and communication (ISAC) design in vehicle-to-everything (V2X) scenarios
introduces specific challenges for automotive radar sensing. For instance, the co-channel
interference (CCI) caused by communication tasks and the non-line-of-sight propagation from
multipaths generate false targets and sensing ghosts that do not exist in reality, thereby
compromising the accuracy of environmental detection by the ISAC system. In this paper, we focus on
accurate detection for four-dimensional (4D) multiple-input multiple-output (MIMO)-orthogonal
frequency-division multiplexing (OFDM) ISAC systems in V2X with CCI and sensing ghosts. First, we
propose a peak vector crossover product accumulation (PVCPA) algorithm for target detection while
simultaneously filtering out CCI false targets in the range-Doppler domain. Next, we introduce a
partial rotational invariance-based multiple signal classification (PRI-MUSIC) algorithm for near-
field direction of arrival (DoA) estimation. We also proposed a method that distinguishes real
scatterers from ghosts by further exploiting the ranges obtained by range-Doppler estimation and DoA
estimation. Experimental results demonstrate that the PVCPA algorithm is effective in CCI false
target filtering, and the PRI-MUSIC algorithm achieves high estimation accuracy with low
computational complexity, particularly for the range estimation, which in turn provides good ghost
suppression performance for the proposed method.

### C73. A Theory of Atomic Beamforming

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11602074
- Published: 2026-07-09

Abstract:

Leveraging the quantum advantages of highly excited atoms, Rydberg atomic receivers (RAREs)
represent a paradigm shift in microwave detection with extremely high sensitivity and broadband
tunability. However, existing studies often model RAREs as isotropic point receivers and neglect the
spatial variation of Rydberg atomic states within vapor cells, which can lead to inaccurate
characterization of their reception patterns. To address this issue, we theoretically analyze the
spatial response of a local-oscillator (LO) field-dressed RARE. Our results reveal that as the
vapor-cell length increases, a receiving beam aligned with the LO field is formed, and its beamwidth
is inversely proportional to the cell length. This finding enables atomic beamforming with only a
single atomic vapor cell to enhance signal-to-noise ratio. Furthermore, we analyze the maximum
beamforming gain of a single vapor cell by balancing the fundamental tradeoff between improved
spatial selectivity and increased laser attenuation in the atomic medium as the vapor cell length
becomes longer. To mitigate the beamforming-gain loss caused by laser attenuation, we further
propose a segmental-vapor-cell architecture. In this architecture, multiple short vapor cells are
arranged along the optical propagation path and separated by clear-air gaps. This design effectively
expands the reception aperture while keeping the total vapor-cell length, and hence attenuation
loss, fixed. As a result, it achieves a narrower beamwidth and higher beamforming gain than a
conventional single-vapor-cell receiver, as demonstrated by extensive numerical results.

### C74. Convergence of Over-the-Air Federated Learning With Imperfect Channel Estimates: A Unified View

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11600622
- Published: 2026-07-08

Abstract:

Over-the-air computation-assisted federated learning (OTA-FL) exploits the superposition property of
the wireless channel to markedly reduce the latency and bandwidth requirements of federated
learning. Devices adapt their transmit power to enable over-the-air aggregation of the local models.
However, imperfect channel state information (CSI) and power constraints distort the aggregated
model update at the receiver and affect the learning algorithm. We provide a novel, comprehensive
analysis of OTA-FL schemes, which encompasses scaled-down channel inversion (SCI), truncated channel
inversion (TCI), and controlled descent algorithm (CDA). Unlike prior studies that assume bounded
estimation errors, we study a more realistic model in which the estimation error has unbounded
support. Our analysis addresses both fixed and adaptive learning rates. While prior works on
imperfect CSI focus only on convergence in expectation for a specific scheme and assume fixed
learning rates, we provide technically stronger almost sure convergence guarantees for multiple
schemes when the number of devices is large. Extensive experiments on linear regression and CIFAR-10
classification validate our theory even for a small number of devices. Adapting the learning rate
leads to convergence even with very noisy estimates.

### C75. MUSE-FM: Multi-Task Environment-Aware Foundation Model for Wireless Communications

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11600615
- Published: 2026-07-08

Abstract:

Recent advancements in foundation models (FMs) have attracted increasing attention in the wireless
communication domain. Leveraging the powerful multi-task learning capability, FMs hold the promise
of unifying multiple tasks of wireless communication with a single framework. Nevertheless, existing
wireless FMs face limitations in the uniformity to address multiple tasks with diverse
inputs/outputs across different communication scenarios. In this paper, we propose a MUlti-taSk
Environment-aware FM (MUSE-FM) with a unified architecture to handle multiple tasks in wireless
communications, while effectively incorporating scenario information. Specifically, to achieve task
uniformity, we propose a unified prompt-guided data encoder-decoder pair to handle data with
heterogeneous formats and distributions across different tasks. Besides, we integrate the
environmental context as a multi-modal input, which serves as prior knowledge of environment and
channel distributions and facilitates cross-scenario feature extraction. Simulation results
illustrate that the proposed MUSE-FM outperforms existing methods for various tasks, and its prompt-
guided encoder-decoder pair facilitates few-shot adaptation to new task configurations. Moreover,
the incorporation of environment information improves the ability to adapt to different scenarios.

### C76. Delay-Aware Secure Offloading for RSMA-Assisted Mobile Edge Computing Networks

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11598000
- Published: 2026-07-07

Abstract:

In this paper, we investigate a rate-splitting multiple access (RSMA)-assisted secure mobile edge
computing (MEC) network, where an edge user (EU) employs the RSMA technique to securely offload its
computation task to multiple helper users (HUs) that may act as internal eavesdroppers.
Specifically, to ensure the confidentiality of task segments, each offloaded task segment to one HU
must remain confidential from unauthorized access by other HUs. In other words, each HU not only
functions as a legitimate receiver to decode its desired message but also as a potential internal
eavesdropper to intercept other HUs’ messages. In particular, we consider both internal non-
colluding and colluding eavesdropping scenarios. Under this setup, we aim to minimize the total
system latency by jointly optimizing the task offloading ratio, common-message transmission rate,
and precoder matrix, while satisfying the secure offloading and power constraints. To address the
resulting non-convex problem, we develop an iterative algorithm that integrates block coordinate
descent (BCD) and successive convex approximation (SCA). Numerical results demonstrate that the
proposed design outperforms existing benchmark schemes and highlights the advantages of RSMA in
enhancing security and efficiency in MEC networks.

### C77. Movable-Signal and Pinching-Antenna for Integrated Sensing and Communications

- Source: IEEE Transactions on Wireless Communications
- Link: http://ieeexplore.ieee.org/document/11597999
- Published: 2026-07-07

Abstract:

This paper studies sensing-centric multiuser integrated sensing and communications for a pinching-
antenna system with separated transmit and receive dielectric waveguides. We aim to meet strict per-
user downlink requirements and improve coded-reference sensing by jointly designing rate-splitting
signaling, power allocation, pinching locations on both waveguides, and carrier frequency under
ordering and minimum-spacing constraints and a total transmit-power budget. The problem is nonconvex
and highly oscillatory, so we propose a theory-guided bilevel framework with an inner RSMA resource
allocation subproblem and an outer geometry-frequency subproblem. We characterize coherence near
constructive frequency peaks and quantify how geometry-induced delay dispersion sets peak sharpness
and coherence bandwidth, which gives a rule for frequency-step control. We derive conservative
worst-user effective-gain guarantees that yield a tractable QoS feasibility certificate and a
closed-form warm start for the inner solver. We use a constraint-preserving outer update that
enforces ordering and minimum spacing, and we use coherence-aware trust-region frequency steps with
an inner routine initialized by the certificate. Simulations show consistent sensing gains under
strict QoS and outperform fixed geometry and geometry-only or frequency-only tuning.

### C78. Toward City-Scale Quantum Timing: Wireless Synchronization via Quantum Hubs

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11598901
- Published: 2026-07-07

Abstract:

This paper presents a novel wireless quantum synchronization framework tailored for city-scale
deployment using entangled photon pairs and passive corner cube retroreflector (CCR) arrays. A
centralized quantum hub, equipped with either a bulk or integrated nonlinear entangled-photon
source, emits photon pairs and directs one photon toward a target device while routing its twin to a
local reference unit. The target, equipped with a planar CCR array, reflects the incoming photon
without active circuitry, enabling secure round-trip quantum measurements for sub-nanosecond
synchronization and localization. We develop a comprehensive analytical model that captures key
physical-layer phenomena, including Gaussian beam spread, spatial misalignment, atmospheric
turbulence, and probabilistic photon generation. A closed-form expression is derived for the single-
photon detection probability under Gamma-Gamma fading, and its distribution is used to model photon
arrival events and synchronization error. Moreover, we analyze the impact of background photons,
SPAD detector jitter, and quantum generation randomness on synchronization accuracy and outage
probability. Simulation results confirm the accuracy of the analytical models and reveal key trade-
offs among beam waist, CCR array size, and background light. The proposed architecture offers a low-
power, infrastructure-free solution for secure timing in next-generation smart cities.

### C79. A Survey on Pinching-Antenna Systems: Optimization Techniques, Intelligent Designs, and Multifunctional Applications

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11598806
- Published: 2026-07-07

Abstract:

Mobile communication systems are undergoing a hardware-driven technological evolution, aiming to
enhance the controllability and programmability of wireless propagation. Recently, pinching antennas
(PAs) have emerged as an innovative flexible-antenna technology, capable of dynamically adjusting PA
positions along waveguides to construct line-of-sight (LoS) links and mitigate large-scale path loss
and LoS blockage. In parallel, integrating artificial intelligence (AI) into wireless system designs
and enabling multifunctional wireless services have become an inevitable trend. PA systems
particularly necessitate deep learning (DL)-enabled approaches due to their inherent optimization
complexity, while PAs’ ability to customize wireless channel characteristics supports the deployment
of multifunctional services. This article surveys the state-of-the-art studies to provide a
comprehensive overview PAs. We first outline the fundamental principles of PAs, classify existing PA
systems based on PA configurations, implementation schemes, and channel models, and summarize the
key analysis results. Subsequently, we present the reviews of classic optimization techniques for
PA-enabled information transmission, non-orthogonal multiple access (NOMA) schemes, and beyond
fifth-generation (B5G) technologies. Next, we introduce DL-enabled PA designs, covering unsupervised
learning, deep reinforcement learning (DRL), and convex-aided DL frameworks. We further summarize
PA-enabled multifunctional service designs tailored to scenarios including information security,
wireless powered networks, and integrated sensing and communication (ISAC). Finally, we highlight
the critical challenges, open issues, and promising future research directions for PAs.

### C80. Carrier-Assisted Entanglement Purification

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11595312
- Published: 2026-07-06

Abstract:

Entanglement distillation, a fundamental building block of quantum networks, enables the
purification of noisy entangled states shared among distant nodes by local operations and classical
communication. Its practical realization presents several technical challenges, including the
storage of quantum states in quantum memory and the execution of coherent quantum operations on
multiple copies of states within the quantum memory. In this work, we present an entanglement
purification protocol via quantum communication, namely a carrier-assisted entanglement purification
protocol, which utilizes two elements only: i) quantum memory for a single-copy entangled state
shared by parties and ii) single qubits travelling between parties. We show that the protocol, when
single-qubit transmission is noiseless, can purify a noisy entangled state shared by parties. When
single-qubit transmission is noisy, the purification relies on types of noisy qubit channels; we
characterize Pauli channels such that the protocol works for the purification. We address this
limitation by using multiple carrier qubits, and show that for any depolarizing channel with channel
fidelity greater than $1/2$ , the protocol’s fixed-point fidelity approaches unity as the number of
carriers increases. Our results significantly reduce the experimental overhead required for
distilling entanglement: the practical advantage is demonstrated through parameters directly related
to the capability of entanglement purification, such as noise in quantum memory, local measurements,
channel use, and entanglement fidelity. We envisage that the protocol would make long-distance pure
entanglement closer to a practical realization.

### C81. Reflecting on the Past: Anniversaries and Public History

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595303
- Published: 2026-07-06

Abstract:

For organizations and institutions, anniversaries provide a welcome opportunity to celebrate the
people and achievements that define our past, and consider the opportunities and possibilities that
define our future. They help us satisfy our natural urge to look back, reflect, and take stock. They
remind us of our shared identity and the strength and resilience of our community.

### C82. ComSoc Member and Global Activities: Shaping ComSoc by Members

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595475
- Published: 2026-07-06

Abstract:

In this issue of IEEE Communication Magazine, I am pleased to introduce Abbas Jamalipour, Vice
President for Member and Global Activities (MGA), who will share his plans for growing IEEE
Communication Society (ComSoc) membership and for improving the services offered to our members even
further by creating a ComSoc community, leveraging diversity, and empowering local Chapters and
Student Branches.

### C83. Quantum Advantage in Locally Differentially Private Hypothesis Testing

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11595015
- Published: 2026-07-03

Abstract:

We consider a private hypothesis testing scenario, including both symmetric and asymmetric testing,
based on classical data samples. The utility is measured by the error exponents, namely the Chernoff
information and the relative entropy, while privacy is measured in terms of classical or quantum
local differential privacy. In this scenario, we show a quantum advantage with respect to the
optimal privacy-utility trade-off (PUT) in certain cases. Specifically, we focus on distributions
referred to as smoothed point mass distributions, along with the uniform distribution, as
hypotheses. We then derive upper bounds on the optimal PUTs achievable by classical privacy
mechanisms, which are tight in specific instances. To show the quantum advantage, we propose a
particular quantum privacy mechanism that achieves better PUTs than these upper bounds in both
symmetric and asymmetric testing, specifically under stringent privacy constraints and small
discrete data alphabet sizes ranging from 3 to 9. The proposed mechanism consists of a classical-
quantum channel that prepares symmetric informationally complete (SIC) states, followed by a
depolarizing channel.

### C84. IEEE ComSoc Publications

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595476
- Published: 2026-07-03

Abstract:

null

### C85. A Look Back

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595474
- Published: 2026-07-03

Abstract:

null

### C86. ComSoc Training

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595302
- Published: 2026-07-03

Abstract:

null

### C87. 2026 Conference Calendar

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595485
- Published: 2026-07-03

Abstract:

null

### C88. Global Communications Newsletter

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595289
- Published: 2026-07-03

Abstract:

This article opens the series of interviews with the Officers of the IEEE ComSoc Member and Global
Activities (MGA) Council for the term 2026–2027, which is published every month in the Global
Communications Newsletter.

### C89. IEEE App.

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595449
- Published: 2026-07-03

Abstract:

null

### C90. Series Editorial: Network Softwarization and Management

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595440
- Published: 2026-07-03

Abstract:

The IEEE Communications Magazine Series on Network Soft-warization and Management is a timely source
of in-depth, cutting-edge articles on state-of-the-art technologies and solutions in two fields
highly relevant to today's Communication Networks and the future. On the one hand, Network
Softwarization advocates architectures in which software, AI, and programmability are key to
implementing network functions, protocols, and services, and in which these are decoupled from the
underlying infrastructure, fostering unprecedented levels of flexibility, abstraction, automation,
and intelligence. On the other hand, Network Management aims to integrate fault, configuration,
accounting, performance, and security (FCAPS) capabilities into the network through automatic,
autonomic, or self-management features, often leveraging Network Softwarization, AI, and data-driven
automation.

### C91. ComSoc Education

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595442
- Published: 2026-07-03

Abstract:

null

### C92. ComSoc CTN

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595434
- Published: 2026-07-03

Abstract:

null

### C93. Women in Engineering

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595451
- Published: 2026-07-03

Abstract:

null

### C94. ComSoc Technical Committees

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595288
- Published: 2026-07-03

Abstract:

null

### C95. IEEE Innovation Testbed

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595300
- Published: 2026-07-03

Abstract:

null

### C96. TechRxiv

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595304
- Published: 2026-07-03

Abstract:

null

### C97. Mathworks—Medical

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595477
- Published: 2026-07-03

Abstract:

null

### C98. Front cover

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595461
- Published: 2026-07-03

Abstract:

null

### C99. ComSoc Open Journal

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595439
- Published: 2026-07-03

Abstract:

null

### C100. Table of Contents

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595473
- Published: 2026-07-03

Abstract:

null

### C101. Series Editorial: Design and Implementation of Devices, Circuits, and Systems

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595448
- Published: 2026-07-03

Abstract:

The Design and Implementation of Devices, Circuits, and Systems Series plays an important role in
today's communication landscape, where rapid technological progress has made circuits and devices
increasingly complex and advanced. This series aims to shed light on the issues, challenges, and
requirements related to the design and implementation that shape next generation systems. As
information and communication technologies (ICT) have evolved over recent decades, they have enabled
smarter environments and supported a broad range of modern applications. This July issue of the
Series features four articles that focus on advances in design and implementation of wireless
communication systems in the context of ultra-reliable low-latency communications (URLLC) for 6G,
microwave communications, reconfigurable intelligent surface (RIS) based technologies, and Massive
MIMO system for 6G.

### C102. ComSoc Membership

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595452
- Published: 2026-07-03

Abstract:

null

### C103. Advertisers Index

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595472
- Published: 2026-07-03

Abstract:

null

### C104. IEEE Xplore

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595301
- Published: 2026-07-03

Abstract:

null

### C105. IEEE Access

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11595433
- Published: 2026-07-03

Abstract:

null

### C106. Advancing Radio Map Construction and Obstacle Sensing: An Integrated Generative Framework in THz Band

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589366
- Published: 2026-07-01

Abstract:

Owing to the blockage sensitivity of terahertz (THz) signals, the radio maps in THz band, which
embed obstacle information, are well-suited for sensing. However, conventional approaches to radio
map construction suffer from poor generalization due to the sparse deployment of THz sensors and the
vast space of obstacle attributes, which directly affect obstacle sensing. To address the
generalization challenge, we formulate an integrated obstacle sensing and radio map construction
problem in THz band, which considers the probability distribution of obstacle layouts and leverages
the mutual enhancement of obstacle sensing and radio map construction. Harnessing generative 11
models’ ability to approximate data distributions, we propose an integration framework based on a
conditional generative adversarial network (CGAN) to solve this problem. Hence, the framework learns
and approximates the distributions of received signal strength (RSS) and obstacle layout, thereby
enabling better generalization. Furthermore, by recognizing the shared environmental semantics
across radio maps corresponding to different THz beam directions, we introduce a novel voting-based
sensing scheme, which is incorporated into the integration framework. Simulation results demonstrate
that the proposed framework outperforms non-integrated baselines in both construction and sensing,
achieving up to 20.8% and 30.5% reductions in mean squared error (MSE), respectively.

### C107. An Adaptive MIMO Optical Multi-Color Transceiver for Underwater Communication Links

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589372
- Published: 2026-07-01

Abstract:

Multiple-Input Multiple-Output (MIMO) optical wireless communication systems have emerged as a
promising solution for high-speed data transmission in underwater environments. Underwater MIMO
optical systems can overcome these challenges by utilizing multiple Light Emitting Diodes (LEDs) at
the transmitter and photodetectors at the receiver, enabling enhanced spatial multiplexing and
diversity. The use of MIMO significantly improves the data rate, robustness, and overall efficiency
of underwater communication networks. This paper focuses on the design and optimization of a MIMO-
based optical wireless underwater communication system, where the transmitter is equipped with
several LEDs operating at different wavelengths, and the receiver comprises multiple photodiodes,
each paired with wavelength-selective optical filters. Spatial equalization is then applied in the
electrical domain to reduce the residual crosstalk. We provide both numerical results and small-
scale testing to show the effectiveness of the proposed system.

### C108. Achievable Rate for FMCW-Based Optical Wireless Integrated Sensing and Communication: Asymptotic Analysis and Envelope Design

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589403
- Published: 2026-07-01

Abstract:

Optical wireless integrated sensing and communication (OW-ISAC) is rapidly burgeoning as a
complement and augmentation to its radio-frequency counterpart. In this paper, the achievable rate
is analyzed to guide the envelope design of a coherent OW-ISAC system based on frequency-modulated
continuous wave (FMCW). First, an ambiguity-function-based sensing algorithm is developed in the
FMCW-based OW-ISAC system, where a harmonic-mean constraint on the transmitted envelope quantifies
the coherent sensing performance. Subsequently, by defining a well-posed mathematical channel
subject to the harmonic-mean constraint, lower and upper bounds for the sensing-constrained
achievable rate are derived, based on which asymptotic expressions are presented for both low and
high signal-to-noise-ratio (SNR) regions. Moreover, the analysis of achievable rate guides the FMCW
envelope design based on pulse-amplitude modulation (PAM), whose rate-approaching capabilities are
demonstrated by numerical results. Furthermore, simulations reveal the trade-off between
communication and sensing functionalities. In summary, the analysis of sensing-constrained
achievable rate provides insights into both the optimality and the practicality of OW-ISAC system
design.

### C109. Transmissive RIS-Enabled Base Station for ISAC With Angle-Sensitive Effect

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589448
- Published: 2026-07-01

Abstract:

Most existing studies on reconfigurable intelligent surface (RIS)-assisted integrated sensing and
communication (ISAC) networks simplistically assume a constant-modulus constraint for RIS phase
shift while neglecting angle-sensitive effect, leading to a significant deviation between theory and
practice. Also, these works largely fail to consider the potential enhancement of sensing-assisted
communication. In this paper, a sensing-assisted communication ISAC scheme is proposed, where a
transmissive RIS (T-RIS)-enabled base station architecture with angle-sensitive effect is
incorporated and efficient ISAC algorithms are carefully designed. Specifically, we establish a
T-RIS-enabled low-altitude ISAC system model accounting for angle-sensitive effect and propose an
uplink sensing-aided downlink communication ISAC protocol. Moreover, by leveraging the Jacobi-Anger
expansion to decouple user azimuth and elevation angles, we develop a linear-complexity 3D
positioning algorithm that imposes no special requirements on T-RIS phase configuration, combined
with the least squares method. Additionally, based on estimated users’ positions, we design a joint
power control and T-RIS phase shift optimization algorithm using the Lagrangian dual method, block
coordinate descent framework, and alternating direction method of multipliers to maximize downlink
sum-rate. A prototype system is implemented and evaluated in terms of positioning accuracy and
multi-user sum-rate. Simulation and experimental results demonstrate that, compared to baseline
schemes, our approach achieves a 45% sum-rate improvement while reducing the required number of
T-RIS elements by 34% for equivalent performance.

### C110. Importance-Based Base Station Activation for CoMP-Enabled Ultra-Dense Networks

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11592497
- Published: 2026-07-01

Abstract:

In this paper, we introduce a novel importance-based station (BS) activation scheme for the multi-
tier coordinated multi-point (CoMP)-enabled ultra-dense network (CUDN). We first define a BS
activation parameter by considering the BS cooperation set sizes of the users associable with the
typical BS. To analyze the BS activation probability for this proposed scheme, we apply Reciprocal
Inverse Gaussian (RIG) approximation to deal with the discrete nature of the number of cooperating
BSs. Using this probability, we also derive an expression for the coverage probability of CUDN with
our proposed BS activation scheme. Using simulations, we verify our analysis and also investigate
the performance of multi-tier CUDN in terms of coverage probability, area spectral efficiency (ASE),
and network energy efficiency (NEE). We also show that the proposed BS activation scheme can
outperform the existing traffic-aware BS activation scheme.

### C111. Quorum-Sensing MAC for Ultra-Low-Power 6G Environmental Sensor Networks Achieving Certified Band-Criticality With SIR-Gossip Control

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589389
- Published: 2026-07-01

Abstract:

We propose the Susceptible-Infectious-Removed (SIR)–Gossip Criticality Controller (SGCC), a
device–side, metric–first architecture for quorum–sensing MAC in ultra–low–power 6G environmental
sensing that directly minimizes band–criticality and certifies performance via a gap margin and a
design inequality that links network error, target tolerance, a minimum gain, and bias, yielding an
explicit exponential tail on band violations and a finite entry index. The SGCC blends a Lambert–W
critical–manifold baseline that provides closed–form controls with a curvature–corrected
reproduction operator and a barrier–safe Newton–on–gossip update. The consensus plane uses dithered,
quantized push–sum dimensioned by the Dobrushin mixing coefficient, while a robust SOC PHY guard and
refractory damping ensure reliability and stability under partial observability of channel and
propagation parameters. In the simulation, the proposed SGCC tightens the band from 0.231 to 0.048
(79.2% reduction), improves goodput–per–watt from 11.2 to 18.7 kb/s/W (+ 67%), turns the reliability
margin from −0.08 to + 0.21, lowers consensus–error contraction from 1.00 to 0.28 (72% reduction),
and maintains a control–plane cost near 0.14 bits/bit. Against state-of-art methods, it attains the
tightest band (0.048 vs. 0.052 best competitor) with the highest efficiency.

### C112. Metasurface-Enabled Extremely Large-Scale Antenna Systems: Transceiver Architecture, Physical Modeling, and Channel Estimation

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589396
- Published: 2026-07-01

Abstract:

Extremely large-scale antenna arrays (ELAAs) have emerged as a pivotal technology for meeting the
unprecedented performance demands of next-generation wireless communication systems. To
substantially enhance their practicality, we propose metasurface-enabled extremely large-scale
antenna (MELA) systems–novel transceiver architectures that employ reconfigurable transmissive
metasurfaces to realize an efficient over-the-air RF-to-aperture coupling and phase-control
mechanism. This architecture eliminates the bulky switch matrices and costly phase-shifter networks
typically required in conventional solutions. This paradigm shift supports the expansion of both RF
chains and antenna elements and improves the flexibility of system integration. Physically grounded
models are developed to characterize electromagnetic field propagation through individual
transmissive unit cells, capturing the fundamental physics of wave transformation and transmission.
Additionally, distance-dependent approximate models are introduced, exhibiting structural properties
conducive to efficient parameter estimation and signal processing. Based on the channel model, a
two-stage channel estimation framework is proposed for the scenarios comprising users in the hybrid
near- and far-fields. In the first stage, a dictionary-driven beamspace filtering technique enables
rapid angular-domain scanning. In the refinement stage, the rotational symmetry of subarrays is
exploited to design super-resolution estimators that jointly recover angular and range parameters.
An analytical expression for the half-power beamwidth of MELA is derived, revealing its near-optimal
spatial resolution relative to conventional ELAA architectures. Numerical experiments further
validate the high-resolution of the proposed channel estimation algorithm and the fidelity of the
electromagnetic model, positioning the MELA architecture as a competitive solution for ELAA
deployment.

### C113. Low-Latency Satellite-to-Device Interference Detection: A Statistical Change Detection Approach

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589400
- Published: 2026-07-01

Abstract:

Effective management of co-channel terrestrial interference is of paramount importance for the
practical deployment of Satellite-to-Device (S2D) communication. However, the intermittent nature of
this interference renders traditional mitigation paradigms—which rely on slow channel
estimation—ineffective creating a critical need for low-latency detection. This paper aims to
address this challenge by leveraging the classic quickest change detection theory to detect the
onset of interference with minimal delay. Specifically, we first reformulate the physical problem of
interference onset into a tractable statistical problem: detecting an abrupt change from a Rayleigh
distribution to a Rician distribution. Based on this framework, we develop a suite of on-line
detectors: an optimal cumulative-sum-based (CUSUM-based) scheme for the known direction of arrival
(DoA) case, and a robust generalized likelihood ratio (GLR)-based detector for the practical
unknown-DoA scenario. To ensure feasibility on user devices, we further devise two low-complexity
variants: the window-limited GLR (WL-GLR), which achieves constant-order complexity via a sliding
data window, and a novel quantized WL-GLR, which replaces costly DoA estimation with an efficient
search over a finite set of candidate directions. Numerical results show that our proposed schemes
can detect the interference with a small delay and a low false alarm rate. Our work thus
theoretically and numerically verifies the feasibility of applying statistical change detection for
enabling rapid and reliable interference management in S2D systems.

### C114. Co-Design of Communication, Computing, and Control for Task-Oriented Industrial Cyber-Physical Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589394
- Published: 2026-07-01

Abstract:

Cloud-fog automation (CFA) enables the tight integration of communication, computing, and control
for next-generation industrial cyber-physical systems (ICPS), but it also introduces new challenges
in multi-domain resource coordination. This paper proposes a task-oriented co-design framework for
joint communication, computing and control in CFA-enabled ICPS, where fog nodes support task
offloading and real-time control, while a cloud node performs computation-intensive control
processing. To characterize information freshness, we derive age-of-information (AoI) expressions
that jointly capture communication and computing delays, and construct an average total cost
function that reveals the coupling among communication, computing and control. Under imperfect
channel state information, we formulate a joint task scheduling and resource allocation problem to
minimize the average total cost, subject to the control stability, AoI constraint, transmit power
limits, and computing capacity. By analyzing the impact of AoI on control performance, an upper
bound on the average total cost is derived using optimal linear-quadratic regulator control.
Leveraging Lyapunov optimization, the long-term problem is transformed into a per-slot optimization,
which is efficiently solved via an iterative algorithm combining $S$ -procedure and sequential
convex approximation. Simulation results demonstrate that our proposed scheme significantly reduces
the average total cost by 13.9% compared with the conventional random access scheme, while
effectively improving control performance and resource efficiency in ICPS.

### C115. Performance Analysis of SIMO-FSO Systems With Coupled Pointing Errors and Correlated Lognormal Turbulence

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589373
- Published: 2026-07-01

Abstract:

This paper investigates the performance of single-input multiple-output (SIMO) free space optical
(FSO) systems under correlated lognormal atmospheric turbulence and coupled pointing errors caused
by univariate beam displacement. In practical SIMO-FSO systems, geometric loss becomes correlated
across receiver lenses due to shared pointing jitter, while atmospheric turbulence fading is also
spatially correlated depending on lens spacing. By accurately accounting for these two dominant
correlation sources, we derive approximate closed-form expressions for the outage probability,
average bit error rate (BER), and ergodic capacity using the Fenton Wilkinson (FW) method and
Gaussian-Hermite quadrature rule (GHR). Furthermore, based on the formal definition of geometric
loss, we rigorously derive the exact diversity order, revealing that it is independent of the number
of receiver lenses and is fundamentally limited by pointing jitter. Numerical results validate the
analytical accuracy and demonstrate that increasing lens spacing effectively mitigates correlation
and improves outage probability and BER in the mid-to-high signal-to-noise ratio (SNR) regime, while
the associated ergodic capacity loss can be compensated by increasing the number of lenses. The
proposed framework further enables the numerical determination of the optimal lens spacing that
minimizes the average BER in SIMO-FSO systems.

### C116. A Comprehensive Survey on Cybersecurity Challenges and Defenses for Integrated Air, Ground, and Underwater Autonomous Vehicle Systems

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11589254
- Published: 2026-07-01

Abstract:

The rapid deployment of autonomous systems, including Connected Autonomous Vehicles (CAVs), Unmanned
Aerial Vehicles (UAVs), and Autonomous Underwater Vehicles (AUVs), is enabling coordinated cross-
domain operations across transportation, defense, environmental monitoring, and emergency response
applications. However, the integration of such heterogeneous platforms introduces significant
cybersecurity challenges arising from complex architectures, diverse communication technologies,
dynamic operational conditions, and data-driven autonomous decision-making. Existing cybersecurity
studies and defense mechanisms often focus on specific autonomous platforms or limited security
layers, providing insufficient analysis of integrated cybersecurity interactions across
heterogeneous UAV, CAV, and AUV environments. In this survey, we present a comprehensive analysis of
cybersecurity threats, vulnerabilities, and defense mechanisms for integrated UAV, CAV, and AUV
systems across single-domain, dual-domain, and fully integrated tri-domain operational scenarios.
The survey systematically examines security challenges spanning physical, sensing, communication,
network, control, and application layers, together with cross-domain attack propagation and
collaborative security dependencies. In addition, we review machine learning-based intrusion
detection techniques for integrated UAV, CAV, and AUV systems and present HybridEnsemble-ID as an
example of a hybrid cybersecurity framework that integrates supervised, unsupervised, semi-
supervised, and reinforcement learning approaches for adaptive threat detection in heterogeneous
autonomous environments. Furthermore, we consolidate publicly available datasets, simulation
platforms, emulators, and hardware-in-the-loop testbeds to support reproducible evaluation and
benchmarking of cybersecurity mechanisms for integrated autonomous systems. Finally, we identify
open challenges and future research directions, including unified cross-domain evaluation
frameworks, deployment-oriented security validation, adaptive defense architectures, and
standardized benchmarking methodologies for resilient cross-domain autonomous operations.

### C117. QCLight: A Unified Quantum-Classical Optical Communication System via BB84 and Pulse Position Modulation

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11589291
- Published: 2026-06-30

Abstract:

We propose QCLight (Quantum-Classical Light), a unified quantum-classical optical communication
system that simultaneously supports classical data transmission and quantum key distribution (QKD)
over a shared free-space optical (FSO) link. The system employs a novel Bennett–Brassard 1984 (BB84)
with pulse position modulation scheme that embeds polarization-encoded qubits and time-bin-encoded
classical symbols into a common symbol frame, enabling physical-layer integration and hardware
reuse. A full transceiver architecture is developed, combining polarization-resolved encoding with
time-multiplexed photon detection to jointly decode quantum and classical information using a shared
single-photon detection chain. To assess system performance under realistic conditions, we develop a
comprehensive analytical framework that captures key impairments including photon-counting noise,
detector dead time, atmospheric turbulence (modeled via Gamma-Gamma fading), and pointing errors.
Closed-form expressions are derived for critical metrics such as the symbol error rate (SER),
achievable mutual information, quantum bit error rate (QBER), and secret key rate (SKR),
incorporating dead-time-limited Poisson statistics and fading distributions via Meijer- $G$
functions. Theoretical predictions are validated through Monte Carlo simulations, confirming that
QCLight enables secure and efficient dual-purpose communication in photon-starved UAV and satellite-
ground FSO scenarios.

### C118. Near-Field Low-Complexity Sensing for Reconfigurable Holographic Surfaces With Hardware Constraints

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589360
- Published: 2026-06-30

Abstract:

Reconfigurable holographic surfaces (RHS) have emerged as a promising enablers for Integrated
Sensing and Communication (ISAC) owing to their ultra-dense electromagnetic control capability. In
this work, we consider near-field multi-user localization as a key ISAC function. However, hardware-
induced phase-shift constraints and complex-plane coupling effects severely degrade the performance
of classical subspace-based estimators such as multiple signal classification (MUSIC). In this work,
we analytically characterize the impact of practical phase-shift constraints on the MUSIC spectrum
and reveal the resulting pseudo-peak and angular bias phenomena. To address these challenges, we
propose a hierarchical sensing framework that integrates subspace estimation with sparsity-aware
recovery. Specifically, we introduce a regularized orthogonal matching pursuit (ROMP)-assisted
multi-sector sensing mechanism that exploits directional sparsity and sector-level structural
partitioning of RHS, enabling robust multi-user angle-of-arrival (AoA) estimation under limited-
resolution hardware. Furthermore, to alleviate near-field distance estimation bias, we design a
nonlinear fusion estimator that aggregates angle observations from multiple local far-field sectors
using confidence-weighted integration based on sector-specific priors. A confidence-aware sector
selection scheme is also developed to suppress unreliable observations without relying on data-
driven learning models. Extensive Monte Carlo simulations demonstrate that our method achieves over
80% reduction in root mean square error (RMSE) localization compared to conventional MUSIC and
least-squares schemes, and maintains meter-level accuracy even under severe hardware distortions and
sector limitations.

### C119. Implicit Semantic-Aware Communication Based on Hypergraph Reasoning

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589369
- Published: 2026-06-30

Abstract:

Semantic-aware communication has emerged as a transformative paradigm for next-generation
communication systems, shifting the fundamental goal from transmitting bit-level symbols to reliably
recovering and understanding the semantic meaning of information. Previous studies have demonstrated
that representing the semantic content of source messages as graph-based structures can
significantly improve communication efficiency and the accuracy of semantic inference at the
receiver. However, existing solutions typically employ graphs that capture only pairwise
relationships, thereby neglecting higher-order implicit correlations commonly observed in real-world
scenarios, such as group interactions, multi-entity associations, and complex relational contexts.
This limitation reduces semantic expressiveness and makes semantic inference susceptible to
ambiguity and performance degradation, particularly under noisy or corrupted channel conditions. To
address these issues, this paper proposes a novel hypergraph-based implicit semantic reasoning
framework, called HISR, which leverages hypergraphs to represent complex multi-entity relationships
among semantic knowledge entities. In HISR, entities and their associated higher-order relations are
mapped into dedicated semantic subspaces tailored to distinct relational contexts. This design not
only disentangles diverse semantic interactions to mitigate the over-smoothing effects commonly
found in traditional graph embedding methods but also enables robust semantic inference even when
partial information loss occurs during transmission. Experimental results show that the proposed
HISR achieves up to a 36.6% improvement in implicit semantic interpretation accuracy over the state-
of-the-art baseline, confirming its ability to enhance the reliability of semantic inference while
preserving the expressive advantage of hypergraph-based modeling.

### C120. Relaxing Fairness for Improved User-Wise Error Performance in Constructive Interference Precoding

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589384
- Published: 2026-06-30

Abstract:

Symbol-level precoding (SLP) with constructive interference (CI) in a multi-user multiple-input
single-output system is investigated under different objective functions. Instead of using the
conventional max-min objective, which provides absolute fairness in terms of user-wise signal-to-
noise ratio (SNR) performance, the objective is relaxed using arithmetic, geometric, and harmonic
mean functions. This approach avoids strictly limiting the performance of all users to the level of
those with the most adverse channel conditions, as happens with the conventional max-min objective.
SLP-CI precoder designs for PSK and QAM constellations with a general concave objective function are
first provided, followed by specialized solutions for the proposed mean functions through solving
their respective dual problems. In particular, the harmonic mean objective was found to provide
significantly improved overall symbol error rate performance, with only a marginal detriment to the
weakest users in the system. Finally, the introduction of controlled perturbation in the SLP-CI
design, along with a corresponding heuristic approach, is considered to enhance low-SNR performance.
The proposed schemes are evaluated through simulations, highlighting significant improvements
compared to the conventional max-min approach.

### C121. Side-Information-Aided Deep Unfolding Network for Hybrid-Field Channel Estimation of Wideband Terahertz Ultra-Massive MIMO Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589375
- Published: 2026-06-30

Abstract:

Terahertz (THz) ultra-massive multiple-input multiple-output (UM-MIMO) systems are promising to
fulfill the increasing demands of the sixth generation (6G) wireless communications. However,
accurate channel estimation in the THz band remains a significant challenge due to the inherent
characteristics of hybrid near-field and far-field propagations. Additionally, the performance of
traditional compressed sensing (CS)-based channel estimation methods degrades considerably in the
UM-MIMO case. In this work, a side-information-aided dynamic threshold network (SIDT-Net) is
proposed for channel estimation in wideband THz UM-MIMO system, which implements the high-
dimensional sparse reconstruction with limited pilot overhead by integrating side information and
learnable threshold with CS-based deep unfolding networks. The application of side information
allows the SIDT-Net to send large volumes of information between adjacent phases, substantially
augmenting the estimation accuracy and network performance. The SIDT-Net also employs the multi-
scale feature extraction method and residual-aided attention mechanism to adaptively emphasize
informative features. Simulation results indicate that the proposed SIDT-Net achieves higher
estimation accuracy than existing CS methods and deep learning algorithms, with an average
normalized mean square error (NMSE) reaching -20.5 dB when the signal-to-noise ratio (SNR) is 10 dB.
It also provides a good trade-off between accuracy and complexity.

### C122. Trajectory Design for Fairness Enhancement in Movable Antennas-Aided Communications

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589418
- Published: 2026-06-30

Abstract:

Through adaptive antenna repositioning, the movable antenna (MA) technology enables on-demand
reconfiguration of wireless channels, thereby creating an additional spatial degree of freedom in
improving communication performance. This paper investigates a multiuser uplink communication system
aided by MAs, where a base station (BS) equipped with multiple MAs serves multiple single-antenna
users. Specifically, given that an optimized array geometry cannot guarantee rate fairness, we focus
on designing antenna trajectory at the BS to maximize the minimum achievable rate among all users
over a finite time period. The resulting optimization problem is fundamentally challenging to solve
due to the continuous-time nature. To address it, we first examine an ideal case with infinitely
fast MA movement and demonstrate that the relaxed problem can be optimally solved via the Lagrangian
dual method. The obtained trajectory solution reveals that the BS should employ a finite set of MA
deployment patterns, each allocated an optimal time duration. Building on this, we then study the
general case with limited MA movement speed and propose a heuristic trajectory design inspired by
the optimal patterns identified in the ideal scenario. Several insights are also gained by examining
the simplified special case. Finally, numerical results are provided to validate the effectiveness
of the proposed designs compared to competitive benchmarks.

### C123. Pinching Antenna-Aided Spatial Multiplexing: Transceiver Design and Performance Analysis

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589385
- Published: 2026-06-30

Abstract:

In this paper, a novel pinching antenna-aided spatial multiplexing (PASM) architecture is conceived,
which intrinsically amalgamates the benefits of flexible radiating element placement with radio-
frequency (RF) chain transmission. Specifically, we leverage the deterministic phase variation along
dielectric waveguides as a zero-power phase-control mechanism, where each waveguide fed by a single
RF chain drives multiple pinching antennas (PAs) acquiring position-dependent phase shifts. Then,
the PASM propagation environment is characterized by a realistic channel model encompassing Rician
small-scale fading, correlated shadowing, and large-scale path loss. Based on this, a low-complexity
vector approximate message passing (VAMP) detector is conceived, which exploits a waveguide-
structured prior for jointly processing the signals associated with all PAs. Moreover, we derive an
analytical upper bound on the bit error rate (BER) for the maximum likelihood (ML) detector to
quantify the achievable performance limits. Finally, our simulation results demonstrate that the
proposed PASM architecture achieves substantial signal-to-noise ratio (SNR) gain over the
conventional phase-shifter-aided spatial multiplexing (PSSM), while the VAMP detector strikes an
attractive trade-off between the system performance and computational complexity.

### C124. Distributed Collaborative Positioning and Emission Power Calibration in Received Signal Strength-Based Visible Light Positioning Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589392
- Published: 2026-06-30

Abstract:

In visible light positioning (VLP) systems, accurate position estimation and emission power
calibration are crucial for multi-agent applications, such as smart warehousing and swarm robotics.
This paper proposes a distributed collaborative framework in which agents jointly mitigate
positional uncertainties and calibrate anchor power biases using received signal strength (RSS)
measurements. The resulting task is formulated as a high-dimensional Bayesian inference problem,
which poses significant computational challenges. To solve it, we develop a novel method for the
joint estimation of agent positions and anchor power biases. The proposed method is based on the
Variational Message Passing (VMP) framework and eliminates the need for centralized processing.
Closed-form update rules are derived, leading to linear-time computational complexity per iteration.
In addition, closed-form Cramér-Rao lower bounds (CRLBs) are established for both agent positions
and anchor power biases, and the effects of key factors such as signal-to-noise ratio (SNR) and
system configurations are analyzed. Simulation results verify the effectiveness of the proposed
algorithm and show significant improvements in localization accuracy, stability, and computational
efficiency, especially in the presence of unknown anchor emission power biases.

### C125. Group Probability Decoding of Turbo Product Codes Over Higher-Order Fields

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589397
- Published: 2026-06-30

Abstract:

Binary turbo product codes (TPCs) are powerful error-correcting codes constructed from short
component codes. Traditionally, turbo product decoding passes log likelihood ratios (LLRs) between
the component decoders, inherently losing information when bit correlation exists. Such correlation
can arise exogenously from sources like intersymbol interference and endogenously during component
code decoding. To preserve these correlations and improve performance, we propose turbo product
decoding based on group probabilities. We theoretically predict mutual information and signal-to-
noise ratio (SNR) gains of group over bit-probability decoding. To translate these theoretical
insights to practice, we revisit non-binary TPCs that naturally support group-probability decoding.
We show that any component list decoder that takes group probabilities as input and outputs block-
wise soft-output can partially preserve bit correlation, which we demonstrate with symbol-level
ORBGRAND combined with soft-output GRAND (SOGRAND). Our results demonstrate that group-probability-
based turbo product decoding achieves SNR gains of up to 0.7 dB for endogenous correlation and 1.0
dB for exogenous correlation, compared to bit-probability decoding.

### C126. Breaking the Kbps Uplink Barrier: Semantic-Guided Generative Satellite Communications for Video Transmission

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11589398
- Published: 2026-06-30

Abstract:

Satellite communication systems are pivotal for global connectivity by ensuring information exchange
when terrestrial connection fails. Traditional satellite uplink transmission suffers from several to
tens of Kbps data rates due to limited user terminal (UT) power, thus hindering data-intensive video
transmission. In this paper, we introduce large-scale generative model (LGM) enabled semantic
satellite communication, which transmits semantic information (SI) rather than conventional bits,
capable of supporting diverse and high-quality videos generation. However, the limited uplink rates
makes the effective SI extraction and reliable transmission non-trivial for videos. Besides, the
intensive computation and stochastic nature of LGMs may incur high latency and uncontrollable
hallucinations. To address these issues, we propose a semantic satellite communication system
featuring a tailored semantic encoder at UT transmitter, as well as an on-orbit hybrid video
recovery scheme enabled by a semantic-guided LGM and a lightweight auxiliary model (LAM). At the
uplink UT transmitter, key frames are strategically selected and mapped into compact SI, which is
further encoded into redundancy-augmented symbols for transmission. On the satellite, the hybrid
video recovery scheme enables low-latency, high-fidelity video reconstruction, where the LGM
generates a temporally representative subset of intact SI and the LAM restores the remaining
contents. Moreover, the uplink SI continually anchors the LGM’s generation path within the target
sub-space and direction, thus suppressing generative hallucinations while preserving its creativity.
Simulation results show that the proposed scheme improves over 32% perceptual fidelity than the
state-of-the-art ones given uplink data rates of 5-100 Kbps.

### C127. IEEE Transactions on Communications Publication Information

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11586036
- Published: 2026-06-30

Abstract:

null

### C128. Sense-Then-Serve: A Novel Framework From ISAC Toward Sensing-Enhanced SWIPT

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11585806
- Published: 2026-06-29

Abstract:

We study a two-phase, sensing-enhanced simultaneous wireless information and power transfer (SWIPT)
framework for a multi-user system under position uncertainty. Phase-I dedicates a fraction of the
frame to cooperative sensing that refines user positions; Phase-II performs SWIPT using the refined
statistics. We define the information-energy (I-E) region to capture the fundamental tradeoff
between sensing-induced enhancement and SWIPT duration, and then optimize it via bisection-based
phase scheduling and robust beamforming. The sensing-induced enhancement is quantified by the
derived closed-form Cramér-Rao Lower Bound (CRLB), and then optimized via a direction alignment
water-filling procedure. For the SWIPT phase, we derive the ergodic capacity upper bound (ECUB) and
the ergodic power havest (EPH) to characterize, respectively, the communication and power transfer
efficiencies that harness the sensing enhancement. Accordingly, we devise a closed-form
eigenbeamforming for power transfer; a quadratically constrained quadratic program (QCQP)-based
beamforming for communication; and a QCQP-based beamforming with successive convex approximation
(SCA) for SWIPT. Numerical results demonstrate substantial robustness and efficiency gains over
conventional beamforming across a wide range of uncertainty levels.

### C129. Performance Analysis of UAV-Assisted Holographic Data and Energy Transfer With Finite Blocklength

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11585781
- Published: 2026-06-29

Abstract:

This paper investigates an unmanned aerial vehicle (UAV)-assisted holographic integrated data and
energy transfer (IDET) system operating under the finite blocklength (FBL) regime. A comprehensive
analytical framework is developed, in which a UAV equipped with a reconfigurable holographic surface
(RHS) hovers above the users to enable simultaneous data and energy transfer. To better capture
practical system characteristics, the data transfer link is modeled as an RHS-induced spatially
correlated fading channel, whereas the energy transfer link is characterized by a deterministic
spherical-wave line-of-sight channel together with a non-linear energy harvesting model. In the
considered FBL setting, two beamforming strategies, namely the data-centric (D-C) and energy-centric
(E-C) designs, are investigated to respectively favor data transmission and energy transfer. Under
these two designs, closed-form or tractable approximate closed-form expressions are derived for the
average decoding error probability and average achievable rate of the data user (DU), as well as the
energy outage probability and average harvested energy of the energy user (EU). Moreover, the
achievable rate-energy (R-E) region is characterized through a Pareto-optimal beamforming
formulation. By exploiting the structure of the considered problem, a low-complexity reduced-
dimensional beamforming algorithm is developed to efficiently construct the Pareto boundary. The
obtained results reveal the fundamental performance limits of UAV-assisted holographic IDET under
short-packet transmission and provide useful physical and algorithmic insights into the achievable
R-E region. In particular, increasing the blocklength significantly improves the harvested energy
and enhances the achievable rate and decoding reliability, whereas the marginal rate gain gradually
diminishes once the blocklength is sufficiently large, revealing an important blocklength-rate-
energy-latency tradeoff. Finally, Monte Carlo simulations validate the accuracy of the theoretical
analysis.

### C130. Joint Beamforming and Trajectory Design for Multi-UAV-Assisted Integrated Sensing, Communication, and Power Transfer Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11585776
- Published: 2026-06-29

Abstract:

Integrated Sensing, Communication, and Power Transfer (ISCPT) is a key enabler for sixth-generation
networks, enhancing resource utilization to support massive low-power devices. However, existing
research has predominantly focused on a single Uncrewed Aerial Vehicle (UAV) in communication and
power transfer, lacking the capability to facilitate joint sensing and power transfer of multi-UAVs
for moving targets considering estimation errors. To tackle the above challenge, we propose for the
first time a multi-UAV-assisted ISCPT algorithm serving both multiple Communication Users (CUs) and
Energy Receivers (ERs), featuring a sensing-assisted Wireless Power Transfer (WPT) framework.
Specifically, we first derive the Fisher information matrix and Cramér–Rao bound for multi-ER
positioning under location uncertainty. Then, we formulate a two-phase optimization problem where
sensing directly refines location estimation to achieve robust WPT efficiency maximization. To solve
the formulated NP-hard problems, we design a two-phase algorithm by jointly optimizing association
scheduling with CUs and ERs, beamforming and trajectory design for UAVs, based on generalized
Petersen’s sign-definiteness lemma, Lagrangian relaxation and S-procedure. Numerical results
validate that the proposed algorithm achieves a maximum WPT efficiency improvement of 42.3% compared
with several representative baseline schemes, demonstrating strong practicality for multi-UAV-
assisted ISCPT networks.

### C131. Processing Entangled Links Into Secure Cryptographic Keys

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11585807
- Published: 2026-06-29

Abstract:

The following paper presents a holistic approach to the processing of entangled links within
entanglement based quantum key distribution (QKD) protocols, whose security relies on the Bell
inequality. We investigate the collective impact of the whole processing chain on the final secure
key rate. This includes the quantum mechanical preprocessing in the form of entanglement
distillation, processing of the entangled states via measurements, and the necessary classical
postprocessing based on the measurement results. Our investigations are based on the principal idea
of the Ekert 1991 protocol and utilize the secret key capacity introduced by Devetak and Winter in
2005. Our results include a proof on what measurement bases need to be chosen to achieve this
capacity for the case of Werner states. We also propose a new processing strategy for how the two
users of the QKD system can choose their measurement bases to achieve higher key generation rates
for certain scenarios. Furthermore, we answer the question on how many recurrence based entanglement
distillation iterations are optimal. This is achieved by proposing a unified formalism and
describing the whole processing chain that can be used to make quantitative statements on the
relation between the quality and quantity of entangled but noisy quantum states used for the
generation of secure keys.

### C132. Front Cover

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11581338
- Published: 2026-06-26

Abstract:

null

### C133. When Simultaneous Localization and Mapping Meets Wireless Communications: A Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11579359
- Published: 2026-06-25

Abstract:

The availability of commercial wireless communication and sensing equipment combined with the
advancements in intelligent autonomous systems scontribute to robust joint communications and
simultaneous localization and mapping (SLAM). Autonomous vehicles are one of the several
applications that directly benefit from millimeter-wave (mmWave) access, facilitating improved
communications and accurate localization in the interest of control and navigation. This paper
surveys the state-of-the-art in the intersection of SLAM and Wireless Communications, attributing
the bidirectional impact of each with a focus on visual SLAM (V-SLAM) integration. We provide an
overview of key concepts related to geometric channel modeling, and radio frequency (RF)-based
localization and sensing. Several research directions are considered, including the interpretation
of SLAM as a unified perception-estimation framework driven by wireless communications-based
positioning and visual information, the integration of communication-aware objectives in active
perception, and multi-modal odometry through the fusion of wireless measurements and complementary
sensing modalities. We analyze estimation and control approaches such as Bayesian filters, feature-
based pose estimation, perception-aware motion control, spatial methods for signal processing such
as vector fields, and key technological aspects. Among other interesting findings, we observe that
monocular V-SLAM might greatly benefit from RF/mmWave signals, as the latter can serve as a proxy
for scale ambiguity resolution. Conversely, we find that wireless communications in the context of
5G and beyond can potentially benefit from visual odometry and landmark detection methods in the
context of optimal geometric path prediction for wireless channels. Moreover, we examine other
perception sources besides monocular vision for SLAM such as Radio SLAM, wireless fidelity (WiFi)
SLAM, and light detection and ranging (LiDAR) SLAM, and describe a twofold relation with wireless
communications. Finally, integrated solutions performing joint communications and localization
appear to be in their infancy: theoretical and practical advancements could add higher-level
localization and semantic perception capabilities to RF/mmWave and multi-antenna technologies.

### C134. Resource Management and Circuit Scheduling for Distributed Quantum Computing Interconnect Networks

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

### C135. The Capacity of LEO Satellite Constellations With Link Failures

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576101
- Published: 2026-06-24

Abstract:

In this study, we model the LEO satellite constellation with link failures as the $\Delta $ -random
regular graph, where $\Delta \: (\geq 4)$ is the number of antennas per satellite, i.e, each
satellite can establish at most $\Delta $ inter-satellite links (ISLs). It is found that the
critical temporary failure probability at which the constellation structure collapses is
$p_{c}(\Delta) = \frac {\Delta -2}{\Delta -1}$ . We show that the capacity upper bound is
proportional to $\frac {\Delta }{\gamma (p)L(\alpha,D)}$ when $p\lt p_{c}(\Delta)$ . $L(\alpha,D)$
is the average hop distance without link failures under traffic decay factor $\alpha \in (0,1)$ .
$\gamma (p)\lt \infty $ is the hop stretch factor measuring the extra hops to overcome link
failures. $D$ is the diameter of constellations. When $p \to 0$ and $\alpha \to 1$ , our results
degenerate to the capacity upper bound under all-to-all traffic model. We also show that the
capacity upper bound of one-to-many traffic is $\sqrt {m}$ times that of many-to-one, where $m$ is
the number of source or destination satellites. This is because, in one-to-many traffic model, the
source satellite transmits identical data packets to the destination satellites. To achieve the
capacity upper bound, we propose the distributed shortest-hop routing framework based on local link
states (DSR-L), which uses prior geometric knowledge of the constellation structure. These results
can provide effective guidance for resilience strategies regarding redundant satellites and ISL
configurations.

### C136. Distribution Deviation-Aware Split Federated Learning in Resource-Limited Wireless Networks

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

### C137. Joint Trajectory and RIS-NOMA Optimization for Multi-User UAV Secure Communications

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576098
- Published: 2026-06-24

Abstract:

Unmanned aerial vehicles (UAVs) have become key components of sixth-generation (6G) wireless
networks and have significantly promoted the rapid development of the low-altitude economy (LAE).
However, UAV communications are inherently vulnerable to eavesdropping attacks owing to the open and
broadcast nature of wireless channels, which makes transmission secrecy a critical challenge. This
paper investigates an air-to-ground secure transmission system in which a UAV-mounted reconfigurable
intelligent surface (RIS) assists a base station (Alice) while simultaneously serving multiple
ground users (Bobs) under the surveillance of an eavesdropper (Eve). We mount the RIS on the UAV to
jointly exploit UAV mobility and RIS reconfigurability for physical-layer security (PLS). First, we
consider a single-user case in which we formulate a secrecy throughput maximization problem by
jointly optimizing the UAV trajectory and RIS phase shifts. The framework is then extended to a
multi-user non-orthogonal multiple access (NOMA) system, where the additional transmit power
allocation between users is optimized. To address the resulting non-convex problems, we develop an
efficient alternating optimization (AO) framework by leveraging successive convex approximation
(SCA) and semidefinite relaxation (SDR). The numerical results show that the proposed method
achieves rapid convergence and delivers significant improvements in secrecy performance over
benchmark schemes with random RIS phase shifts and without UAV trajectory planning. Our results
highlight the importance of UAV–RIS cooperation in achieving secure and scalable multi-user
communications for future wireless networks.

### C138. Near-Field Channel Estimation for Reconfigurable Intelligent Surface: Framework, Design, and Analysis

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576093
- Published: 2026-06-24

Abstract:

Channel estimation (CE) for reconfigurable intelligent surface (RIS) is a crucial yet challenging
problem for practical deployment. Among existing CE approaches, the cascaded channel (CscdChn)
estimation schemes have become predominant, in which the multiplicative two-hop RIS channels are
regarded as an effective channel and estimated jointly. Nevertheless, the inherent double-fading
attenuation severely degrades the estimation performance. Moreover, as the RIS size increases,
conventional linear estimation methods suffer from excessive training overhead, while pronounced
near-field (NF) effects further complicate channel modeling and estimation. To address these issues,
this paper proposes a novel RIS-transmitting (RIS-TX) based training framework that reduces pilot
overhead and mitigates the double-fading limitation, where only one single transmit radio frequency
(RF)-chain is integrated into the RIS. A two-stage estimation procedure exploiting NF
characteristics is developed, together with efficient parameter estimation algorithms. Furthermore,
we derive the Cramér–Rao lower bounds (CRLBs) of the proposed CE scheme and enhance the
corresponding estimation accuracy by optimizing the RIS configurations through a gradient-descent
(GD)-based pilot design. Simulation results demonstrate that the proposed NF-RIS-TX scheme
significantly outperforms the CscdChn counterpart and conventional linear estimation methods, while
the optimized pilot design yields superior performance than the widely deemed optimal discrete
Fourier transform (DFT) sequence.

### C139. Digital Twin-Assisted Spatio-Temporal Diffusion Transformer for Channel Estimation in Low-Altitude ISAC Systems

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576065
- Published: 2026-06-24

Abstract:

Integrated sensing and communication (ISAC) shows great potential in the emerging low-altitude
economy through efficient spectrum sharing between sensing and communication. However, the high
mobility of unmanned aerial vehicles (UAVs) causes rapidly time-varying and non-stationary channels,
where traditional channel estimation methods based on quasi-static assumptions suffer from channel
aging, thereby degrading the overall performance of low-altitude ISAC systems. To address this, we
propose a spatio-temporal diffusion transformer-based channel estimation framework (ST-DiCE) that
formulates the estimation process as a sequence generation task of channel maps across multiple time
slots and spatial locations. Specifically, ST-DiCE exploits delay-Doppler (DD) domain sparsity and
integrates sensing-assisted priors for spatio-temporal joint modeling. The local spatial sparse
attention and sliding-window temporal attention are employed to capture both temporal evolution
across channel frames and local spatial variations within frames, while a magnitude binary mask
achieves an trade-off between complexity and performance by suppressing irrelevant dependencies.
Moreover, a digital twin is developed to simulate realistic environments, providing a platform for
performance evaluation and scenario-specific testing. Experimental results demonstrate that ST-DiCE
achieves superior estimation accuracy and robustness under high-mobility, effectively mitigates
channel aging effects, and can be extended to predict future channel map, delivering potential
system-level performance for UAV-ISAC networks.

### C140. Real-Time Joint Tracking and Polarization Alignment for Satellite Quantum Key Distribution Using an Artificial-Angle Auxiliary System

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11576084
- Published: 2026-06-24

Abstract:

Polarization-encoded satellite quantum key distribution (QKD) demands simultaneous, high-precision
alignment of both spatial pointing and polarization reference frames. However, classical tracking
systems ignore polarization, and existing QKD solutions treat it via slow, separate calibration,
leaving a critical gap for real-time joint stabilization in dynamic inter-satellite links. This work
introduces a novel dual-wavelength auxiliary system that, through a new artificial-angle diversity
scheme, renders the transmitter tracking error observable after single-mode fiber coupling in a
practical sense, thereby enabling joint estimation. We propose a family of estimators: a three-
dimensional maximum-likelihood (3D-ML) benchmark, a new decoupled two-stage 2D-ML method, and a
novel log-linear approximate ML (Log-Lin) estimator. The Log-Lin method decouples polarization
estimation and solves the tracking error via a fast, deterministic weighted least-squares procedure,
offering a closed-form solution. Furthermore, we provide a comprehensive design analysis that
characterizes the critical trade-offs between tracking and polarization accuracy with respect to
tunable parameters, most notably the artificial-angle radius. Extensive Monte Carlo simulations for
a 1000-km inter-satellite link demonstrate that the Log-Lin estimator achieves micro-radian tracking
and sub-degree polarization accuracy while completing in only $30 \mu \text {s}$ , over two orders
of magnitude faster than iterative searches. These results establish a practical pathway toward
real-time joint stabilization of quantum satellite links.

### C141. Improving Reliability and Range of Underwater QKD With Optical Intelligent Reflecting Surfaces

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

### C142. SLM, LLM, or Agentic AI? Toward Intelligent UAV-Enabled WPT Systems in Low-Altitude Economy Networks

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11575773
- Published: 2026-06-23

Abstract:

Uncrewed Aerial Vehicles (UAVs) have become key enabling platforms for low-altitude economic
networks, yet achieving efficient and adaptive optimization under resource-constrained and dynamic
environments remains challenging. This paper investigates language models for UAV-enabled Wireless
Power Transfer (WPT) systems. First, a lightweight small language model (SLM)-based solution is
developed using a pre-trained BERT backbone, enhanced UAV embeddings and contextual features, a
geometry-aware path decoder, and ensemble inference to achieve low complexity, low latency, and high
energy efficiency. Second, an Agentic AI-based framework is designed to exploit the reasoning and
interactive capabilities of large language models (LLMs). It integrates four collaborative
agents—Initializer, Actor, Critic, and Reflector—to form a closed loop of generation, optimization,
evaluation, and reflection for iterative UAV path and energy optimization. Finally, simulations
compare the SLM-, LLM-, and Agentic AI-based approaches.

### C143. A Quantum-Optimized Training Framework for Radio Frequency Fingerprint Identification

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11575585
- Published: 2026-06-23

Abstract:

Radio frequency fingerprint identification (RFFI) offers a promising physical-layer method to
authenticate devices based on unique hardware impairments. However, existing RFFI systems use deep
learning (DL) models that are resource-intensive. Training is particularly demanding, requiring
repeated updates to a large number of parameters. In this paper, we introduce a quantum-assisted
training (QAST) framework to address training inefficiencies in RFFI. QAST integrates a quantum
neural network (QNN) with a mapping network to generate parameters for a classical DL model. This
indirect training strategy substantially reduces the number of trainable parameters and the overall
memory requirements compared to direct training of the DL model. We achieve this by introducing a
multimodal mapping network that effectively learns the QNN output. This network generates multiple
classical parameters from a shared quantum representation, thereby reducing qubit requirements and
lowering the risk of barren-plateau-related trainability degradation. We also propose a new
embedding method that reduces the size of the embedding matrix and yields a 15% to 30% reduction in
training time. The tailored QAST framework trains the RFFI model with only 10% of the original
number of parameters while maintaining comparable accuracy, thereby substantially reducing memory
and computational overhead and enabling efficient training or retraining in resource-limited
environments.

### C144. Visible Light Positioning With Lamé Curve LEDs: A Generic Approach for Camera Pose Estimation

- Source: IEEE Transactions on Communications
- Link: http://ieeexplore.ieee.org/document/11575680
- Published: 2026-06-23

Abstract:

Camera-based visible light positioning (VLP) is a promising technique for accurate and low-cost
indoor camera pose estimation (CPE). To reduce the number of required light-emitting diodes (LEDs),
advanced methods commonly exploit LED shape features for positioning. Although interesting, they are
typically restricted to a single LED geometry, leading to failure in heterogeneous LED-shape
scenarios. To address this challenge, this paper investigates Lamé curves as a unified
representation of common LED shapes and proposes a generic VLP algorithm using Lamé curve-shaped
LEDs, termed LC-VLP. In the considered system, multiple ceiling-mounted Lamé curve-shaped LEDs
periodically broadcast their curve parameters via visible light communication, which are captured by
a camera-equipped receiver. Based on the received LED images and curve parameters, the receiver can
estimate the camera pose using LC-VLP. Specifically, an LED database is constructed offline to store
the curve parameters, while online positioning is formulated as a nonlinear least-squares problem
and solved iteratively. To provide a reliable initialization, a correspondence-free perspective- $n$
-points (FreeP $n$ P) algorithm is further developed, enabling approximate CPE without any pre-
calibrated reference points. The performance of LC-VLP is verified by both simulations and
experiments. Simulations show that LC-VLP outperforms state-of-the-art methods in both circular- and
rectangular-LED scenarios. Compared to a perspective arcs algorithm, LC-VLP can achieve reductions
of both over 30% in average position and rotation errors. Experiments further show that LC-VLP can
achieve an average position accuracy of less than 4 cm.

### C145. Toward Secure Reflection: A Survey on Physical Layer Security in Backscatter Communications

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

### C146. Security Analysis of MDI-QKD in Turbulent Free-Space Polarization Channels—A Composite Channel Framework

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

### C147. Optimizing Energy Consumption for IoV in Remote Areas via Space–Air–Ground Integrated Networks: A DRL-Based Wireless Power Transfer Strategy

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

### C148. Piecemaker: A Resource-Efficient Entanglement Distribution Protocol

- Source: IEEE Journal on Selected Areas in Communications
- Link: http://ieeexplore.ieee.org/document/11569734
- Published: 2026-06-17

Abstract:

We introduce entanglement distribution protocols that use a quantum switch to deliver stabilizer
states to remote end users. As in existing schemes, the first step in our protocols involves Bell
pair generation between the switch and each end user. However, unlike existing schemes that wait for
all Bell pairs to be established before distributing the desired state, our approach stores only a
minimal subset of Bell pairs while processing every subsequent Bell pair immediately. In doing so,
our protocols reduce the average Bell pair storage time compared to existing schemes, resulting in
less cumulative quantum storage noise as a direct consequence. On the theoretical side, our protocol
design is grounded in the structure of vertex covers in graph states up to local complementation.
Through a comprehensive numerical evaluation, we compare the fidelities of delivered states with
those of a baseline scheme, for state sizes up to $n=50$ qubits. Simulations show that our protocols
can achieve the critical fidelity threshold of $\frac {1}{2}$ for multipartite entanglement in a
wider range of depolarization rates and success probabilities of Bell-pair generation. Overall, our
protocols achieve higher fidelity of the distributed state than the baseline in most considered
parameter regimes, and can reduce infidelity by up to 45%.

### C149. Enable Scalable and Secure ISAC-WPT in Wireless Scenarios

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

### C150. Generalized Signal Design for RF and Optical SWIPT in Space–Air–Ground Integrated Networks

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

### C151. Semantic-Empowered Simultaneous Wireless Power Transfer and Anti-Jamming Communication in UAV Relay Networks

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

### C152. Dynamic-Weight Multi-Objective Optimization for Multi-UAV Collaborative ISCPT Networks: A Pareto-Based Learning Framework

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

### C153. Joint Beamforming and Beam Scheduling in SWIPT for Fractionated Spacecraft Systems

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

### C154. LAWNs Meet SWIPT: Beamforming and Power Splitting Optimization for Predictive Control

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

### C155. Protograph LDPC-Coded Non-Uniform SCMA With Segment Wise Interleaved Transmission: A Promising Coded-Modulation Technique for SWIPT-Enabled 6G Networks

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

### C156. Hybrid Bit and Semantic Communications for UAV-Enabled Wireless Power Transfer Networks: A Decision-Assisted Deep Reinforcement Learning Approach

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

### C157. Sensing-Assisted SWIPT With Hybrid Learning for Low-Power Sensors on Aerial-to-Ground Mobile Platforms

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

### C158. Edge-Assisted Adaptive Hopping Communication for Green WPT-Enabled Networks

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

### C159. Toward Secure and Reliable SAGIN: Learning-Driven Multi-Dimensional Resource Scheduling for Multi-RIS-Assisted OTFS Transmission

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

### C160. Mastering Beam Alignment for Satellite WPT: A Predictive ISAC Framework for Sustainable 6G Connectivity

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

### C161. Energy-Efficient UAV-RIS-Assisted SWIPT in Integrated Ground–Aerial–Space Networks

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

### C162. Joint Beamforming and Position Optimization for IRS-Aided SWIPT With Movable Antennas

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

### C163. Quantum Machine Learning for Wireless-Powered UAV Positioning in 6G Digital Twin SAGIN With Cooperative Nano-Satellite Constellations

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

### C164. Asynchronous Concurrent Wireless Power Transfer in Sustainable 6G Networks: A Systematic Analysis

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

### C165. Topology-Aware Integrated Communication, Sensing, and Power Transfer for Multi-User SAGIN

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

### C166. Ontology-Based Description and Discovery of In-Network Components for 6G Holographic Communication

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11551159
- Published: 2026-06-04

Abstract:

6G networks aim to enable advanced applications such as Holographic Type Communications (HTC), which
demand ultra-high data rates and strict latency bounds. Traditional endpoint-centric architectures
fall short in meeting these demands due to inherent latency and scalability limitations. In-Network
Computing (INC) addresses these challenges by offloading computation into network elements, which
reduces end-to-end delays and improves system efficiency. However, broad INC adoption remains
constrained by interoperability barriers, manual configuration overhead, and the lack of semantic
descriptions that support automated discovery and reasoning. To address these challenges, we
introduce INCO (In-Network Computing Ontology), a semantic framework for describing, discovering,
and integrating INC components. INCO captures both functional and non-functional properties,
enabling automated matchmaking between application-level constraints and heterogeneous in-network
resources. A proof-of-concept implementation targeting live holographic concert streaming, a high-
demand HTC use case, demonstrates the effectiveness of INCO. Across 5 representative scenarios, INCO
achieves perfect or near-perfect F1 scores, zero false negatives, and over 98 percent precision and
recall. It more than doubles the F1 score compared to keyword-based discovery, reduces query latency
by more than 60 percent, and maintains sub-3 millisecond response times with per-query memory use
below 8 kilobytes. These results show that INCO can automate INC provisioning with high accuracy and
improved interoperability across diverse networks and application contexts.

### C167. On a Secure Wireless Power Transfer Strategy Based on Space Solar Power Satellites and IRS for Mars Rovers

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

### C168. Design and Implementation of Photovoltaic Array for Integration of Visible Light Communication and Wireless Power Transfer Systems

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

### C169. Self-Aligning Resonant Beam for Simultaneous Wireless Power Transfer and Duplex Communication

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

### C170. Joint Trajectory–Energy Design for Integrated Satellite–Terrestrial Networks With Hybrid Light/RF Energy Harvesting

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

### C171. From Active to Battery-Free: Rydberg Atomic Quantum Receivers for Self-Sustained SWIPT-MIMO Networks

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

### C172. Hyperbolic Geometry Routing for Simultaneous Information and Power Transfer in Large-Scale Satellite Networks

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

### C173. Spatial–Temporal Fuzzy Logic-Driven Topological Decoupling Mechanism With Balanced Supply and Demand in Data and Energy for BSSN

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

### C174. A Survey on Deep Multi-Task Learning in Connected Autonomous Vehicles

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

### C175. Multiplane Sub-Nanosecond Timing via SyncE/PTP Enabling 12.5 Mqb/s Synchronous TDMA in Quantum Networks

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

### C176. Distributed Quantum Learning Over Near-Term Devices: Convergence Analysis and Security Design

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

### C177. Quantum Partial Sorting for Signal Decoding in Wireless Communication Systems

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

### C178. Social Utility Maximization via Entanglement Connection Provisioning in Quantum Networks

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

### C179. Nano-Bio Systems for Intra-Body Sensing, Actuation, and Communication in the Terahertz Band and Beyond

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

### C180. Quantum Clock Synchronization Networks: A Survey

- Source: IEEE Communications Surveys and Tutorials
- Link: http://ieeexplore.ieee.org/document/11523434
- Published: 2026-05-18

Abstract:

Quantum clock synchronization (QCS) aims to establish a shared temporal reference between distant
nodes by exploiting uniquely quantum phenomena such as entanglement, single-photon interference, and
quantum correlations. In contrast to classical synchronization and time-transfer techniques, which
are limited by signal propagation delays, atmospheric disturbances, and oscillator drift, QCS
protocols offer the potential to surpass classical precision bounds and enhance resilience against
adversarial manipulations. As precise and secure time synchronization underpins distributed quantum
networks, navigation systems, and emerging quantum Internet infrastructures, understanding QCS
principles, capabilities, and implementation challenges has become increasingly important. This
survey provides a unified and critical overview of the rapidly growing QCS research landscape,
highlighting fundamentals, protocol types, enabling resources, performance constraints, security
considerations, and practical implementations of QCS. We first introduce the theoretical
underpinnings of QCS, including entanglement-assisted time transfer, Hong-Ou-Mandel interference-
based synchronization, and quantum slow-clock transport. We then categorize the main QCS protocols,
ranging from ticking-qubit and entanglement-based schemes to time-of-arrival correlation methods,
conveyor-belt synchronization, and quantum-enhanced two-way time transfer. This organization
clarifies the relationships between protocol families and their achievable precision advantages over
classical methods. Key quantum resources such as spontaneous parametric down-conversion-based
entangled photon pairs, Greenberger–Horne–Zeilinger and W multipartite states, squeezed and
frequency-entangled light, quantum frequency combs, and quantum memories are reviewed in the context
of scalability and robustness. Practical limitations arising from decoherence, channel loss,
dispersion, detector timing jitter, and relativistic effects are examined alongside emerging noise
mitigation strategies. Security aspects—including eavesdropping on time correlations, intercept-
resend attacks, and adversarial delay manipulation—are evaluated with respect to trusted and
untrusted network architectures. Recent proof-of-concept demonstrations in fiber networks, free-
space optical links, chip-integrated photonic systems, and satellite-ground platforms are
summarized, followed by discussions of open challenges toward precise and secure global quantum-
synchronized networks.

### C181. Rethinking Load Balancing for Inter-Datacenter Networks

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11523685
- Published: 2026-05-18

Abstract:

Remote Direct Memory Access (RDMA) has become ubiquitous in modern datacenter networks. To
accommodate the exponential growth of application demands, the scale of datacenters is continuously
expanding, evolving from single-site infrastructures to geo-distributed inter-datacenter
environments. This topological evolution imposes significant challenges on load balancing design by
introducing novel Multipath Decision Points (MDPs). In this article, we critically review existing
load balancing schemes and reveal that current works predominantly focus on intra-DC traffic
optimization, largely overlooking the impact of long-haul links on the equilibrium of inter-DC
traffic. To address this gap, we propose Strata, a novel architecture that achieves holistic load
balancing by decoupling the path selection policies for intra-DC and inter-DC traffic. Strata
comprises three core components: the Traffic Classification Module, the Intra-DC Load Balancing
Module, and the DCI Load Balancing Module. By decoupling the scheduling logic for these two distinct
traffic types, Strata enables fine-grained path selection and high-performance transmission.
Evaluation results demonstrate that Strata significantly reduces the Flow Completion Time (FCT) for
both intra- and inter-DC flows compared to state-of-the-art solutions, effectively mitigating path
conflict issues in inter-datacenter topologies. Finally, we provide an analysis and outlook on
future trends in inter-datacenter load balancing.

### C182. Performance Limits of Fault-Tolerant Quantum Error Correction Schemes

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

### C183. QPing: A Quantum Ping Primitive for Quantum Networks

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

### C184. D-NDT: Distributed Network Digital Twin Architecture—Use Case on 5G Network Slice Management

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11519595
- Published: 2026-05-13

Abstract:

Network Digital Twins (NDTs) are set to play a crucial role in next-generation networks. However,
their deployment in the real world is constrained by high synchronisation overhead and scalability
limitations. To address this, while distributed computing is a promising paradigm, it cannot be
implemented directly in the NDTs due to their tightly coupled architectures. Therefore, we present
Distributed NDT (D-NDT) and decouple synchronisation from model execution. In this, dedicated
components handle bidirectional telemetry flows, preprocessing, and aggregation near the physical
network, while separate execution components perform model inference using the abstracted,
synchronised representation. This separation enables independent scaling, eliminates redundant data
collection across domains, and supports distributed deployment. Consequently, we present a use case
for 5G network slice management and compare the performance of D-NDT with centralised and partially
distributed architectures. The results show that D-NDT reduces synchronisation latency and maintains
scalability as NDT complexity increases.

### C185. Digital Twin-Assisted Federated Quantum Deep Reinforcement Learning for Resilient and Dynamic ISL Routing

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

### C186. Lightweight Authentication Protocols for Secure IoT Communication Networks: A Comprehensive Survey, Taxonomy, and Open Challenges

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

### C187. Integrating Communication, Sensing and Security: Progress and Prospects of PLS in ISAC Systems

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

### C188. Convergence of Reinforcement Learning and Time-Sensitive Networking for Future Industrial AI Agent Communication: Fundamentals, Challenges, and Opportunities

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

### C189. Edge AI Inference in 6G Mobile Networks: From Communication-Efficient Techniques to Task-Oriented Optimization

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

### C190. Quantum Optimization and Local Search on Conflict Graphs for Radio Resource Allocation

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

### C191. Generative AI Meets 6G and Beyond: Diffusion Models for Semantic Communications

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

### C192. Modeling and Operation of Underwater Intelligent Communication Systems: A Survey of Multi-Agent Reinforcement Learning-Based Approaches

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

### C193. Electromagnetic Information Theory for Holographic MIMO Communications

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

### C194. A Blockchain-Based Trust Framework for Resilient Cross-Domain UAV Service Orchestration

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11503876
- Published: 2026-05-01

Abstract:

Unmanned aerial vehicle (UAV) networks are increasingly deployed for complex missions, including
disaster response, intelligent logistics, and environmental monitoring. These missions generally
require coordinated collaboration among multiple UAVs across distinct administrative domains. To
support such cross-domain cooperation, service function chains (SFCs) are constructed, where complex
workflows are decomposed into ordered service functions assigned to appropriate UAVs along the
mission path. However, it is challenging to ensure secure, trustworthy, and low-latency cross-domain
SFC orchestration in identity management, authentication, and resilience to node failures. To
address these issues, this paper proposes a consortium blockchain-based trust architecture for
cross-domain decentralized identity verification, auditable task execution, and dynamic service-
aware orchestrator selection. The framework employs a hierarchical four-phase cross-domain
authentication protocol covering the credential pre-verification, intra-domain execution, secure
relay, and audit logging. The use case analysis confirms that the proposed framework achieves
substantial reductions in authentication latency and significant improvements in system throughput
against centralized and static schemes. The open challenges in scalability, adaptive trust
assessment, interoperability, and energy efficiency are discussed, thereby providing directions for
future researches on secure and efficient cross-domain UAV service orchestration.

### C195. Low-Latency Video Streaming: Applications, Challenges, and Trends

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

### C196. Evolution of UE in Massive MIMO Systems for 6G: From Passive to Active

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11501307
- Published: 2026-04-30

Abstract:

As wireless networks continue to evolve, stringent latency, ultra reliability, and channel dynamics
reveal limitations of gNB-centric massive multiple-input multiple-output (mMIMO) architectures,
motivating a rethinking of the user equipment (UE) role. The UE is transitioning from a passive
transceiver to an active contributor to system-level performance. This article examines the
evolution of UE functionalities in mMIMO systems from fifth-generation to sixth-generation, bridging
third generation partnership project standardization with practical device implementation and
architectural innovation. Through a chronological analysis of Releases 15 to 19, we trace the
progression from conventional channel state information (CSI) reporting to artificial intelligence
and machine learning-based CSI processing and UE-initiated beam management. We also discuss key
implementation challenges, including multi-panel UE architectures, on-device intelligence, and
energy-efficient operation, and then discuss corresponding architectural innovations under practical
constraints. Digital-twin-based evaluations demonstrate that UE-initiated beam reporting improves
throughput under mobility, while multi-panel architectures enhance link robustness compared to
single-panel designs.

### C197. RIS for 6G THz Networks: Advances in Modeling, Hardware, Signal Processing, and Standardization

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

### C198. Intelligent Reflecting Surfaces for Integrated Sensing and Communications: From System Coexistence to Networked Mutualism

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

### C199. A Comprehensive Survey on Synthetic Network Traffic Generation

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

### C200. Advancing Multi-Robot Networks via MLLM-Driven Sensing, Communication, and Computation: A Comprehensive Survey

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

### C201. Model Compression for Sustainable AI in xG Wireless Networks: Recent Advances, Challenges, and Future Directions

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

### C202. Large Language Models for Optimization in Next-Generation Wireless Network Management: A Survey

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

### C203. Hybrid GNN-Centric Architectures for AI-Native 6G Wireless Networks: A Comprehensive Survey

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

### C204. Evaluating the Timeliness of Cryptography for Securing ICS Protocols in Smart Grid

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

### C205. GNSS Jamming and Spoofing Threats in UAV Navigation: Countermeasure Status and Challenges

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

### C206. Beyond Connectivity: An Open Architecture for AI-RAN Convergence in 6G

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11474793
- Published: 2026-04-03

Abstract:

Data-intensive Artificial Intelligence (AI) applications at the network edge demand a fundamental
shift in Radio Access Network (RAN) design, from merely consuming AI for network optimization, to
actively enabling distributed AI workloads. This presents a significant opportunity for network
operators to monetize AI while leveraging existing infrastructure. To realize this vision, this
article presents a novel converged O-RAN and AI-RAN architecture for unified orchestration and
management of telecommunications and AI workloads on shared infrastructure. The proposed
architecture extends the Open RAN principles of modularity, disaggregation, and cloud-nativeness to
support heterogeneous AI deployments. We introduce two key architectural innovations: (i) the AI-RAN
Orchestrator, which extends the O-RAN O-RAN Service Management and Orchestration (SMO) to enable
integrated resource and allocation across RAN and AI workloads; and (ii) AI-RAN sites that provide
distributed edge AI platforms with real-time processing capabilities. The proposed architecture
enables flexible orchestration, meeting requirements for managing heterogeneous workloads at
different time scales while maintaining open, standardized interfaces and multi-vendor
interoperability.

### C207. A Survey and Evaluation Framework for Secure DNS Resolution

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

### C208. Fluid Antennas: Pioneering a New Era in Next-Generation Wireless Communications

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

### C209. Double-Scale LLM Cooperation for Internet of Agents-Oriented Robot Scenarios

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11457397
- Published: 2026-03-27

Abstract:

The evaluation from the Internet of Things (IoT) to the Internet of Everything (IoE) has achieved
the intelligent connection among massive IoT devices. In this context, the emerging Internet of
Agents (IoA) is emerging to perform a fundamental shift in the digital paradigm for intelligent
cognition. The IoA is expected to enable autonomous cooperation for intelligent applications, such
as robots-based intelligent logistics. The IoA can envision a cognition-centric ecosystem in which
intelligent robots perform cooperative sensing and reasoning. To achieve this goal, this article
designs a terminal-edge cooperative Large Language Model (LLM) framework. It can achieve accurate
service provisions by integrating cross-layer computing resources for IoA scenarios. In addition,
our framework can enable robots to perform autonomous decision-making instead of requesting from the
cloud or the edge servers for real-time service provisions. Based on our framework, we provide
several potential IoA scenarios with detailed analysis. A case study of robots-based parcel sorting
and handling is selected to validate the feasibility and effectiveness of our framework. The
experiment results show that our framework achieves a high parcel sorting accuracy of up to 95% with
a low delivery latency of under 1 second compared to traditional centralized manners on average,
respectively.

### C210. Channel Estimation for 6G Near-Field Wireless Communications: A Comprehensive Survey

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

### C211. Vehicular Wireless Positioning: A Survey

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

### C212. Generalized Pinching-Antenna Systems: A Tutorial on Principles, Design Strategies, and Future Directions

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

### C213. Intrusion Detection and Prevention for Intra- and Inter-Vehicle Networks: A Comprehensive Survey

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

### C214. Reconfigurable Antennas for Next-Generation Mobile Communication Networks: A Comprehensive Survey and Tutorial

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

### C215. Multibeam High Throughput Satellite: Hardware Foundation, Resource Allocation, and Precoding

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

### C216. Multi-Satellite Collaborations: Conception, Merits, Mechanisms, and Prospects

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

### C217. A Survey on Reconfigurable Intelligent Surface-Assisted Optical Wireless Communications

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

### C218. A Unified Multicarrier Waveform Framework for Next-Generation Wireless Networks: Principles, Performance, and Challenges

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

### C219. Exploring Scientific Principles and Laws of Artificial Intelligence, World Model, and Artificial General Intelligence (AGI) in Future Intelligence Networking: Paradigms, Architectures, and Innovations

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

### C220. A Survey on Wi-Fi Sensing Generalizability: Taxonomy, Techniques, Datasets, and Future Research Prospects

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

### C221. Generative Diffusion Models for Wireless Networks: Fundamental, Architecture, and State-of-the-Art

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

### C222. “X of Information” Continuum: A Survey on AI-Driven Multi-Dimensional Metrics for Next-Generation Networked Systems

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

### C223. Reliability and Availability in Virtualized Networks: A Survey on Standards, Modeling Approaches, and Research Challenges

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

### C224. Edge-Cloud Collaborative Computing on Distributed Intelligence and Model Optimization: A Survey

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

### C225. Security and Privacy in O-RAN for 6G: A Comprehensive Review of Threats and Mitigation Approaches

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

### C226. Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective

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

### C227. Operating Multiple GAI Models in AI Training Clusters: Trends, Challenges, and Opportunities

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11413847
- Published: 2026-02-25

Abstract:

As AI-Generated Content (AIGC) transforms digital experiences, the demand for training and deploying
multiple Generative AI (GAI) models at scale is rapidly growing. This demand is pushing AI training
clusters to transition from dedicating resources to one foundation model toward concurrently hosting
heterogeneous models, including both general-purpose and domain-specific variants, within the same
infrastructure. This shift from single-model to multi-model operations reshapes AI system
architecture and introduces new challenges in resource scheduling and orchestration. Clusters need
to manage heterogeneous and dynamic demands across compute, memory, and networking, making efficient
scheduling a challenge. In this article, we high-light the emerging paradigm of operating multiple
GAI models in large-scale clusters. We analyze key trends driving this change, identify core
challenges in scheduling and resource management, and explore promising solutions. Specifically, we
propose topology-aware scheduling and AI-driven optimization techniques to improve resource
utilization and training efficiency in GAI workloads. Finally, we outline future research
directions, including secure multi-tenant scheduling, model-aware orchestration, and sustainability-
focused cluster management.

### C228. A Tutorial on AI-Empowered Integrated Sensing and Communications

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

### C229. From Data Mirror to Smart Copilot: A Survey on NextG Semantic Communication for Propelling Digital Twin World Into Cognitive Stage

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

### C230. Federated Learning for 6G Security: A Survey on Threats, Solutions, and Research Directions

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

### C231. A Survey on Reconfigurable and Movable Antennas for Wireless Communications and Sensing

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

### C232. Toward Efficient Orchestration of GenAI Workloads in Modern Container Clouds

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11373475
- Published: 2026-02-06

Abstract:

As Artificial Intelligence (AI) continues to drive innovation across multiple industries and
verticals, the efficient orchestration of AI workloads in modern containerized cloud environments is
becoming increasingly crucial. In contrast to traditional cloud applications, modern Generative
Artificial Intelligence (GenAI) models and widely used Deep Learning (DL) workloads – particularly
those involving real-time inference and distributed training – have unique and highly demanding
compute, storage, and network requirements. This article presents our vision for efficient
orchestration of diverse AI workloads in container clouds, including a set of orchestration
strategies designed to meet the dynamic and resource-intensive needs of state-of-the-art AI
applications while ensuring performance and scalability. We discuss the open challenges in
orchestrating AI workloads with diverse communication patterns, such as the need for low-latency
communication, high-throughput data pipelines, and efficient resource allocation across highly
distributed systems. This work also highlights the importance of integrating AI-specific
optimizations into popular container orchestration platforms such as Kubernetes (K8s), leveraging
modern technologies, including GPU scheduling mechanisms and strategies for distributed training and
inference. We envision a future in which container clouds not only scale seamlessly to accommodate
the growing demands of AI workloads, but also incorporate AI-driven orchestration mechanisms that
intelligently adapt to workload fluctuations, predict resource requirements, and mitigate
bottlenecks. This article aims to provide a foundational framework for efficient life-cycle
management of AI workloads in modern cloud infrastructures, paving the way for future research in
this rapidly evolving field.

### C233. EUROCOMPLY: Enabling Zero-Touch AI Compliance Auditing via LLM-Based Agentic AI

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11373480
- Published: 2026-02-06

Abstract:

In this article, we present EUROCOMPLY, a novel framework designed to automate regulatory compliance
verification in Artificial Intelligence and Machine Learning (AI/ML) systems for the
telecommunications sector. With the increasing adoption of AI/ML, ensuring adherence to the European
AI Act (EU AI Act) and General Data Protection Regulation (GDPR) has become critical to avoid
deployment delays and legal penalties. EUROCOMPLY leverages Agentic AI to inspect datasets and AI/ML
pipelines for alignment with the EU AI Act, the GDPR, and the 3rd Generation Partnership Project
(3GPP) AI/ML-related standards. The framework employs a dual-mode retrieval architecture combining
vector-based and graph-based retrieval for enhanced regulatory interpretation. We validate
EUROCOMPLY on 20 telecom use cases across four realistic datasets, demonstrating high faithfulness
and strong performance through expert assessments and LLM-as-a-Judge evaluations.

### C234. Spam Call Detection with Hybrid Call ID Spoofing Detection and Cryptographic User Authentication

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11373459
- Published: 2026-02-06

Abstract:

Caller ID spoofing (CIS) remains a major challenge in combating spam calls, as attackers may
generate spam even with seemingly legitimate identifiers. Existing CIS detection (CISD) approaches,
whether network-based or device-based, suffer a high false positive ratio and are limited in
scalability and effectiveness. This article proposes a comprehensive spam call detection framework
that combines CISD with cryptographic user authentication (UA) to ensure secure verification of
authorized callers. We introduce a hybrid CISD method, integrating network- and device-based
approaches to exploit their complementarity, and a SMS-based CISD method (SMSpoof). We design a
novel receiver-initiated UA scheme, i.e., ReCall, which leverages a UA server to validate caller
identity and securely bind users to call IDs. By employing CISD and ReCall jointly, the framework
achieves both higher detection accuracy and efficiency. Experimental results demonstrated the
feasibility and effectiveness of the proposed approach, showing significant improvements in spam
detection, communication overhead, and computational efficiency.

### C235. Toward Secure Semantic Transmission in the Era of GenAI: A Diffusion-Based Framework

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11373498
- Published: 2026-02-06

Abstract:

Semantic communication, due to its focus on transmitting meaning rather than the raw bit data, poses
unique security challenges compared to traditional communication systems. In particular, semantic
communication systems are vulnerable to the malicious attacks that focus on the semantic layer, with
the intention of understanding or distorting the intended meaning of the transmitted privacy data.
Diffusion models, a class of generative artificial intelligence (GenAI), are well-suited for
ensuring data security against attack. Through iterative noise addition and removal, diffusion
models can generate meaningful information despite the presence of unknown noise. This article
proposes a diffusion-based framework to enhance the security of semantic transmission for attacks
including eavesdropping and jamming. Specifically, the proposed framework incorporates the friendly
artificial noise, the malicious jamming, and the natural channel noise into the forward process of
diffusion models during the semantic transmission. The reverse process with the coarse jamming
cancellation is used to generate the intended content at the legitimate receiver. Furthermore, we
discuss the key designs in implementing the new secure semantic communication systems. Experiment
results show that the diffusion-based framework is promising in securing the semantic transmission.

### C236. A Comprehensive Survey of Large AI Models for Future Communications: Foundations, Applications, and Challenges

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

### C237. Toward Energy-Efficient AI: Learning Generic Assignment Skills with Unsupervised Reinforcement Learning for Network Slicing in Distributed 6G Networks

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11368660
- Published: 2026-01-29

Abstract:

Since the 6th Generation (6G) of wireless networks is expected to deliver advanced services and
address the evolving demands of future applications, making it a highly complex and dynamic system.
Managing this complexity requires innovative Artificial Intelligence-based approaches that balance
scalability, efficiency, and robustness. This work investigates decentralized, multi-level
architectures for 6G networks and introduces an energy-efficient Reinforcement Learning (RL)-based
automation framework for edge domain management and Network Slicing. The core objective is to
mitigate network complexity by exploiting scalable and generalizable RL techniques. To this end, we
propose a pre-training phase based on unsupervised RL to uncover effective resource allocation
skills at the network edge. The proposed method is domain-agnostic, enabling applicability across
diverse edge environments. By supporting various service types, it enhances scalability,
decentralization, and operational efficiency. Our implementation demonstrates that the discovered
skills comprehensively span the resource allocation space for each service category, thereby
simplifying the NS in the network domains. Finally, the proposed approach is compared to other RL-
based techniques and is shown to improve energy efficiency by using less computational resources.

### C238. eXplainable Artificial Intelligence for RL-Based Networking Solutions

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11359111
- Published: 2026-01-19

Abstract:

Reinforcement Learning (RL) agents have been widely used to improve networking tasks. However,
understanding the decisions made by these agents is essential for their broader adoption in
networking and network management. To address this, we introduce eXplaNet – a pipeline grounded in
explainable artificial intelligence – designed to help networking researchers and practitioners gain
deeper insights into the decision-making processes of RL-based solutions. We demonstrate how
eXplaNet can be applied to refine a routing solution powered by a Q-learning agent, specifically by
improving its reward function. In addition, we discuss the opportunities and challenges of
incorporating explainability into RL to optimize network performance better.

### C239. Anomalies Detection in Cloud-Native Architectures: Background, State-of-the-Art, and Research Directions

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11355782
- Published: 2026-01-16

Abstract:

Cloud-native architectures, which utilize containerization, microservices, and dynamic
orchestration, offer scalable, resilient, and flexible applications. However, their inherently
dynamic and distributed nature introduces complexities, making them susceptible to anomalies.
Machine learning (ML) approaches are crucial for identifying patterns that signal potential
anomalies in cloud-native architectures. This article reviews ML-based anomaly detection approaches
for cloud-native architecture, proposing a taxonomy and focusing on ML techniques, anomaly types,
data characteristics, and evaluation aspects. We identify six key requirements for effective anomaly
detection in cloud-native architectures and analyze the reviewed approaches against these criteria.
Through this analysis, we provide insights into the state of the field and uncover research gaps.
Our findings reveal that existing approaches often fail to meet adaptability, distributed operation,
and interpretability requirements in cloud-native architectures. Future research should focus on
developing anomaly detection methods that adapt seamlessly to dynamic cloud-native architectures and
provide interpretable knowledge to improve operational reliability.

### C240. RIS-Enabled Symbiotic Radio: From Idea to Prototype

- Source: IEEE Communications Magazine
- Link: http://ieeexplore.ieee.org/document/11346919
- Published: 2026-01-12

Abstract:

This article presents a reconfigurable intelligent surface (RIS)-enabled symbiotic radio system and
its practical prototype implementation, advancing the technology from theory to application. This
system integrates a backscatter signal modulated by an RIS with a primary signal conveyed by the
transmitter, and enabling the receiver to decode both signals without relying on a direct link.
However, such transmissions traditionally come at the expense of an increased hardware complexity
and computational overhead. To overcome this issue, an asynchronous transmission scheme with a
dedicated frame structure is proposed: the primary signal is transmitted at a low rate with one
symbol per frame, while the backscatter signal is opportunistically modulated at a higher rate
within the data portion of the primary signal, ensuring an interference-free decoding. In
particular, a symbiotic transmission is realized in both time and frequency domains. To improve the
system performance and reduce complexity, a joint constellation design based on a uniquely
factorable constellation pair rule is developed, allowing concurrent demodulation of both signals
through a single channel estimation and decoding process. To further improve spectral efficiency,
non-orthogonal multiple access is introduced to transmit multiple information streams simultaneously
on both the primary and backscatter signals. Importantly, these proposed transmission schemes are
validated by a prototype system, with experimental evaluation of the symbol error rate and
throughput efficiency. Finally, potential applications of the RIS-enabled symbiotic radio technology
are examined alongside relevant research challenges, with several open research problems identified
as avenues for future investigations.
