
AgentRAN: An Agentic AI Architecture for Autonomous Control of Open 6G Networks | Request PDF
ArticleAgentRAN: An Agentic AI Architecture for Autonomous Control of Open 6G Networks
January 2026
IEEE Communications Magazine
DOI:[10.1109/MCOM.001.2500563](https://www.google.com/url?sa=E&q=https%3A%2F%2Fdoi.org%2F10.1109%2FMCOM.001.2500563)
Authors:
[Maxime Elkael](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fprofile%2FMaxime-Elkael)
Institut National des Télécommunications
[Salvatore d'oro](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fprofile%2FSalvatore-Doro)
Northeastern University
[Leonardo Bonati](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fprofile%2FLeonardo-Bonati)
Northeastern University
[Michele Polese](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fprofile%2FMichele-Polese)
Northeastern University
[Show all 7 authors](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2F)[Hide](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2F)
Request full-text PDF
To read the full-text of this research, you can request a copy directly from the authors.
Request full-text
[Download citation](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F404886908_AgentRAN_An_Agentic_AI_Architecture_for_Autonomous_Control_of_Open_6G_Networks%2Fcitation%2Fdownload)
Copy link Link copied
[Request full-text](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Flite.research.ResearchResourcesSummary.requestFulltext.html%3FpublicationUid%3D404886908%26ev%3Dsu_requestFulltext)
[Download citation](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F404886908_AgentRAN_An_Agentic_AI_Architecture_for_Autonomous_Control_of_Open_6G_Networks%2Fcitation%2Fdownload)
Copy link Link copied
To read the full-text of this research, you can request a copy directly from the authors.
[Citations (28)](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F404886908_AgentRAN_An_Agentic_AI_Architecture_for_Autonomous_Control_of_Open_6G_Networks%23citations)
## Abstract
Despite the programmable architecture of Open Radio Access Network (RAN), today's deployments still rely heavily on static control and manual operations. To move beyond this limitation, we introduce AgentRAN, an AI-native, Open RAN-aligned agentic framework that generates and orchestrates a fabric of distributed Artificial Intelligence (AI) agents based on Natural Language (NL) intents. Unlike traditional approaches that require explicit programming, AgentRAN's Large Language Model (LLM)-powered agents interpret natural language intents, negotiate strategies through structured conversations, and orchestrate control loops across the network. AgentRAN instantiates a self-organizing hierarchy of agents that decompose complex intents across time scales (from sub-millisecond to minutes), spatial domains (cell to network-wide), and protocol layers (PHY/MAC to RRC). A central innovation is the AI-RAN Factory, which continuously generates improved agents and algorithms from operational data, transforming the network into a system that evolves its own intelligence. We validate Agent- RAN through live 5G experiments, demonstrating dynamic adaptation to changing operator intents across power control and scheduling. Key benefits include transparent decision-making (all agent reasoning is auditable), bootstrapped intelligence (no initial training data required), and continuous self-improvement via the AI-RAN Factory.
**Discover the world's research**
25+ million members
160+ million publication pages
2.3+ billion citations
[Join for free](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fsignup.SignUp.html)
## No full-text available
To read the full-text of this research,
you can request a copy directly from the authors.
Request full-text PDF
## Citations (28)
## References (0)
... AgentRAN**[84]**An AI-Native LLM-driven orchestration framework for O-RAN....
... MAESTRO [87] An LLM-driven collaborative framework that enables efficient intent-based automation of shared 6G networks; implemented on OAI-based 5G O-RAN.**[84]**establishes the vision and design for a new cellular architecture driven by Generated AI. It employs LLM agents that interpret NL intents, negotiate policies, and orchestrate control loops....
... LLM-generated decisions are not definite and might result in control actions that differ from the desirable objectives. The question remains whether language-based control can meet FIGURE 5: Agentic AI abstraction for O-RAN slicing RA the stringent requirements of production networks, particularly for safety-critical functions**[84]**. As these systems are designed with higher autonomy, even slight inconsistencies in goal interpretation can lead to unreliable behaviors, and thus degrade the network's QoS....
[From Optimization to Autonomy: A Survey on Resource Allocation for Network Slicing in O-RAN](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414370514_From_Optimization_to_Autonomy_A_Survey_on_Resource_Allocation_for_Network_Slicing_in_O-RAN)
Article
Full-text available
Jan 2026
Nikol Gotseva Nikol Gotseva
Antoni Ivanov Antoni Ivanov
Atanas Vlahov Atanas Vlahov
Zaharias D. Zaharis Zaharias D. Zaharis
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414370514_From_Optimization_to_Autonomy_A_Survey_on_Resource_Allocation_for_Network_Slicing_in_O-RAN)
... However, the openness leads to the addition of concurrent decision-makers that can significantly influence the energy policies, slice configurations, and radio resources [2]. With the inception of large language models (LLMs) and autonomous agents, the decision-makers are being replaced by agentic controllers, which strains the control plane and increases the chances of failure modes, accordingly [3],**[4]**. Furthermore, the control plane mostly uses traditional authentication and isolation mechanisms; hence, it is not designed to handle unconstrained or hallucinated intents, prompt-injection attacks that has the capability to alter control logic, conflicting skill sequences across vendors, and the absence of cryptographically verifiable provenance, which allows administrators to audit multiple domains without seeing the raw telemetry [5]....
... In O-RAN, agentic control assumes the control plane as goal-driven agents rather than reactive and isolated machine learning models. An agentic controller in O-RAN starts with a goal, decomposes the goal into sequences of actions, observes the outcomes, and then updates the parameters and states over multiple time scales, in contrast to the conventional xAPPs that map a fixed state vector into a set of discrete actions**[4]**. This paradigm shift occurred after the studies [6], [7] suggested that the O-RAN with multiple vendors and multiple objectives require long-horizon coordination, which the classical reinforcement learning loop struggles with under the timing and observability constraints....
... Once the agent thinks that all guards will pass, then and only then it proceeds with the selected action; until then, it shrinks the step, delays it and rolls it back. Therefore, we can say that the gate operationalizes surrogates for stability under the latency budgets of the near-real-time RIC, which is effective in practical scenarios**[4]**, [6]....
[Z^2$-ACT: End-to-End Verifiable Agentic Intent Control for Open 6G RAN](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F413548840_Z2-ACT_End-to-End_Verifiable_Agentic_Intent_Control_for_Open_6G_RAN)
Preprint
Full-text available
Aug 2026
Sunder Ali Khowaja Sunder Ali Khowaja
Kapal Dev Kapal Dev
George Alexandropoulos George Alexandropoulos
With the progression in open and disaggregated 6G radio access networks, it is expected that the system will be able to host multi-vendors. In order to host multi-vendors, it is essential that AI-assisted control loops remain safe, verifiable, and auditable under concurrent operator intents and untrusted model inputs. The existing studies address the agentic coordination, formal intent constraints, zero-trust prompt verification and cryptographic accountability in isolation, which leaves pre-realization safety, continuous semantic verification and cross-domain audit incomplete when used individually. In this regard, we propose zero-knowledge auditable control and zero-trust verifiable agentic intent architecture ( Z 2 Z^2 -ACT), which integrates the aforementioned four primitives across the non-real-time and near-real-time RICs. We encode the typed Intent Contracts as operator goals while the large language model inputs are only admitted after a practical adversarial intent check. The skill sequences in the proposed study are released only when a self-management gate is satisfied while every successful commit is recorded as a binding commitment with a zero-knowledge proof. Our experimental evaluation on public ColO-RAN measurements compares the full architecture against targeted ablations and a conventional reinforcement-learning baseline. A live large language model is used in the non-real-time path to translate operator intents into Intent Contracts; we report translation accuracy, the rate of invalid or hallucinated contracts, non-real-time latency, and behavior under adversarial or misleading intents. Near-real-time control remains trace-driven on the public KPM sequences. Results indicate improved actuation filtering and attack resilience at modest latency and signaling cost inside the near-real-time envelope.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F413548840_Z2-ACT_End-to-End_Verifiable_Agentic_Intent_Control_for_Open_6G_RAN)
Show abstract
... While it can achieve similar performance with conventional optimization approaches, its effectiveness is heavily reliant on extensive task-specific fine-tuning and meticulous prompt engineering, limiting its generality. (3) Agentic Workflow for Resource Management**[9]**- [15]: This method exploits the advanced AI agent with a structured workflow for problem thinking, perception, and multi-step reasoning, which is more applicable for complicated resource optimization tasks....
... Despite the sophisticated reasoning capabilities, current explorations in agentic AI RAN**[9]**- [15] lack a mechanism for grounded reflection and validation. Without the ability to test hypotheses and learn from outcomes, the reasoning capability of agent remains an unverified, open-loop process, limiting both its performance and generalizability across diverse network conditions....
... Workflow For Problem Solving**[9]**Generates adaptive control algorithms from natural language intents for hierarchical autonomous 6G networks....
[Reflection-Driven Self-Optimization 6G Agentic AI RAN via Simulation-in-the-Loop Workflows](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F399059934_Reflection-Driven_Self-Optimization_6G_Agentic_AI_RAN_via_Simulation-in-the-Loop_Workflows)
Preprint
Dec 2025
Yunhao Hu
Xinchen Lyu Xinchen Lyu
Chenshan Ren Chenshan Ren
Xiaofeng Tao Xiaofeng Tao
The escalating complexity of sixth-generation (6G) networks demands unprecedented levels of autonomy beyond the capabilities of traditional optimization-based and current AI-based resource management approaches. While agentic AI has emerged as a promising paradigm for autonomous RAN, current frameworks provide sophisticated reasoning capabilities but lack mechanisms for empirical validation and self-improvement. This article identifies simulation-in-the-loop validation as a critical enabler for truly autonomous networks, where AI agents can empirically verify decisions and learn from outcomes. We present the first reflection-driven self-optimization framework that integrates agentic AI with high-fidelity network simulation in a closed-loop architecture. Our system orchestrates four specialized agents, including scenario, solver, simulation, and reflector agents, working in concert to transform agentic AI into a self-correcting system capable of escaping local optima, recognizing implicit user intent, and adapting to dynamic network conditions. Extensive experiments validate significant performance improvements over non-agentic approaches: 17.1% higher throughput in interference optimization, 67% improved user QoS satisfaction through intent recognition, and 25% reduced resource utilization during low-traffic periods while maintaining service quality.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F399059934_Reflection-Driven_Self-Optimization_6G_Agentic_AI_RAN_via_Simulation-in-the-Loop_Workflows)
Show abstract
... Control Sensing On-device Agentic Ameur et al. [2026] Logs, KPIs Agent-directed -✗ Ferrag et al. [2026] Semantic state Agent-directed Fixed pipeline ✗ Elkael et al. [2026] KPIs, alerts Agent-directed -✗ Li et al. [2026] CSI, AoA, Doppler, SNR Agent-directed Fixed pipeline ✗ Navidan et al. [2026] WPFM**[Elkael et al., 2026**, Ameur et al., 2026....
... Language models respond in hundreds of milliseconds to seconds [Ferrag et al., 2026], and the raw signals (IQ, CSI, CIR) are too high-rate for constrained on-device buffering and too low-level for a Large Language Model (LLM) to interpret directly, so passing them upward floods the reasoning layer rather than informing it . Prior work therefore exposes higher-level information such as KPIs, estimates, or semantic state to the reasoning layer**[Elkael et al., 2026**, Ferrag et al., 2026. This makes the information manageable for an agent, but limits what can be perceived....
[Agentic RF Intelligence: Multi-Timescale 6G Sensing and Reasoning with On-Device Foundation Models](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F415222941_Agentic_RF_Intelligence_Multi-Timescale_6G_Sensing_and_Reasoning_with_On-Device_Foundation_Models)
Preprint
Full-text available
Oct 2026
Jaron Fontaine Jaron Fontaine
Jelle De Moerloose Jelle De Moerloose
Xander Vanparys
Adnan Shahid Adnan Shahid
Future 6G systems share a central challenge with Physical AI: combining sensing, reasoning, and action on network-edge infrastructure in rapidly changing physical environments under strict latency, compute, and energy constraints. Addressing this challenge requires multi-timescale intelligence, combining fast perception that tracks wireless phenomena within milliseconds with slower reasoning that directs sensing and adapts network policies and resources over seconds. In this paper, we present a vision for Agentic RF Intelligence based on a dual-loop architecture that decouples fast, locally autonomous wireless sensing (e.g., detecting spectrum dynamics, interference, and signal sources) from slower agentic reasoning and orchestration. We provide an on-device prototype in which the full stack runs on a single NVIDIA Jetson Thor connected to a B200 Mini USRP. The fast loop processes IQ samples using signal-processing tools and wireless physical-layer foundation models (WPFM), while a local Large Language Model (LLM) asynchronously interprets RF events, invokes tools and steers sensing. Our experiments confirm the separation in timescales, as WPFMs operate at millisecond latency, while LLM interactions take seconds to minutes. The fast loop remains operational during agentic reasoning, providing initial evidence for the feasibility of this decoupled architecture. We conclude by outlining extensions toward memory-driven self-improvement, world models, network control, and multi-agent operation.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F415222941_Agentic_RF_Intelligence_Multi-Timescale_6G_Sensing_and_Reasoning_with_On-Device_Foundation_Models)
Show abstract
... Meanwhile, the rapid advancement of large language models (LLMs) is bringing the 6G vision of AI-native networks within reach, and recent studies anticipate that LLMs will undertake management duties ranging from translating operator intents to directly making gNB control decisions [6]- [8]. Specifically, intent-based networking translates high-level operator goals into machine-actionable policies [9], while agentic systems enable LLMs with autonomous reasoning capabilities to interpret these policies and generate the resulting management proposals across O-RAN functions and timescales [10]-**[13]**. Merging the two trends, the O-RAN ecosystem is evolving toward the agentic O-RAN, where LLM-driven non-real-time (Non-RT, ⩾ 1 s) rApp agents interpret operator intents and multiple LLM-driven Near-RT xApp agents generate proposals of gNB control decisions collaboratively and autonomously....
... At the fast timescale, x u,k (t) ∈ [0, 1] is the fraction 4 of epoch t for which RB k is allocated to user u, while p u,k (t) ⩾ 0 is its average transmit power. Notably, the components of (12) and**(13)**are RAN controls managed at the Near-RT RIC side, where the cell activation, cell-to-user steering, and RB shares are already exposed by existing E2SMs [2], [34]. Naturally, the cell-level transmit power on RB k is P b,k (t) = u∈U b (t) p u,k (t)....
[xTRUCE: A Provably Safe Arbiter for Multi-xApp Conflict Mitigation in Agentic O-RAN](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F413770392_xTRUCE_A_Provably_Safe_Arbiter_for_Multi-xApp_Conflict_Mitigation_in_Agentic_O-RAN)
Preprint
Aug 2026
Le Xia Le Xia
Rose Qingyang Hu Rose Qingyang Hu
Paul S. Kudyba
Haijian Sun
The open radio access network (O-RAN) is evolving toward agentic operation, where large language model (LLM)-driven xApps/rApps generate control proposals under operator intents. However, such proposals may be conflicting, infeasible, or hallucinated, and no existing system jointly provides proposal-independent safety, priority-aware reconciliation, and traceable feedback. To this end, we propose a provably safe arbiter, namely xTRUCE, in the near-real-time (Near-RT) RAN intelligent controller for mitigating multi-xApp conflicts in gNB control. We first develop a structured xApp proposal interface and a three-layer constraint hierarchy that places physical limits and operator-defined rules above relaxable performance targets, alongside a dual-timescale control action space. A two-stage arbitration mechanism then minimizes target shortfalls in the operator-priority order to finalize safe E2 actions within the Near-RT latency budget, while returning conflict certificates to xApps and the operator for renegotiation. Finally, we implement xTRUCE in a multi-cell O-RAN use case, and evaluate its multi-process prototype through simulations with live API-backed LLM xApps and over-the-air experiments on OpenAirInterface/FlexRIC-based O-RAN stacks. Results show that xTRUCE ensures gNB control safety with 100 % 100% protected services despite severe proposal hallucinations, achieves priority-consistent performance satisfaction under overload, efficiently guides LLM intent renegotiation via certificates, and keeps a delay-safe E2 control loop.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F413770392_xTRUCE_A_Provably_Safe_Arbiter_for_Multi-xApp_Conflict_Mitigation_in_Agentic_O-RAN)
Show abstract
... LLM-augmented RL approaches use language models to provide contextual guidance or improve learning for network slicing [4]. AgentRAN proposes an agentic architecture in which distributed agents interpret operator intents and coordinate network control functions**[13]**. Multiagentic frameworks have also been proposed for conflict-aware rApp policy orchestration [14]....
[Objective-Aware Policy Orchestration for O-RAN Service Provisioning](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F415931891_Objective-Aware_Policy_Orchestration_for_O-RAN_Service_Provisioning)
Preprint
Full-text available
Oct 2026
O-RAN enables the deployment of heterogeneous control and provisioning algorithms through open interfaces and programmable intelligent controllers. However, most existing intelligent O-RAN solutions rely on a single optimization strategy designed for a fixed operational objective, limiting their ability to adapt when network conditions or operator priorities change. This paper proposes an objective-aware policy orchestration framework that selects the most appropriate provisioning policy for each control window based on the current network context and operator objective. The framework orchestrates a portfolio of heterogeneous provisioning experts using contextual-bandit learning. Two policy selectors, Linear Thompson Sampling and a Bootstrap Tree ensemble, are evaluated against static provisioning policies and a deterministic rule-based orchestrator. Experimental results show that learning-based policy orchestration can effectively adapt policy selection to varying operating conditions, improving overall objective-aware performance while preserving the modularity of existing provisioning algorithms.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F415931891_Objective-Aware_Policy_Orchestration_for_O-RAN_Service_Provisioning)
Show abstract
... Agentic AI for wireless. GENESIS [11] introduced multiagent autonomous R&D on production O-RAN testbeds and is the substrate we extend; AgentRAN**[21]**proposes an agentic architecture for autonomous control of open 6G networks, and ALLSTaR [22] uses LLMs to synthesize and test Medium Access Control (MAC) schedulers from intent. To our knowledge, no prior work has applied agentic systems to the operation of a spectrum-sharing zone, where the object of control is not a network's own performance but the protection relationship between an experiment and an incumbent....
[Agentic RDZ: Autonomous Zone Management with AI Agents and an FR3 Coexistence Use Case](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414358044_Agentic_RDZ_Autonomous_Zone_Management_with_AI_Agents_and_an_FR3_Coexistence_Use_Case)
Preprint
Sep 2026
Nguyen Minh Dat Nguyen Minh Dat
Gabriele Gemmi Gabriele Gemmi
Tamerlan Aghayev
Tommaso Melodia
Radio Dynamic Zones (RDZs) allow wireless experiments to operate outside conventional spectrum regulations while continuously guaranteeing protection for incumbent users. Existing RDZ prototypes automate this task procedurally, through handcrafted rules and predefined workflows, and become brittle when experiments encounter hardware impairments, user workflows and devices, or interference mechanisms not anticipated at design time. This paper introduces the agentic RDZ (A-RDZ), which, to the best of our knowledge, is the first RDZ realization in which agents use Large Language Models (LLMs) to perform spectrum management, experiment management, policy interpretation, and zone orchestration. Built on the GENESIS agentic framework, the architecture pairs autonomous reasoning with a deterministic policy gate and near-real-time (near-RT) reflexes, so that agents can improve outcomes but never weaken the zone's protection guarantee. We validate the A-RDZ on a hardware-in-the-loop Frequency Range 3 (FR3) (7.125-24.25 GHz) Open Radio Access Network (O-RAN) testbed in which a 5G New Radio (NR) experiment coexists with an emulated Fixed Satellite Service (FSS) earth-station incumbent. In an end-to-end use case, the monitoring agent detects an emission violation from live spectrum evidence, the orchestrator selects a mitigation that restores the interference budget while keeping the experiment running, and the action is applied and verified through the O-RAN control plane. We report the detection-to-mitigation latency decomposition and discuss the practical limits of agentic operation, including non-deterministic reasoning and decision-to-action translation.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414358044_Agentic_RDZ_Autonomous_Zone_Management_with_AI_Agents_and_an_FR3_Coexistence_Use_Case)
Show abstract
... In addition, this agent can also communicate with the NaaS TF Agent to coordinate accepted CAMARA requests. Similarly as in**[9]**, we envision this agent capable of interacting with lower-layer agents, dedicated to radio power control, scheduling management, etc. In addition, it uses the RAN database (DB) to collect future RAN actions (associated to CAMARA or SON)....
[Toward Fully Autonomous 6G Networks: AI-driven Operational Efficiency and Optimization](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414114610_Toward_Fully_Autonomous_6G_Networks_AI-driven_Operational_Efficiency_and_Optimization)
Preprint
Sep 2026
David Reiss
Oriol Sallent
Miguel Catalán Cid Miguel Catalán Cid
Daniel Camps-Mur Daniel Camps-Mur
Mobile networks evolution is characterized by a substantial increase in system complexity, driven by the need to accommodate a growing number of heterogeneous services on top of the digital infrastructure. This growth in service accommodation is expected to accelerate with the adoption of the Network as a Service (NaaS) paradigm, which has emerged as a promising approach to accelerate network innovation while enabling new revenue streams for operators. Although it is fundamental to abstract network capabilities for third-party developers, it poses significant challenges in terms of efficient network operation. To address this increased complexity, future mobile networks are envisioned to be inherently Artificial Intelligence (AI)-native. In particular, the integration of AI within the Radio Access Network (RAN) becomes a key enabler for optimizing operation, energy consumption, and autonomous network control. In this context, this research explores the convergence of AI-native RAN and NaaS ecosystems to enable autonomous 6G RAN management. We propose an Agentic-based orchestration framework capable of interpreting intent-based policies. The proposed framework becomes key to integrate external NaaS requests with internal network management policies.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414114610_Toward_Fully_Autonomous_6G_Networks_AI-driven_Operational_Efficiency_and_Optimization)
Show abstract
... The benefits of multi-agent architectures depend strongly on efficient resource management. Each additional agent may introduce computational, memory, communication, and processing requirements, while heterogeneous tasks can demand different levels of computational capacity**(Elkael et al., 2026)**. A scalable agentic system must therefore allocate resources according to task requirements, workload intensity, execution priorities, and agent availability....
[A Scalable Multi-Agent Architecture For Agentic AI-Based Autonomous Task Coordination and Resource Optimization](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414061667_A_Scalable_Multi-Agent_Architecture_For_Agentic_AI-Based_Autonomous_Task_Coordination_and_Resource_Optimization)
Article
Full-text available
Sep 2026
Mahendrakumar Nathubhai Kalal Mahendrakumar Nathubhai Kalal
Janardhana Naidu Kola Janardhana Naidu Kola
The study establishes a scalable multi-agent architecture for agentic artificial intelligence (Agentic AI) systems that can support autonomous task coordination, distributed execution, and efficient computational resource utilization under changing workload conditions. The objective is to integrate agent-level reasoning, task planning, autonomous task allocation, execution monitoring, resource management, and load balancing within a unified modular framework. The study also examines task-allocation behaviour under different problem scales using established allocation approaches, including Hungarian, Auction, Consensus-Based Bundle Algorithm (CBBA), and Auction 2-opt. The evaluated benchmark scenarios indicate that task scale influences computational requirements and communication overhead. At small scale, the Hungarian method achieved the lowest total cost, while Auction 2-opt required the highest computational effort and communication. At medium scale, the Auction method produced the lowest total cost, whereas Auction 2-opt again showed greater computational requirements and communication overhead. At large scale, differences in total cost remained relatively small, but computational requirements increased considerably with problem size. These findings demonstrate that allocation performance varies according to workload scale and that resource-aware coordination is important for scalable multi-agent execution. The proposed architecture provides a structured foundation for integrating autonomous reasoning, multi-agent coordination, task allocation, and resource optimization. The benchmark evidence identifies important considerations for future implementation and supports further validation through original simulations and real-world experiments involving dynamic workloads, heterogeneous resources, failures, and distributed edge-cloud environments.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F414061667_A_Scalable_Multi-Agent_Architecture_For_Agentic_AI-Based_Autonomous_Task_Coordination_and_Resource_Optimization)
Show abstract
... Another line of work develops wireless-domain LLM agent frameworks and benchmarks. Examples include LLM-enhanced multiagent systems for 6G communications [46], WirelessAgent for intelligent network management [47], AgentRAN for autonomous O-RAN control**[48]**, ComAgent for intentdriven wireless optimization and simulation generation [49], WirelessAgent++ for workflow discovery, and WirelessBench for wireless-agent evaluation [50], [51]. While these efforts demonstrate the potential of LLMs for wireless optimization and network intelligence, they primarily address isolated tasks such as network control, optimization formulation, workflow generation, or benchmark evaluation....
[WARA: Toward Automated Wireless Optimization Research with Closed-Loop LLM Agents](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F412347948_WARA_Toward_Automated_Wireless_Optimization_Research_with_Closed-Loop_LLM_Agents)
Preprint
Full-text available
Jun 2026
Yuan Guo
Yilong Chen
Chao Hu
Jie Xu Jie Xu
Large language model (LLM) agents are increasingly capable of tool use, code execution, artifact inspection, and iterative revision, creating new opportunities for automating scientific and engineering research. To the best of our knowledge, this paper presents the first end-to-end autoresearch framework for the wireless domain, with a focus on wireless resource allocation optimization. We propose the Wireless AutoResearch Agent (WARA), a closed-loop multi-agent system for automated wireless optimization research. Given only an initial topic, WARA decomposes the workflow into three phases: research gap identification and problem proposal, wireless optimization modeling, algorithm design and experimentation, and research deliverable construction. Across these phases, WARA uses artifact-mediated control: upstream artifacts are consumed as inputs, structured outputs are stored for downstream use, and controller-managed gates validate consistency among models, algorithms, experiments, and claims. When validation fails, WARA repairs only the responsible artifact instead of restarting the whole workflow. We present a representative wireless resource allocation case study showing how WARA converts an initial topic into a complete research package with executable evidence and a synthesized technical manuscript. We further design a structured LLM-based ScoringAgent to evaluate manuscript-level research validity and optimization research maturity. Comparative results show that WARA substantially outperforms one-shot LLM generation and approaches the quality profile of recently accepted peer-reviewed technical papers. These results indicate that closed-loop artifact control is a promising path toward end-to-end LLM-assisted wireless optimization research. The source code is available at https://github.com/guoyuan-dotcom/WARA_CUHKSZ.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F412347948_WARA_Toward_Automated_Wireless_Optimization_Research_with_Closed-Loop_LLM_Agents)
Show abstract
... O-RAN exposes them through separately operated control and management paths [4]- [9]. Emerging intent-driven and agentic controllers motivate coordinated control across RAN functions and timescales [10],**[11]**. Yet local validity does not constrain the order in which such controls take effect....
[VeraRAN: Pre-Actuation Certification and Event-Causal Synchronization Repair for Asynchronous Multi-Interface RAN Plans](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F411182155_VeraRAN_Pre-Actuation_Certification_and_Event-Causal_Synchronization_Repair_for_Asynchronous_Multi-Interface_RAN_Plans)
Preprint
Aug 2026
Yinghan Hou
Zongyou Yang
Agentic RAN controllers combine mobility, energy, and resource actions across independently implemented interfaces. Even when each command is valid and the target state is safe, asynchronous actuation can drive the network through unsafe intermediate states. In a frozen study of a 35B planner, 28.8% of locally valid plans remained asynchronously unsafe. We introduce VeraRAN, which checks plans before actuation by modeling request, delivery, acceptance, application, completion, and observation for each action while exploring plausible delays and event orders. When VeraRAN finds a counterexample, VeraSync inserts versioned event barriers and rechecks the repaired plan for safety and completion. MI-POR prunes independent interleavings using RAN lifecycle and resource footprints. In a post-freeze stratified confirmation within the declared repair domain, VeraSync re-certified every confirmation plan while leaving 87% of action pairs unordered. MI-POR matched exact search in a property-stratified audit and reduced explored states by 94.6-95.0% on 20-40-action plans. Native ns-O-RAN replay and an independent live E2 audit showed why distinguishing these events matters: acceptance may precede the authoritative state transition, so dependent actions must wait for direct APPLY evidence or a contract-backed completion event causally downstream of APPLY.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F411182155_VeraRAN_Pre-Actuation_Certification_and_Event-Causal_Synchronization_Repair_for_Asynchronous_Multi-Interface_RAN_Plans)
Show abstract
... wineslab/MAC-Gyver. The same interfaces also support the agentic scheduler control demonstrated in AgentRAN, which builds on MAC-Gyver's lightweight design and scheduler-state exposure**[14]**....
[MAC-Gyver: Open, Programmable, Scheduling for AI-RAN 6G Systems](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410931128_MAC-Gyver_Open_Programmable_Scheduling_for_AI-RAN_6G_Systems)
Preprint
Jul 2026
Maxime Elkael Maxime Elkael
Reshma Prasad Reshma Prasad
Tamerlan Aghayev
Tommaso Melodia
Cellular networks are integrating Artificial Intelli- gence (AI) into radio access network control. The MAC scheduler is a promising target because it allocates a limited resource, spectrum, at every slot, under competing latency, throughput, and reliability requirements. However, most learning-based sched- ulers are evaluated only in simulation. Production schedulers are difficult to modify, and realistic stress tests require more radio hardware than most laboratories can provide. We present MAC-Gyver, an open-source framework for developing and evaluating scheduling applications that execute directly inside the OpenAirInterface scheduler. It exposes scheduler observations and controls through typed interfaces while preserving the underlying protocol and real-time execution paths. The same applications run over the air and in mac-emu, a PHY-less emulator that executes the unmodified OpenAirInterface Layer 2 stack for up to 90 users on one host at real-time slot pace, with a 3GPP-compliant channel model. To showcase the flexibility of MAC-Gyver, we evaluate two use cases. A proactive uplink scheduler predicts packet arrivals and roughly halves median round-trip latency. A frequency-selective uplink scheduler selects contiguous sub-bands from per-PRB sounding observations and is evaluated across mobility and power-limited operating points against an offline scheduling ceiling. Together, they show how the same production stack can be an AI playground that supports implementation, controlled evaluation, and over-the-air validation through complementary scheduling use cases.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410931128_MAC-Gyver_Open_Programmable_Scheduling_for_AI-RAN_6G_Systems)
Show abstract
... A rapidly emerging direction extends single-model LLM deployments toward agentic systems equipped with tool use, planning loops, and multi-agent coordination. In the 6G security context, recent prototypes include agentic frameworks for closed-loop threat mitigation in Open RANs [51] and autonomous agentic control architectures for 6G networks**[52]**. Although these systems promise autonomous SOC operation but they also inherit and amplify the LLM threat surface, especially prompt-infection attacks that propagate between agents....
[LLM-Driven Security and Resilience in 6G Mission-Critical Communication Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410841196_LLM-Driven_Security_and_Resilience_in_6G_Mission-Critical_Communication_Networks)
Article
Full-text available
Jul 2026
Siva Sai
Bhuvan Arora Bhuvan Arora
Vineet Suri
Mohan Gurusamy
The large language models (LLMs) are beginning to provide tangible changes to the practice of network security: better threat detection; tighter enforcement of policy; and faster incident response. This survey provides a practitioner's perspective on the use of LLMs in each of the key areas of network security, with a focus on 6G-enabled mission-critical communication systems, including public safety networks, emergency response coordination, and resilient infrastructure supporting URLLC, non-terrestrial networks (NTN), and edge deployments; these include traffic analysis, anomaly detection, threat intelligence, intrusion detection, vulnerability management, access control, compliance auditing, and security training. The survey documents specific improvements provided by LLMs with respect to context-aware classification, parsing of logs at a fine level of granularity, translating high-level policies to executable rules, and scripting of realistic threat scenarios to test against. We show how the combination of prompt engineering, multimodal embeddings, federated learning, and retrieval-augmented generation (RAG) can be used to expand the capabilities of the Security Operations Center (SOC), and automated defense. We also identify some of the risks associated with the use of LLMs, which include hallucination in output, leakage of sensitive information, and creation of new attack vectors through integration with the model; we also note some of the safeguards that have begun to emerge. We further analyze concrete public safety and emergency response scenarios - including LLM-assisted disaster-zone threat detection and emergency communication prioritization under adversarial overload - examining the specific vulnerabilities introduced by NTN-enabled 6G architectures and the stringent latency requirements of URLLC deployments. In conclusion, we provide working baseline levels of capability with respect to current LLM-based solutions in 6G mission-critical and public safety contexts, and map out specific research directions to advance LLM-driven cybersecurity toward robust, adaptable, explainable, and life-safety-aware solutions.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410841196_LLM-Driven_Security_and_Resilience_in_6G_Mission-Critical_Communication_Networks)
Show abstract
... This workflow provides natural verification signals, as optimization solvers and simulators can be repeatedly invoked to assess the feasibility, correctness, and consistency of the generated models, algorithms, experimental results, and technical claims. Recent studies have begun exploring the use of LLMs in wireless communications, including LLM-assisted optimization and network control [22], as well as domain-specific agent frameworks and benchmarks such as WirelessAgent [23], AgentRAN**[24]**, and ComAgent [25]. While these efforts demonstrate the potential of LLMs for wireless intelligence, they mainly address isolated tasks such as network control, optimization formulation, or benchmark evaluation....
[WARA: A Closed-Loop Multi-Agent Framework for Wireless Optimization Autoresearch](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410720642_WARA_A_Closed-Loop_Multi-Agent_Framework_for_Wireless_Optimization_Autoresearch)
Preprint
Full-text available
Jul 2026
Yuan Guo
Yilong Chen
Chao Hu
Jie Xu Jie Xu
Large language model (LLM) agents have shown growing capabilities in tool use, code execution, artifact inspection, and iterative revision, creating new opportunities for automating scientific research. To the best of our knowledge, this paper presents the first end-to-end autoresearch framework for the wireless domain, with a particular focus on wireless resource allocation optimization, an essential area for characterizing the fundamental performance limits of wireless systems and enhancing their practical performance under dynamic channel and network conditions. Specifically, we propose the Wireless AutoResearch Agent (WARA), a closed-loop multi-agent system that transforms an initial research topic into a complete research package. WARA organizes the research workflow into three phases: 1) research gap identification and problem proposal, 2) optimization modeling, algorithm design, and experimentation, and 3) research deliverable construction. Each phase follows an artifact-mediated process, in which structured upstream artifacts are consumed to generate downstream outputs. Controller-managed gates validate these artifacts and maintain consistency among problem formulations, algorithms, experiments, and research claims. When validation fails, WARA repairs only the affected artifact instead of restarting the entire workflow. We further design an LLM-based ScoringAgent to evaluate manuscript-level research validity. Comparative results show that WARA substantially outperforms one-shot LLM generation and approaches the quality profile of recently accepted peer-reviewed papers. These results demonstrate the potential of closed-loop artifact control for end-to-end LLM-assisted wireless optimization research. The source code is available at https://github.com/guoyuan-dotcom/WARA_CUHKSZ
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410720642_WARA_A_Closed-Loop_Multi-Agent_Framework_for_Wireless_Optimization_Autoresearch)
Show abstract
... Recent studies have also instigated agentic AI for open and intelligent RANs, including tool-oriented agentic communications, autonomous control architectures for open 6G networks**[40]**, multi-scale agentic control and management for O-RAN [41], conflict-aware multi-agentic rApp policy orchestration [42], and intent-driven optimization for CF O-RAN [43]. These works have focused on architectural autonomy, orchestration, intent translation, or direct LLM-assisted optimization....
[Agentic AI for Bilevel Long-Term Optimization of Policy-Driven Physical Layer Systems](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F407654998_Agentic_AI_for_Bilevel_Long-Term_Optimization_of_Policy-Driven_Physical_Layer_Systems)
Preprint
Full-text available
Jun 2026
Bingnan Xiao
Chenhao Yang
Wei Ni
Tony Q. S. Quek
Network operators' changing policies, service requirements, and stringent real-time constraints render existing methods designed with fixed objectives and constraints ineffective. This paper presents Agentic long-term performance optimization (Agentic-LTPO), a nested bilevel optimization framework that can be applied to adaptive physical layer problem configuration. The key idea is to employ agentic AI to generate upper-level configurations in a bilevel optimization structure, where evolving operator policies, environment summaries, and historical experiences are translated into structured lower-level optimization problem configurations. The lower level solves the problems with updated configurations for real-time physical-layer decisions. Considering cell-free MIMO beamforming as a use case, we embody Agentic-LTPO by designing a new multi-agent decision process with retrieval-augmented experience-based verification in the upper level, together with a closed-form beamformer in the lower level. Experiments demonstrate that Agentic-LTPO exhibits strong adaptability to dynamic operator policies and effectively enhances the system's long-term performance by 57.2% compared to traditional methods.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F407654998_Agentic_AI_for_Bilevel_Long-Term_Optimization_of_Policy-Driven_Physical_Layer_Systems)
Show abstract
... At the foundational physical layer, this allows the agentic system to dynamically refine 3D ray-tracing channel models through site-specific radio material recommendations and autonomously execute context-optimal precoding schemes, which directly translates to measurable gains in spectral efficiency and bit error rates. Furthermore, architectures such as AgentRAN utilize a hierarchy of LLMpowered agents to translate natural language intents into coordinated control loops, directly propagating high-level network objectives down to the physical layer for precise physicallayer parameter tuning**[59]**. Through continuous environment interaction and structured strategy negotiation, these intentdriven frameworks lay the foundation for fully autonomous, self-optimizing 6G networks....
[Foundation Models for Wireless Communications: From PHY Intelligence to Network Autonomy](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F406040311_Foundation_Models_for_Wireless_Communications_From_PHY_Intelligence_to_Network_Autonomy)
Preprint
Jun 2026
Le Liang
Guo Jiajia Guo Jiajia
Jun Zhang
Geoffrey Li Geoffrey Li
6G networks will introduce unprecedented complexity, which calls for a paradigm shift in network optimization and management. Artificial intelligence (AI)-based solutions, especially those enabled by the recently developed foundation models, have been recognized as promising candidates. Foundation models are large-scale AI models with general-purpose feature extraction capabilities, and once trained on massive amounts of data, they can be adapted to solve a wide range of downstream tasks, either in a zero-shot manner or with few-shot fine-tuning. This article provides a comprehensive overview of how foundation models are reshaping physical-layer processing and wireless resource management across three progressive paradigms. First, we examine the adaptation of off-the-shelf pre-trained foundation models to various wireless tasks. Second, we explore wireless-native foundation models, built from scratch on wireless data to bridge cross-domain modality gaps and capture universal wireless-domain physical characteristics. Third, we highlight agentic foundation models, which elevate static data processing into autonomous, reasoning-driven network orchestration. Furthermore, we discuss the impact of applying foundation models to emerging 6G frontiers, including integrated sensing and communications (ISAC), new multiple-input multiple-output (MIMO) architectures, semantic communications, and system-level network autonomy. Finally, we identify critical open challenges and opportunities, charting a promising path toward fully intelligent and adaptive wireless networks.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F406040311_Foundation_Models_for_Wireless_Communications_From_PHY_Intelligence_to_Network_Autonomy)
Show abstract
... Despite**[8]**and [9] applying agentic AI in 6G networks, their primary focus is limited to the radio access network (RAN). Moreover, research efforts addressing the xGC remain incipient, and there is a lack of practical demonstrations validating the proposed theoretical solutions....
[AgentxGCore: Agentic AI for Next-Generation Mobile Core Network](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F405689265_AgentxGCore_Agentic_AI_for_Next-Generation_Mobile_Core_Network)
Preprint
Full-text available
May 2026
Maria Katarine Santana Barbosa Maria Katarine Santana Barbosa
Kelvin Dias Kelvin Dias
To meet the stringent requirements of emerging applications and the increasingly complex network management and operation, the Next Generation Mobile Networks (NextG), or 6G, will adopt an AI-native architecture on the Core Network (CN). In this movement, the Third Generation Partnership Project (3GPP) has extended the cellular CN with new function as a first step toward integrating analytics, Artificial Intelligence (AI), and machine learning. However, those new functionalities are constrained by a centralized approach and managerial complexity. Furthermore, with the rise of Large Language Models (LLMs), a new era in network orchestration and management begins, leveraging and empowering the Intent-based Networking (IBN) paradigm. In addition, AI agents and Agentic AI integrate Reasoning and Acting (ReAct), enabling the usage of such intents to continuously interact with the network. Unlike state-of-the-art approaches that primarily employ Agentic AI to mitigate deployment and configuration complexity in the CN, this paper introduces AgentxGCore, which leverages an Agentic AI-Native layer to extend the 3GPP architecture and enable a system based on the existing APIs across the Beyond Next Generation Core (xGC) domain. This proposal establishes an AI-driven closed-loop for continuous optimization based on real-time information, enabling self-organization and self-adaptation. Our approach involves a multi-agent specialized system, divided into a network planner agent, capable of visualizing the network state and developing a plan to meet the intents, and a network executor, responsible for criticizing and executing the plan. To validate the proposed solution, an environment was built using an open-source CN, heterogeneous datasets, and different LLMs were employed to demonstrate its effectiveness.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F405689265_AgentxGCore_Agentic_AI_for_Next-Generation_Mobile_Core_Network)
Show abstract
... Recent studies have been exploring agentic and intent-driven AI architectures for autonomous B5G network control. The authors in**[9]**propose LLM-based agents which interpret natural-language intents and decompose them across multiple timescales, spatial domains, and protocol layers to enable coordinated RAN control. Concurrently, cloud-native frameworks employ LLMs to generate configurations that are tailored to underlying scenarios while ensuring compatibility with multivendor open RAN deployments, guided by high-level operator intents in [10]....
[RAG-driven Multi-Agent LLM Framework with Task Decomposition for Beyond 5G Auto-Configuration](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F405684205_RAG-driven_Multi-Agent_LLM_Framework_with_Task_Decomposition_for_Beyond_5G_Auto-Configuration)
Preprint
Full-text available
May 2026
İrşat Emin Sarıdaş İrşat Emin Sarıdaş
Onur Salan
Ali Görçin
Hakan Ali Cirpan Hakan Ali Cirpan
While Large Language Models (LLMs) offer a promising path toward intent-driven network management by translating natural language human intents into machine-readable configurations, they often suffer from hallucinations and structural inconsistencies in multi-step and complex tasks. To address these challenges, this paper proposes a retrieval-augmented and task decomposition-based multi-agent LLM framework for Beyond 5G network auto-configuration. The framework employs a semantic retrieval-augmented generation pipeline to ensure that its outputs are aligned with technical standards and vendor-specific manuals. Furthermore, it introduces a modular architecture for configuration generation, closed-loop configuration verification, and network deployment, in which complex tasks are decomposed into smaller sub-tasks handled by specialized agents. In this architecture, hallucinated configuration parameters are identified by the configuration verifier agent and corrected through low computational segment-level regeneration. The performance evaluation experiments with the OpenAirInterface emulator demonstrate that the proposed task decomposition-based configuration and verification approach improves the average success rate by 22.7% over monolithic methods, achieving 94.4% success in network configuration.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F405684205_RAG-driven_Multi-Agent_LLM_Framework_with_Task_Decomposition_for_Beyond_5G_Auto-Configuration)
Show abstract
... The latest frontier involves ''agentic'' orchestration, where LLMs autonomously invoke tools to manage live infrastructure. Recent frameworks like Brodimas et al. [28] and Elkael et al.**[29]**leverage tool-calling mechanisms and the Model Context Protocol (MCP) to execute Kubernetes and protocol-stack commands. Chatzistefanidis et al. [30], [31], [32] further extended this to Open RAN environments, using agent graphs to enforce blueprints via R1/E2 interfaces....
[AGORA: Agentic Green Orchestration Architecture for Beyond 5G Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F401921427_AGORA_Agentic_Green_Orchestration_Architecture_for_Beyond_5G_Networks)
Article
Full-text available
Jan 2026
Rodrigo Moreira Rodrigo Moreira
Larissa F. Rodrigues Moreira Larissa F. Rodrigues Moreira
Maycon Leone Maciel Peixoto Maycon Leone Maciel Peixoto
Flávio de Oliveira Silva Flávio de Oliveira Silva
Effective management and operational decision-making for complex mobile network systems present significant challenges, particularly when addressing conflicting requirements such as efficiency, user satisfaction, and energy-efficient traffic steering. The literature presents various approaches aimed at enhancing network management, including the Zero-Touch Network (ZTN) and Self-Organizing Network (SON); however, these approaches often lack a practical and scalable mechanism to consider human sustainability goals as input, translate them into energy-aware operational policies, and enforce them at runtime. In this study, we address this gap by proposing the AGORA: Agentic Green Orchestration Architecture for Beyond 5G Networks. AGORA embeds a local tool-augmented Large Language Model (LLM) agent in the mobile network control loop to translate natural-language sustainability goals into telemetry-grounded actions, actuating the User Plane Function (UPF) to perform energy-aware traffic steering. The findings indicate a strong latency-energy coupling in tool-driven control loops and demonstrate that compact models can achieve a low energy footprint while still facilitating correct policy execution, including non-zero migration behavior under stressed Multi-access Edge Computing (MEC) conditions. Our approach paves the way for sustainability-first, intent-driven network operations that align human objectives with executable orchestration in Beyond-5G infrastructures.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F401921427_AGORA_Agentic_Green_Orchestration_Architecture_for_Beyond_5G_Networks)
Show abstract
... The vision of intelligent agents for wireless networks dates back to the AI-router concept of Jiang et al. [22]. The LLM era has reinvigorated this line of research: AgentRAN**[23]**builds a self-organizing hierarchy of LLM agents for Open RAN; Agoran [24] deploys cooperating AI branches in a 6G RAN marketplace; Agentic TinyML [25] places lightweight agents at edge nodes for proactive handover; Lin et al. [26] enable natural-language network control; SignalLLM [27] constructs a general-purpose agent for signal processing; and our prior WirelessAgent [12] demonstrated ReAct-style multi-step telecom reasoning with domain tools. Despite this progress, all existing wireless agents rely on manually designed workflows....
[WirelessAgent++: Automated Agentic Workflow Design and Benchmarking for Wireless Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F401469494_WirelessAgent_Automated_Agentic_Workflow_Design_and_Benchmarking_for_Wireless_Networks)
Preprint
Feb 2026
Jingwen Tong Jingwen Tong
Zijian Li
Fang Liu
Jun Zhang Jun Zhang
The integration of large language models (LLMs) into wireless networks has sparked growing interest in building autonomous AI agents for wireless tasks. However, existing approaches rely heavily on manually crafted prompts and static agentic workflows, a process that is labor-intensive, unscalable, and often suboptimal. In this paper, we propose WirelessAgent++, a framework that automates the design of agentic workflows for various wireless tasks. By treating each workflow as an executable code composed of modular operators, WirelessAgent++ casts agent design as a program search problem and solves it with a domain-adapted Monte Carlo Tree Search (MCTS) algorithm. Moreover, we establish WirelessBench, a standardized multi-dimensional benchmark suite comprising Wireless Communication Homework (WCHW), Network Slicing (WCNS), and Mobile Service Assurance (WCMSA), covering knowledge reasoning, code-augmented tool use, and multi-step decision-making. Experiments demonstrate that \wap{} autonomously discovers superior workflows, achieving test scores of 78.37 % 78.37% (WCHW), 90.95 % 90.95% (WCNS), and 97.07 % 97.07% (WCMSA), with a total search cost below \ 5 p e r t a s k . N o t a b l y , o u r a p p r o a c h o u t p e r f o r m s s t a t e − o f − t h e − a r t p r o m p t i n g b a s e l i n e s b y u p t o per task. Notably, our approach outperforms state-of-the-art prompting baselines by up to 31% a n d g e n e r a l − p u r p o s e w o r k f l o w o p t i m i z e r s b y and general-purpose workflow optimizers by 11.1%$, validating its effectiveness in generating robust, self-evolving wireless agents. The code is available at https://github.com/jwentong/WirelessAgent-R2.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F401469494_WirelessAgent_Automated_Agentic_Workflow_Design_and_Benchmarking_for_Wireless_Networks)
Show abstract
... The latest frontier involves ''agentic'' orchestration, where LLMs autonomously invoke tools to manage live infrastructure. Recent frameworks like Brodimas et al. [28] and Elkael et al.**[29]**leverage tool-calling mechanisms and the Model [32] further extended this to Open RAN environments, using agent graphs to enforce blueprints via R1/E2 interfaces. Although these works introduce sophisticated reasoning, sustainability metrics, such as real-time carbon intensity or power efficiency, are often treated as secondary constraints or omitted entirely....
[AGORA: Agentic Green Orchestration Architecture for Beyond 5G Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F400854922_AGORA_Agentic_Green_Orchestration_Architecture_for_Beyond_5G_Networks)
Preprint
Full-text available
Feb 2026
Rodrigo Moreira Rodrigo Moreira
Larissa F. Rodrigues Moreira Larissa F. Rodrigues Moreira
Maycon Leone Maciel Peixoto Maycon Leone Maciel Peixoto
Flávio de Oliveira Silva Flávio de Oliveira Silva
Effective management and operational decision-making for complex mobile network systems present significant challenges, particularly when addressing conflicting requirements such as efficiency, user satisfaction, and energy-efficient traffic steering. The literature presents various approaches aimed at enhancing network management, including the Zero-Touch Network (ZTN) and Self-Organizing Network (SON); however, these approaches often lack a practical and scalable mechanism to consider human sustainability goals as input, translate them into energy-aware operational policies, and enforce them at runtime. In this study, we address this gap by proposing the AGORA: Agentic Green Orchestration Architecture for Beyond 5G Networks. AGORA embeds a local tool-augmented Large Language Model (LLM) agent in the mobile network control loop to translate natural-language sustainability goals into telemetry-grounded actions, actuating the User Plane Function (UPF) to perform energy-aware traffic steering. The findings indicate a strong latency-energy coupling in tool-driven control loops and demonstrate that compact models can achieve a low energy footprint while still facilitating correct policy execution, including non-zero migration behavior under stressed Multi-access Edge Computing (MEC) conditions. Our approach paves the way for sustainability-first, intent-driven network operations that align human objectives with executable orchestration in Beyond-5G infrastructures.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F400854922_AGORA_Agentic_Green_Orchestration_Architecture_for_Beyond_5G_Networks)
Show abstract
[Toward Trustworthy Digital Twins in AI Agent-Based Wireless Network Optimization: Challenges, Solutions, and Opportunities](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410884058_Toward_Trustworthy_Digital_Twins_in_AI_Agent-Based_Wireless_Network_Optimization_Challenges_Solutions_and_Opportunities)
Article
Full-text available
Oct 2026
IEEE WIREL COMMUN
Zhenyu Tao Zhenyu Tao
Wei Xu
Xiaohu You
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410884058_Toward_Trustworthy_Digital_Twins_in_AI_Agent-Based_Wireless_Network_Optimization_Challenges_Solutions_and_Opportunities)
[Reflection-Driven Self-Optimization 6G Agentic AI RAN via Simulation-in-the-Loop Workflows](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410881151_Reflection-Driven_Self-Optimization_6G_Agentic_AI_RAN_via_Simulation-in-the-Loop_Workflows)
Article
Oct 2026
IEEE WIREL COMMUN
Yunhao Hu
Xinchen Lyu Xinchen Lyu
Chenshan Ren Chenshan Ren
Xiaofeng Tao Xiaofeng Tao
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F410881151_Reflection-Driven_Self-Optimization_6G_Agentic_AI_RAN_via_Simulation-in-the-Loop_Workflows)
[Agentic Open RAN: A Deterministic and Auditable Framework for Intent-Driven Radio Control](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F409857517_Agentic_Open_RAN_A_Deterministic_and_Auditable_Framework_for_Intent-Driven_Radio_Control)
Conference Paper
May 2026
Hengxu Li
Dongkuan Xu
Mingzhe Chen Mingzhe Chen
Yuchen Liu
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F409857517_Agentic_Open_RAN_A_Deterministic_and_Auditable_Framework_for_Intent-Driven_Radio_Control)
[Agentic AI for Intent-driven Optimization in Cell-free O-RAN](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F409805770_Agentic_AI_for_Intent-driven_Optimization_in_Cell-free_O-RAN)
Conference Paper
May 2026
Mohammad Hossein Shokouhi
Vincent W. S. Wong
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F409805770_Agentic_AI_for_Intent-driven_Optimization_in_Cell-free_O-RAN)
[Agentic Ai-Driven Architecture for Dynamic Verification of Infrastructure Digital Twins](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F409798563_Agentic_Ai-Driven_Architecture_for_Dynamic_Verification_of_Infrastructure_Digital_Twins)
Conference Paper
May 2026
Serhii Dolhopolov Serhii Dolhopolov
Tetyana Honcharenko Tetyana Honcharenko
Yuriy Dudnyk
Nursaya Batyr
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F409798563_Agentic_Ai-Driven_Architecture_for_Dynamic_Verification_of_Infrastructure_Digital_Twins)
[RAG-Driven Multi-Agent LLM Framework with Task Decomposition for Beyond 5G Auto-Configuration](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F408679288_RAG-Driven_Multi-Agent_LLM_Framework_with_Task_Decomposition_for_Beyond_5G_Auto-Configuration)
Conference Paper
May 2026
İrşat Emin Sarıdaş İrşat Emin Sarıdaş
Onur Salan
Ali Görçin
Hakan Ali Cirpan Hakan Ali Cirpan
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F408679288_RAG-Driven_Multi-Agent_LLM_Framework_with_Task_Decomposition_for_Beyond_5G_Auto-Configuration)
[Graph-Symbolic Policy Enforcement and Control (G-SPEC): A Neuro-Symbolic Framework for Safe Agentic AI in 5G Autonomous Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F399026954_Graph-Symbolic_Policy_Enforcement_and_Control_G-SPEC_A_Neuro-Symbolic_Framework_for_Safe_Agentic_AI_in_5G_Autonomous_Networks)
Preprint
Full-text available
Dec 2025
Divya Vijay Divya Vijay
Vignesh Ethiraj Vignesh Ethiraj
As networks evolve toward 5G Standalone and 6G, operators face orchestration challenges that exceed the limits of static automation and Deep Reinforcement Learning. Although Large Language Model (LLM) agents offer a path toward intent-based networking, they introduce stochastic risks, including topology hallucinations and policy non-compliance. To mitigate this, we propose Graph-Symbolic Policy Enforcement and Control (G-SPEC), a neuro-symbolic framework that constrains probabilistic planning with deterministic verification. The architecture relies on a Governance Triad - a telecom-adapted agent (TSLAM-4B), a Network Knowledge Graph (NKG), and SHACL constraints. We evaluated G-SPEC on a simulated 450-node 5G Core, achieving zero safety violations and a 94.1% remediation success rate, significantly outperforming the 82.4% baseline. Ablation analysis indicates that NKG validation drives the majority of safety gains (68%), followed by SHACL policies (24%). Scalability tests on topologies ranging from 10K to 100K nodes demonstrate that validation latency scales as O ( k 1.2 ) O(k^{1.2}) where k is subgraph size. With a processing overhead of 142ms, G-SPEC is viable for SMO-layer operations.
[View](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F399026954_Graph-Symbolic_Policy_Enforcement_and_Control_G-SPEC_A_Neuro-Symbolic_Framework_for_Safe_Agentic_AI_in_5G_Autonomous_Networks)
Show abstract
ResearchGate has not been able to resolve any references for this publication.
## Recommended publications
Discover more about:[Artificial Intelligence](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Ftopic%2FArtificial-Intelligence)
Preprint
### [AgentRAN: An Agentic AI Architecture for Autonomous Control of Open 6G Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F394941625_AgentRAN_An_Agentic_AI_Architecture_for_Autonomous_Control_of_Open_6G_Networks)
August 2025
Maxime Elkael
Salvatore d'oro
Tommaso Melodia
[...]
Leonardo Bonati
The Open RAN movement has catalyzed a transformation toward programmable, interoperable cellular infrastructures. Yet, today's deployments still rely heavily on static control and manual operations. To move beyond this limitation, we introduce AgenRAN, an AI-native, Open RAN-aligned agentic framework that generates and orchestrates a fabric of distributed AI agents based on Natural Language (NL)[... [Show full abstract]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2F)intents. Unlike traditional approaches that require explicit programming, AgentRAN's LLM-powered agents interpret natural language intents, negotiate strategies through structured conversations, and orchestrate control loops across the network. AgentRAN instantiates a self-organizing hierarchy of agents that decompose complex intents across time scales (from sub-millisecond to minutes), spatial domains (cell to network-wide), and protocol layers (PHY/MAC to RRC). A central innovation is the AI-RAN Factory, an automated synthesis pipeline that observes agent interactions and continuously generates new agents embedding improved control algorithms, effectively transforming the network from a static collection of functions into an adaptive system capable of evolving its own intelligence. We demonstrate AgentRAN through live experiments on 5G testbeds where competing user demands are dynamically balanced through cascading intents. By replacing rigid APIs with NL coordination, AgentRAN fundamentally redefines how future 6G networks autonomously interpret, adapt, and optimize their behavior to meet operator goals.
[Read more](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fpublication%2F394941625_AgentRAN_An_Agentic_AI_Architecture_for_Autonomous_Control_of_Open_6G_Networks)
Last Updated: 09 Jul 2026
## Looking for the full-text?
You can request the full-text of this article directly from the authors on ResearchGate.
Request full-text
Already a member?[Log in](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Flogin)
[ResearchGate iOS App Get it from the App Store now.](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fgo.GetApp.html%3F_sg%3DfybPz0quYzPK-ld94L01RFBx_MKXEFFcGfuMnGLTgEvg9RlEYsbbXUPKpnQ8noRaUXTA7HrdubKa5zdnqr0xUNYXSPAOBBk1U6_1m37IKUI%26originCh%3DbannerStatsCopy%26relativePath%3DpublicationLoggedOut%26interested%3Dtrue)
[Install](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fgo.GetApp.html%3F_sg%3DfybPz0quYzPK-ld94L01RFBx_MKXEFFcGfuMnGLTgEvg9RlEYsbbXUPKpnQ8noRaUXTA7HrdubKa5zdnqr0xUNYXSPAOBBk1U6_1m37IKUI%26originCh%3DbannerStatsCopy%26relativePath%3DpublicationLoggedOut%26interested%3Dtrue)
[Keep up with your stats and more](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fgo.GetApp.html%3F_sg%3DfybPz0quYzPK-ld94L01RFBx_MKXEFFcGfuMnGLTgEvg9RlEYsbbXUPKpnQ8noRaUXTA7HrdubKa5zdnqr0xUNYXSPAOBBk1U6_1m37IKUI%26originCh%3DbannerStatsCopy%26relativePath%3DpublicationLoggedOut%26interested%3Dtrue)
[Access scientific knowledge from anywhere](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fgo.GetApp.html%3F_sg%3DfybPz0quYzPK-ld94L01RFBx_MKXEFFcGfuMnGLTgEvg9RlEYsbbXUPKpnQ8noRaUXTA7HrdubKa5zdnqr0xUNYXSPAOBBk1U6_1m37IKUI%26originCh%3DbannerStatsCopy%26relativePath%3DpublicationLoggedOut%26interested%3Dtrue)
or
[Discover by subject area](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Ftopics)
Recruit researchers
Join for free
Login Email Tip: Most researchers use their institutional email address as their ResearchGate login Password Forgot password? [x] yes Keep me logged in Log in or Continue with Google Welcome back! Please log in. Email · Hint Tip: Most researchers use their institutional email address as their ResearchGate login Password Forgot password? [x] yes Keep me logged in Log in or Continue with Google No account? Sign up
Company
[About us](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fabout)
[News](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fblog)
[Careers](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fcareers)
Support
[Help Center](https://www.google.com/url?sa=E&q=https%3A%2F%2Fhelp.researchgate.net%2F%3Futm_source%3Dresearchgate%26utm_medium%3Dcommunity-loggedout%26utm_campaign%3Dnew-footer%26utm_content%3Dhelpcenter)
Business solutions
[Advertising](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fmarketing-solutions%3Futm_source%3Dresearchgate%26utm_medium%3Dcommunity-loggedout%26utm_campaign%3Dnew-footer%26utm_content%3Dadvertising)
[Recruiting](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.researchgate.net%2Fscientific-recruitment%3Futm_source%3Dresearchgate%26utm_medium%3Dcommunity-loggedout%26utm_campaign%3Dnew-footer%26utm_content%3Drecruiting)
© 2008-2026 ResearchGate GmbH. All rights reserved.
Terms
Privacy
Copyright
Imprint
Consent preferences