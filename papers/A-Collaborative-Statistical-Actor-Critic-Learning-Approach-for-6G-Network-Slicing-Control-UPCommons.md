A Collaborative Statistical Actor-Critic Learning Approach for 6G Network Slicing Control
Farhad Rezazadeh1, Hatim Chergui1, Luis Blanco1, Luis Alonso2, and Christos Verikoukis1
1 Telecommunications Technological Center of Catalonia (CTTC), Barcelona, Spain 2 Technical University of Catalonia (UPC), Barcelona, Spain
Contact Emails: {frezazadeh, hchergui, lblanco, cveri}@cttc.es, luisg@tsc.upc.edu
Abstract—Artificial intelligence (AI)-driven zero-touch massive network slicing is envisioned to be a disruptive technology in beyond 5G (B5G)/6G, where tenancy would be extended to the final consumer in the form of advanced digital use-cases. In this paper, we propose a novel model-free deep reinforcement learning (DRL) framework, called collaborative statistical Actor-Critic (CS-AC) that enables a scalable and farsighted slice performance management in a 6G-like RAN scenario that is built upon mobile edge computing (MEC) and massive multiple-input multipleoutput (mMIMO). In this intent, the proposed CS-AC targets the optimization of the latency cost under a long-term statistical service-level agreement (SLA). In particular, we consider the Q-th delay percentile SLA metric and enforce some slice-specific preset constraints on it. Moreover, to implement distributed learners, we propose a developed variant of soft Actor-Critic (SAC) with less hyperparameter sensitivity. Finally, we present numerical results to showcase the gain of the adopted approach on our built OpenAI-based network slicing environment and verify the performance in terms of latency, SLA Q-th percentile, and time efficiency. To the best of our knowledge, this is the first work that studies the feasibility of an AI-driven approach for massive network slicing under statistical SLA.
Index Terms—B5G/6G, collaborative Actor-Critic, latency, massive network slicing, statistical SLA, zero-touch.
I. INTRODUCTION
# ZERO-TOUCH network and service management (ZSM)
framework reference architecture [1] is an attempt to
tackle the new challenges arising from massive and diversified service requirements in the next-generation mobile networks. In this paper, we focus on the algorithmic innovation and solution aspects of the ZSM standard. Network slicing is the embodiment of severing the network into different segments that enables the multiplexing of virtualized and isolated logical networks—or slices—on top of the same physical network infrastructure. This paradigm is a paramount feature in B5G/6G systems that leverages network softwarization and virtualization technologies such as software-defined networking (SDN) and network function virtualization (NFV). Moreover, the SLA guarantees that slice-level quality of service (QoS) is fulfilled by automating the control of underlying performance metrics [2]. To account for the plethora of user patterns over different slices and handle such a heterogeneous and complex network, automated MANO operations require a flexible and scalable design that considers also long-term performance.
This tendency towards fully automated MANO has aroused intensive research interest in the application of AI and DRL to tackle challenging NP-hard tasks. Koo et al., have proposed a DRL-based network slicing method and improved resource utilization and latency performance with time-varying traffic [3]. In [4], the authors have proposed a scheme to effectively allocate network resources. The authors have integrated the alternating direction method of multipliers (ADMM) and DRL where exploit the deep deterministic policy gradient (DDPG) [5] as a state-of-the-art (SoA) Actor-Critic technique to learn the optimal policy. Pujol Roig et al. have proposed an Actor-Critic, called parameterized action twin (PAT) deterministic policy gradient algorithm where automated MANO allows a central unit (CU) to learn to re-configure resources autonomously [6]. Liu et al. have studied a new decentralized DRL-based resource orchestration system, to automate dynamic network slicing in wireless edge computing networks [7]. In [8], the authors have investigated a demand-aware inter-slice resource management solution based on advantage Actor-Critic (A2C) as a DRL algorithm. In [9], the authors have proposed two centralized scheduling algorithms that take into account latency and SLA requirements in terms of minimal demand and allocate resources in network slicing systems. From this SoA overview, it turns out that there is no comprehensive AI-driven approach to support flexibility, scalability, and robust solutions that integrating practical SLA constraints to cope with emerging challenges in network slicing system such as optimizing service provisioning latency.
In this work without loss of generality, we investigate a multitenant network scenario with a developed variant of mMIMO [10] edge computing approach as promising B5G/6G wireless access technology for optimal resources allocation to minimize the latency and automate the corresponding tasks. We present the following contributions:
We investigate the feasibility of a multi-objective and multi-action approach where model-free agents learn to jointly allocate optimal power and computing resources to minimize the latency of service provisioning under longterm statistical SLA, namely, Q-th delay percentile.
We propose a massive DRL-based actor-learner framework dubbed CS-AC. The CS-AC is a software framework for designing and training DRL agents that attempts to
component of this work in other works. http://dx.doi.org/10.1109/GLOBECOM46510.2021.9685218
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2fLLG9LxUr8zcqRL_WJyvJO3NUGnl_kqOnCszxJEn85pR8uXV8V2ckagx40IMcPOEA2EAwLrxH8fMhrr7Uu6MA2LArwRyI4W0M2KAasiNWYsSmwvBKXTXMAWatFOYhR5xLgJ55=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv24vLraN2tuCYya1mpKlBHbrjywp1pp7G04tI83O5pcOiU_P-0b8ExzNWxcfJw4XxSyF-NpIj5NgGsg3IiUHdCp2ynLnvO_bD7W3Ixb5uFEFkiYgAHHGtTPuTSfcomoda3j4o6GZw=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2mjlqbFvvKVnvqBTOh2rLqWHt7d7fpaunHOnHVrdlYwW89vn4C56dYX3sv71vVbBrPMnClyexF5_Q3EEsY26siiuPWZGdKrP7QxVf_WsK09B2BiGUkaT9RlxmAyDbUMSP6BZXz=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2-qL2HAQ00nNGzqQ3bwrd5iiDPqk3vHqnO9Wue7nMSmsEQay3jS0SIR-tiiBAjaZg7bQXeXCoFl6tahVi22IBQoD-7u3DH3hyiaH1g2-bC3MON4F2Tldtzt47ag16yGqAO7HboHw=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv03eVTdiSoxBhtHxavmiqM6L8t0z7X8oGekhzXXobmG8IERbZ253mxXlRBOioANhb3d8aFny0I_lK-lVciqal0tVLgEs-EsK55NNDJv9EuCtmx8g7sM-8cTW9d3n05K_zQcLcEYvw=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3zbYCUmErnvGXZhbWGeQu8lTa0d1hs3jqgZkcDfIWyf5PBdx0283FmOrpQMr8qIruQIbHH3qso2Nr9PdBx4Grgc6zCYSq71a--ehPRqwfncwH3xS6b1kf2n7r7tGjsgfeYNYJbTg=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1IkzlZ7wOx1Vbwda3deTLL38NkeCKlZQdZBZe8qEKT6cXX7TSAqk2ZODIfI0x85XdqJ1TBDLYASjXW6T4-VE8rb6mz0r6hiEv8bqUJ1Ocz5ERp-sILwDDx6WBtG3MyTKRKOc0t3g=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3_UBGbGf48HHLJwiJvHDfJg08szrM0Aedhq9l6Bo9qTN3uYNRpnVRSzZkTQiQSSx-YL09YzySS6mxZrbonsiFOmzCjggp_uQJfrz6iq5gXCSCbC5tBmt5xgapqZDp7gHBt_MUv=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0KywlcGud0YWf3L2ZF1X_4FZHVNJx-VtKvN5CBjpxXfCZXmW_TkUS57oi8HzkOV8rOYzZt5lAg6PsDO2eGyeSoqlMBiIFQhaNy0b9ZjrjuVFKjIZyp4JizK5nuTplT2rN7oWGK=w515-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2TGR1a_MLZJjwQx5MJnpg6uyMzSsoXypOaokJuJA0kzyrc9tcD_d5FtN7mR2lqVKntkem8Rz7NabIrSPEUq0pMoZnu_wHDRAbv56y3nt2Qt7W6Hno8avd7EsdcW3J7YYfeYkn11g=w515-h144-v0?authuser=0)

address complexity and scalability issues. To cope with control challenges in network slicing such as increased dynamism, heterogeneity, and extended training time of slice instances, we separate the actor from learner where CS-AC can be scaled up to several thousand parallel actors-learners across a large collection of tasks without sacrificing data efficiency. We elaborate the main motivations behind this approach in Sec. III.
To implement distributed learners, we combine deep Q-network (DQN) and policy gradients in form of Actor-Critic [11] approach and propose a developed variant of SAC [12] that we term stochastic Actor-Critic to reduce the need for hyperparameter tuning and stabilize the learning procedure.
We develop a 5G RAN network slicing environment called smartech-v4 where we consider both power and central processor (CPU) resources in a simulator interfaced through OpenAI Gym [13], which is the most famous toolkit in the DRL community.
II. SYSTEM MODEL AND PROBLEM FORMULATION
As shown in Figure 1, we consider a slice-enabling cell-free mMIMO network scheme with edge-cloud computing (central unit/central processing units) capability and distributed access points (APs) connected to a central server via serial fronthaul links. Let us define the C-RAN network consisting of N APs that cover M single-antenna users in a downlink setup. The network slicing architecture consist of L ∈ N slice instances where each slice accommodates Ml users with
∑L l=1Ml = M .
Each user M sends network slice selection assistance information (NSSAI) to assist the network in selecting a particular network slice where it may be served by a maximum of eight network slices simultaneously [14]. We suppose each user just requests one type of service and thereby one slice instance at each decision time step.
Figure 1: The slice-enabling cell-free mMIMO scheme.
We consider resource allocation (in NFV) tasks where the mobile network operator (MNO) collects the free and unused resources from the tenants and allocate them to the slices in need. It is done either periodically to avoid over-heading or based on requests of tenants. Moreover, we consider another action concurrently to allocate power to different users. We assume that all the APs are connected to a central server that maintains and deploys a set of virtual network functions (VNFs) to serve the users of distributed APs and also hosts agents for the training process to learn best policies and actions for scaling vertically the computing resources and consequently scale
horizontally for VNFs instantiation to minimize the latency according to system states.
We follow a slotted resource allocation scheme, where the central server allocates resources to new arriving users at the start of the next slot. Indeed, the time horizon is discretized into the decision time step where t ∈ N+. We define (t)l as number of new service requests from all APs for l-th slice at time step t where it follows an independent and identically distributed Poisson process with parameter λ(t)
l . Therefore, the probability of new demands to arrive at the central server for time-slot of duration T is given by, P (
(t) l = ) =
(λ (t) l T )
! e−λ (t) l T ,
where λ(t) l = max{x ∼ N (µl, σl, ), 0} is time-varying value
to capture slow variations of network traffic over time by sampling a Gaussian distribution with parameters µl and σl [6]. Let us define vector of channel gains from the all N APs to the user m as hm = [h1,m, h2,m, ..., hN,m]H ∈ CN×1, where (·)H is the conjugate transpose and C represents the complex set. Let consider the following channel model [15], hn,m = 10−L
∗(dn,m)/20 √ ϑn,mΘn,mgn,m, where L∗(dn,m)
denotes the path loss with a distance of dn,m. Moreover, ϑn,m is the antenna gain, Θn,m is the shadowing coefficient and gn,m is the small-scale fading coefficient. The beamforming vector vm = [v1,m, v2,m, ..., vN,m]H ∈ CN×1 is associated with user m and whose expression is given by [16],
vm = √ pm
( IN +
∑M j=1
1 σ2 v hjh
H j
)−1
hm∥∥∥∥(IN + ∑M j=1
1 σ2 v hjhHj
)−1
hm
∥∥∥∥ , (1)
where pm is beamforming power, IN denotes the N × N identity matrix and σ2
v is the noise variance. Then we define approximate data rate for user m with respect to channel bandwidth B̂ and signal-to-interference-plus-noise ratio as follow,
R(t) m = B̂ log2
( 1 +
∣∣hHmvm ∣∣2∑M
j 6=m |hHmvj |2 + σ2
) . (2)
We suppose each user m has a task to be executed. Let define data size of task m as d
(t) m = R
(t) m k
(t) m , where k
(t) m denotes
the transmission time and we consider the coefficient ζm to compute the required computing CPU frequency cycles ∆
(t) m as
proportional to data size of corresponding task, ∆ (t) m = ζmd
(t) m .
Then the computing delay is given by,
D(t) m,1 =
ζmdm Fm
, (3)
where Fm is computing speed of the edge central server. The n-th fronthaul satisfies, χn,m =
∑ m∈M Rm [1(χn,m = 1)] ≤
ϕn,th capacity constraint, where χn,m ∈ {0, 1} is a binary variable to detrmine the association between the n-th AP and the m-th user. Let define g-th flow as a competitive flow for f -th flow, then the f -th flow should wait for transmission of the g-th flow. To compute the queuing delay n-th link we have,
D(t) n,2 =
ψλD,n ϕn,th
, (4)
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2aYwnIx-s_S_kpygFteyRjiGyHhnMYrif8vbEvVrSbZUGGzTuVI9PGh9EFXR2ixMThGQB3FVAechSg-_c8XKugxAdtIBPQu5zs3eXPUOGFMJr08-mUlhPS23Rkt5UUVCuWG5UoUg=w110-h88-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3xZkc9iXg5sYmLK4DTnia9-wz6MFmCLISj5x7qK5BMKZwkxez4RqpBfwCcZ33KrEi5Qb-ydpv8ICuzgGL-gkc7ZA825sLO1_5_prMKxfVJWbRPND0-0fgL6GGhDHhNPPAPZURW0w=w126-h88-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1BdK-1_j5uxunNutRHos8u-WCJXliOZ0cF8YQmgIl_Cqg3q5GlhvYTlA7UNeryskU4TAEKJtJryWG5L00oBd-5Xou5KcGE5CyNfxVfO3q-Y_kVTFUBZfTA7729kMoFkbWKRW55=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0kd3QmoigVX2BF1ppuQ3ctlDoUX5qWVlUPbpBifkqSRZdOOTohnZnjP2W0weS08tcYWqn8GEQ45ybWrZIkkMNys4Mnpud8RV_a9-SR-FMAJ5xMdKpyvDV9-w5bsONiiVISx9HVgQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3z8ekZowakhOBqeRNnXWlYExz15PuFpBf7yqWuHIVt3e0XJrGb8dsrISxQVL0g7Oc6WQCVhIpxNwdnMYwZ8Onc4QTNJORsbzoGtJiXxVlwgCrcUAkWFPp8zLFS3dDn1S5Dg0827g=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1oCZ38aXYjE82iTxEMQGCODV-moPQY1qcifEpAQldq1LjYIkhJr9WkqWXL92kW7xaU6AZpAk-F8g8KDt2jk5FACWJt5hg9blaBAD0msLi5jaUszSzRrhMzckyPOzo_vMmZBUds1A=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2p6HUyDpPYDcrTaH-rh8zEwG46b0yqLvfGmUYTvqMNP7EypTzqmLqxzIfjbTEIz5J14NQFnun7A1K4-YpVBeq9suGmC6x2TO5hfSLb3CJwmZVN5sr0AE3GO7aj1satl0naVs3X=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3lh_cxZRCuLmJZcyHCRb6DwrvRcVTC7I31u-cEmwV6qSkjhRXyFIHmitJ8FL61CHpXigdcD7CtMOJaK_2oMtCHEfqm-aoP1cym_NIZ_-ZLKTB-MlSSq9UjWWpPgezfDonoRVlchA=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0rWKuFTXfsuNTVdSOU_uIdMCjPM-7POfSNZd2jmxMdHOQ_B7XOhWA_hUZywK4V1Fh9rx73TP3lOzoBBsivEf0NcLrbcMuePIeyGZDEnfWIclqB-R-LBx0HpU7yweN4ZrOKOZEO3Q=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0FYZL85VAVv07gK0Bs0329AufFTGvAq0hfmvP81wZtGF7zfod8C2w1SVoUPjoLchbzxuRXQK47IOWTEdTDga7Y6YrX7vdEJo_K8tCiTXVPH4pvIIjA0xnX-sH7ckH_TVz6EIgyPw=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2ZGTzFx773TD8smlgq0Bju7UZr7UMvZwjJeArDu40Fqt_WSVBn2SM3cgMN68RnpnBglLxNpnR8Am2g6gIA0Pi7fyLLiwNyXFL5cAhiUZi33OYTpfYFkxCSdY_9r4BFjoau1DJsZQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0o67lgXxnSgMtp6TAwipZvuP7Ua0l2a9mXJWC8gHfrcm9nS21sSkUqHhJ5ChOzWI3fZ1-R4NxPevQGeRYozCWSqc2WejAgI0TKi2YL6LIsFhg8yk0FwL4vyznFp0de4Apcl_k2Pg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3MyN7R2KgOPZ8_ZhWNwMs8jtbEbgp7Vk7fCsSl9rBqmIOo6T9CT7YdiBFeWILIkkePVMXzwcON85vyW_A5ZXEIVp4RuPhgXzpGhOD4hw0mLFUUvISGNQIYJ6Ny2AcWh45o6_tzSA=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0bkKyBdOBc4yTPeo473Dbt8yw8lUkbf2Uots_2wa_St9TUbkKsOaMGOBCunPEUxwqao2YiRgfOCf7G6wY0k3RZOqIWXBUFMgpEDveu9dyTW4x8YHs2xs5uKjPnnjVfIE08febtCg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv28OqWlzQHvgU_0wtI4bZc3zD-ATPHKt16aOsNsdoqWqsCsD0QBRHnXb28qFKjOmxTxOrKpNQYrR99FMdipmjU0NgKoGY25AwZFXb4YloI3W5tseWU8MX4eWMnmny3ItDqjbrOoqA=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2vsIfoKh0LocUDbvaiIydAvL5T50u4QWY30mR5NCgYJsOsmd-KvSt7Q3a8DAaX9Q_AnCmg2wLf6koQ1YkNy_xnuAzd18MtUk4OSgSA0QUHrN9TaGuR7wUeHV45v6cbjm3VEMTL=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2eQeLzmlYB2cBYSskp5loK4jwNScP6h3uX7vDq9ZWsnXjuwVAreyzw1ijj5BTDWKJbdHvuWFZ_SAuRcjLpRQ4Ee2goHMDs4lyk03WqsKUbzZzzMPQBqAYwXeNpbJkU_ABDS1u9Vw=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1K58xIaueV1bsEH8vlN94GeEcFSxYiyZrjn8eeGIUCmscP1_Nwv00tcQ3rn7pmsoT3eZ3rN-Ik8dfzMyMFTbx89OK8rGHegegvOUH6M8HPsa09sx17tBAS2lXGhTOpvGlkw2dyNw=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1syZ-HH4sn48U2jeKyxQDmLnMnzVy_Riw-XCW7UBiI2PANwyNB0WYTnHPjf8lAKFbR_VCdcAfm2sHzcdPLlRHnZNjWsyGLYZGKfNjHthszw0dIqtMd9BgJEiDSAm9orMmZQaYBEA=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1EYm3yplTCDVa2gKew7tGYxOVH-x5h6pa9KzsClC44umAt1oGMqMluFksJgQpNE_WQwXlKugAZYs_VJMJEw2S5m07h8W4D2xctQefSYhws5TwJ_IOBmBwQ-bmO9PtJm2LZs6womQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv15oQiicWZZez7futPX9tR_APkiQl1EQOv67BPFLlujpL82EAezrBafPUfoRtZ_yoOp_J7njDN5iaLI150x1vM6MgjEXeDVwKwK1AWAOLw2fdNZHe7dC4gKba79Z6s6dknWSDeFFg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1Yl-wltG5hisvfQm_w_6TPEeZEm2YYQnqaaYW_kmAzqPfMnERFeGCP7CXAJcPW3U6aFU4rhX5zvjV9u4-t4ntLxMVVrsyaH64Eh5u9G3-0aLtMQW6eKRORqzU0GRYlWno-xfrP2A=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0MoePEOkySoiihtScRPlY8yRc0yIH5coKQmJogWE4EXuzxkYNh4qdssGgErQ5bPr-1IbKVjIBW3dcS-jBSg6cYz1LxXqXWiRElBla_rC1kdWYKoqmidvL-0COys08MBfNudp1Zzw=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv17LpPG_vkxRcQJTUEQh2xuX7iGTxQWc0KEspp14s69qzJ6vT7yMSbduZ3R3HkcZ_DttgPIDd5BDB3eUnFRxt9q8NJjnkTdye-aKKsnDYdFigdlGz0R1B5bo-W5xcKtz81UqeqwWQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1mgA22j6Pf-jftooW5s1zzjYybv-MVqVtJGP6ZbP-PgpntXMKTb4OlwsSgU4hrw4MgS0h7J9BTis6m1NW0p7aXQJR3lg6cMwnfJ5agVsuJUUhch6Q9tpbW4IJl_LmrDN7Rq2b6rQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2LHhq_pD9LNg1dq6Q3hPZDwDzccnV4T-pMMx452vu57EpteiPmHJf4MP_l-PYftGYflUDbHz0YOxH4QtzoMeDElAlJUqdhsWy4oRHerP8YTwbSr_HnAR27BUVHbuv4rUxw9fUHJg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1ONEhKvfXgZp3NfHB_WeEGoas20W6bzjPUxbIlgP5afo2iaMGdeIhLXIsv_rNLQ00B888GtcAz_ldQiz-QHG95orn0xNv8vp6NhkXVZhrr3rvJMC1GlLnyc5NSApFXO7aCtjqP=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2_1iOveXccmwRRtIgk--07ZF9lPziEfkDtfl1CwWxqSzCConAaN2vnVQ8o1wgPXxR3WOY6vNkpMN1AhviTVdra9hWuXo9ag0X06spycjI6Q0s8tdndhoAPzSqwVuVTJAWwQHw5=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0io6bWFMbaIxeKzOeZCi0yDQ9fAgrkjejGxFODUkjX_IVlKAz8xSSw207iVKKWAr8k7vugef3rw6Jr9mspicCpXbJwsEMmtrk5S08b3UF14fgeF_sNbOkX5EA0o-AQGAYat10G=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2TijscSP4TFxuMec1Yl_Fc1TybyeMK2mAiz8VWtja-Eca7H-zrWPw7ljb2wluPIEKC8YyXlSGCW87-dq48_utoqusbIppYBsSVqN5gayHA8LzurVBDd3Mr01lFO3qQEuOs9rjrkQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2IX9VBPAGGps1FPkzy_uw3eoS9K_SRKKq_CCSLTRZJ-RKcHCDndA7O42JNk1oxgLwl1BpjBTp1pIo58pMly6yDjE-jrSa-Y7Q2vRxkM7_GA6PpZONj8QMIinkocXnjICtaC3Z26g=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv042xVo1CpfuL2DCU_32jeO3V_livjl4AhgT2RrrMuBCGlWMwPP_0AxpQm2zEwhCtdQzOEcq-w-YuC12r993PunaBh3hdPwnS22t3hYCpmdGBXkNKJnY1tz7ZvGO0GqWIkDa9Pvfg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1jZq7yNBZChfh74A9MJE2XDcrs2Kc5mBSBMkxytrdYwJHGaBXXkyjFEuniUGhhT--ol8ku9-jqr9msoF35t8Mb5-0pZSbtTWsa7L4eQJQ5gkhYTBBHvVVdNioDNEs0p_-X0pNVnA=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1va7P7z4NCUyysM9KK-OXgMWFEk272c8FGGG6wJS6qXZc2OX3b9z7WOxdhx286sFgUj61h-l43GPyChz_0-qpNMJG9kT2inoZzbB_mn0dv8aRj48U3HSVIfV3OSbwSifLnafgX=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0QzfBNi95aCPyq6z25vkRl4oMK8jFRiEJMAwB6Cpiu3E9mDtkfo8QYG53OkTEqYA-h9m7x5knqti3JSGm5im1xIsbnxX_gqvQc09GKJSFKAUdm5Z_f1E0_WG2Fl9CZeicZOWS9ug=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2coiQhiTU8QEanexzDOpBTIm3rfc3QIJmO6WlfHOD0055Hu5-iTRismNSEa6KiyfzjxQdTtgGVBpjbmdDVEzJCtQyHyUrmnABqy_avPpoSVBl7dTGzqed89lg4l1T0wzqpKg_Z=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1esN1WB7vUS9jmV6KgrWXs4zG89b-pQ3WOihyRjx_6K2MPRURa7gXYHJF0e3KcD0Ycs3IpCd7pccCRPLIcmOsfqLGRUT9tzEgE6D6YAFqeVQnBD-v2Bfjx2IttA_eho4jpE7crXg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0jwNadU40vf2MLb1YWqJ64ikzSFs-1vdeZKsjPy7bEJFc-vUsga13fENIB-sV9ugAanM83324kRpQFyZlEaNsnIf_kNt64IMiw9xzYYyCelhcOoibFn6JW64xm_nee6xSG5217kg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0PQ8RQE3tSX_YdvJ-D86sCbumuXb-8KBEDwvzJzjaaubaM4ZXsK39sxmhKUtTt7gNiVLMaUrHBkLyR2QcWzLk0k78RqI_1slZUhHMgu6IaoaqmfWyr9-Tli0uczeqIJIjl3v3bEw=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1DpCvPOAs_MGr9vHcFUCzDrqcZ09b4BVRTT4llfwUVnnfPQ0ex1HFozeXd7jOFSRas8gKCX-pqrjBrcP02GOIIj5SRk6Ft7UKmGbDnQkPL7pMipEi7ZdnIhwlIKLI79WCM_Eawfg=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2ZXvsapriG7SubbINW_uV-3atx84pTWa_gsfomv2Hx60MfKEbAL2Nlz-ukm8DZyfzSbhRWKvCe4rqBy6upqV00a-luglKh-qCqIhMcrzcBxvZKEQLxydZNLbL_qM0tC5aeQrI2=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0jxASxqwmHzt5asOrOxMUFGgYjO0EGCl4hfrFcg6RLZWscYFUWbl_Sj1QB8PH0UUE0gv0mZsfgaaIW0VAp8S21T03EiZ2DgSh5a1CTHabx4t_VDwZl_lQEZyldHYrlp0ghz0IbgQ=w451-h280-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3qSzCRsTvYUAp89azRcWOonHw2NjbZxVZqgChhCQNRfbh3tVAMTJN-iXtbqrGvlNCOZ_mZKFiiUVHVcmhPz3WX5RgoFQ9wHjnRz233tY1A10M82UUpIOB2jvxiuGHEbEsTR1boYA=w451-h280-v0?authuser=0)

where ψ denotes the maximum burst size in a fronthaul network [17], and λD,n denotes the number of competitive flows at n-th link. Therefore, the total delay for each task m and corresponding fronthaul link n is given by,
D(t) n,m = D(t)
m,1 +D(t) n,2, (5)
and thereby the optimization problem defined as,
min
N∑ n=1
M∑ m=1
D(t) n,m (6a)
subject to p(t) m ≤ Pmax, ∀m ∈M, (6b)
∆(t) m ≤ ∆th,l, ∀m ∈M,∀l ∈ L, (6c)
χ(t) n,m ≤ ϕn,th, ∀n ∈ N, ∀m ∈M (6d)
f lQ
( D(1) n,m, ...,D(t)
n,m
) ≤ ηl, ∀l ∈ L (6e)
where Pmax is the maximum allowable power level and {∆th,l} is the maximum CPU cycles threshold which can be set based on MNO’s preferences and policies. A typical latency SLA between slice l tenant and the MNO consists on imposing a long-term statistical constraint on the distribution of latency values. In this regard, we invoke the Q-th percentile metric f
(t) Q that captures, at each step t, the actual latency value
below which Q% of latency samples over the measurement interval i = 1, . . . , t are located. We then enforce an slicespecific upper bound ηl on it. To calculate f
(t) Q (·) over set
Yl = { D(1) n,m, ...,D(t)
n,m
} , the elements thereof are sorted in
the ascending order, i.e., Yl = {z1, . . . , zt | zi < zi+1}, and then the Q-th percentile is derived as,
f lQ
( D(1) n,m, ...,D(t)
n,m
) = zj , j =
⌊ Q× (t+ 1)
100
⌋ . (7)
In this constrained optimization problem, the system latency closely depends on date rate R
(t) m , the underlying computing
resources delay D(t) m,1, as well as transmission delay D(t)
n,2. Specifically, user m allocated power pm has a direct impact on the achieved data rate and thereby the required computing resources for VNFs as well as the resulting computing delay. This approach presents correlated models where the main aim is to find the best policy for jointly allocating power and computing resources to minimize the service provisioning latency while respecting the long-term statistical SLA. Following model-free DRL-based approaches [6]-[18], we formulate the problem from an MDP perspective and develop a new DRL scheme to cope with the underlying high dimensional state and action spaces as detailed in the sequel.
III. CS-AC
Figure 2 presents the proposed cross-platform framework (CS-AC) concerning the RAN data center. The architecture consists of six main components: i) The network slicing environment (smartech-v4), ii) The slice-level SLA buffer that stores the historical SLA-related metrics, namely, latency states in the current scenario, to instantly calculate their empirical
distribution, such as the Q-th percentile, and feed it to the DRL block, iii) The parallel actors typically run on CPUs and interact with network environment to generate new experiences and behaviors (st : state, at : action, rt : reward, st+1 : next− st) asynchronously and enforce the best actions, iv) The experience replay (buffers) to store past experiences while coping with catastrophic interference, v) The parallel learners to train and optimize the model on GPUs where they sample a random batch Bi, i ∈ N for all transitions (stB , atB , rtB , stB+1) of βi, and vi) The memories (Mi) for sharing the parameters and models where mitigate the load on learners for model update request and also lessens the average read latency related to the actors. The memories share the policy model of learners (φ) with actors to update their policy (µφ). Moreover, the memories can solve the problem of parameter synchronization of actors and learners because they are asynchronous. Indeed, The policy gradient parallelization approach that initially has proposed in A3C [19] can reduce computation time and stabilizes the learning.
Figure 2: The proposed software-based framework for massive network slicing.
Separating actors from learners in a network slicing is motivated by improving the learning efficiency referring to other high-throughput learning frameworks, such as Gorila [20] and Impala [21]. Unlike the previous works, the inference model in CS-AC is executed centrally by the learners. This approach can reduce bandwidth requirements for transferring updated model parameters from learners to actors while the multiple buffers and memories mitigate read latency. We can classify slices according to different scenarios and metrics (e.g. QoS, priority, and tenant ID) and assign each class (ci) to a collection of actors and learners. The CS-AC can support unbounded limit actors for a massive network such as network slicing. To reduce waiting time, the CS-AC ignores the slowest actors. Following MDP in RL parlance, the state (st), action (at) and proposed reward function (rt) are defined as follows:
1) State space: The state space provides some information about different possible network configurations. Indeed, it helps to learn the best policy (mapping states to actions) through interaction with network slicing parameters. In our scenario, the state transits to the next state at each time step t as input can be characterized by S(t) = {S(t)
1 , S (t) 2 , S
(t) 3 , S
(t) 4 }, where
(S (t) 1 ) is the number of arrival requests for each slice, (S
(t) 2 ) is
data rate status, (S (t) 3 ) refers to computing resources allocated
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1ShteDsQsi0NRUtZXJiwoRdn90W0-3aGAT38F8CAq6_GHoNcd1I1PMS5V0g0ntyTVvKlH3r8Yg0qlweUt4n09IInQhfYxwDtoLLauh6qM1SWDVMTDoxiKgMPqa5yC3PC1IoqUwOw=w58-h87-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2p4T3jKpIapapAW5hmETQVYhr8orAABJI9TfwwjsbSFWP8_kjhhglMvnVuSJTRs7HtOrhYjcnT8Qk_NNJqEfmaxKzGF0i6_C0X93lj1NYvMtVbo7ZwvaRsYszqsBXeZmc1Lw-u9A=w58-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1657hDVXI0CbBj0-NXA1VZMNIOxuwnmKrh-kYybX42BwT1MIXPVVbBfHIqJlER1V1GWV3BvEXqtPpjdsI2wA1ekDadGMyMsQyDOfi0sOBxLh2brR6C0hVuyWvCR0I1XTlQi9qIbw=w34-h122-v0?authuser=0)

to each slice, and (S (t) 4 ) is latency status with respect to latency
cost for each slice. 2) Action space: We define a continuous multi-action space
in telecommunication environment and pursue an experimental approach aiming to allocate power and computing resources to each slice and scrutinize the learning behaviour of the agent in terms of minimizing latency for service provisioning where the allocated power is given by,
A(t) P ∈ {o|o ∈ R, 0 ≤ o ≤ P(t)
max}, (8)
where P(t) max is an experimental value. Moreover, we consider
vertical scaling consists of either scaling up or down, i.e., increasing or decreasing the computing resources, respectively. Therefore, the agents allocate computing resource according to each time step,
A(t) CPU ∈ {o|o ∈ R,−
M∑ m=1
∆(t) m ≤ o ≤ ∆max −
M∑ m=1
∆(t) m },
(9) where A(t)
CPU is vertical scaling action for CPU resources. Note that vertical scaling is limited with respect to the amount of free computing resources available ∆max on the physical server hosting the virtual machine. The complete action space is given by, A(t) , A(t)
CPU ∪ A (t) P . Note that we do not
consider horizontal scaling and server selection because it requires another algorithm with discrete action space.
3) Reward: The total network cost (Problem 6) is an imprecise and very general metric to guide the agents to learn best policy and thereby select the best actions. To enforce both the statistical and punctual constraints, we introduce the piecewise function Ω
(t) l,m,
Ω (t) l,m = −%l,m1
( ∆(t) m > ∆th,l ∪ f lQ
( D(1) n,m, ...,D(t)
n,m
) > ηl
) ,
(10) where %l,m is the penalty coefficient for violating either the CPU constraint or the Q-th percentile SLA, which can be finetuned. Consequently, the total return is given by,
r(t) = 1
1 M(t)
∑N n=1
∑M m=1D
(t) n,m
+
L∑ l=1
M∑ m=1
Ω (t) l,m. (11)
We consider the number of users at each decision time step (M (t)) to make a balance and normalize the network cost between heavy and low traffic. This return function is used in deep neural network (DNN) training. We propose this rewardpenalty technique to increase the expected return (reward, in RL parlance) while minimizing the latency cost.
The learner part of CS-AC uses an Actor-Critic setup based on a developed variant of SAC [12]. The DQN and policy gradient are fundamentals of Actor-Critic methods where the actor is a DNN to parameterize the policy and critic is another DNN to parameterize the value function. Note that the actor task in actor-learner is different from actor task in Actor-Critic method. Unlike the DDPG [5] method, the SAC benefits from stochastic policy gradient based on policy gradient theorem [22]. The main goal in standard RL is to learn a
policy π(at, st) to maximize the expected sum of rewards. The SAC method [12] benefits from a policy entropy term H. Maximum entropy RL improves the exploration efficiency of the policy. The objective for finite-horizon MDPs is given by, Jπ = E
[∑T i=t γ
i−t[ri + αH(π(·|si))] ] , where γ is the
discount factor and α denotes a temperature parameter to determine the relative importance of the H against the reward and handle the stochasticity of the optimal policy.
To learn the optimal maximum entropy policies, we use the soft policy iteration method. The convergence and optimality of this approach have been verified in [23]. Our proposed SAC method incorporates a set of techniques such as double (clipped) Q-learning technique [24], target DNN to compute true target in DQN, the experience replay to memorize past experiences and solve the catastrophic interference issues, and the delayed strategy [6] to update the policy, target networks and temperature less frequently than the value network. The goal is to mitigate very high sample complexity and meticulous hyperparameter tuning and also stabilize the learning.
We parameterize functions Qθ(s, a) and πφ(a|s) to approximate the soft Q-value and policy where (Qθ1 , Qθ2) are soft Q-value functions and (Qθ′1 , Qθ′2) are target soft Q-value functions. The updates of Qθ1 , Qθ2 based on targets is given by, y = r + γ(min
i=1,2 Qθ′i(s
′, a′)) − α log πφ(a′|s′), a′ ∼ πφ.
To train the soft Q-value, we can directly minimize,
JQ(θi) = E[(y −Qθi(s, a))2], i = 1, 2 (12)
The SAC method leverages a reparameterization trick [23] to reduce variance estimates where reparameterize the policy using a neural network transformation a = fφ(ξ; s). The policy update gradients based on experience replay (β) is given by,
∇φJπ(φ) = E[−∇φα log(πφ(a|s)) + (∇aQθ(s, a)
−α∇a log(πφ(a|s))∇φfφ(ξ; s))] (13)
The temperature α can be updated through following objective J(α) = E[−α log πφ(a|s)− αH]. The proposed approach for a single agent of network slicing is summarized in Algo-rithm 1.
IV. NUMERICAL RESULTS
To evaluate our method (CS-AC) described in section III, we use our PyTorch-based custom environment (smartech-v4) with a multi-processing approach interfaced through OpenAI Gym [13] and compare this method against other SoA DRL approaches, namely, SAC [12] and DDPG [5]. Note that the benchmarks have a minor change to make algorithms consistent and all of them support continuous action space and state space. We consider a class of slices with three different slices (A, B, and C). The corresponding class consists of 3 actors, 3 learners, and 2 buffers. We discussed the procedure of generating new service requests in section II. Moreover, the size of each task is in the range [2, 20] Mb that is generated uniformly. There exist 10 APs and a maximum of 17 registered subscribers that are assigned randomly to different slices in each decision time
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3kOweOEAkGr7eDXWTEzdOq4_s1YaFWWZRXk2szBpq6D2xkSdcfj97CnbKpdYitnXcXpYUafVI0C53efw2-93NBva4DRjTHJIs-69yKgLiFm4C_vqgCp5j1r0H73TV5PeGyPa3M5w=w1067-h367-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2qY4FNOFDLUrNfc-cbSKNGnEFZGnejXTjwpfXdQRFkt6ejBE4PpOkTmGsVyXLo5_tI5A5svYmRveVmNej912gx0mVcEkD8OVR5Jq-TJ3c2Rv8IXOx_dFdznoXIDCBR3hkytdoR=w1113-h55-v0?authuser=0)

Algorithm 1: CS-AC #Actor Procedure Initialize replay buffer βc Import network slicing environment (‘smartech–v4’) Initialize action space A and state space S t=0 while t < max_timesteps do
if t < start_timesteps then Initial action a = env.action_space.sample() to fill buffer
else Select action using the updated network parameters a ∼ µφ(a|s)
end Apply the action in the network slicing Observe next_state, reward, done, _ = env.step(a) store the new transition (st, at, rt, st+1) into βc if done then
obs, done = env.reset(), False end Obtain latest network parameters from Mc periodically t=t+1
end #Learner Procedure Initialize actor network φ, critic network θ, and temperature α Initialize (copy parameters) target networks θ′1, θ′2 Initialize learning rate `Z , `π, `α Initialize memory Mc while t < max_timesteps do
if t ≥ start_timesteps then sample batch of transitions (stB , atB , rtB , stB+1) θi ←− θi − `Q∇θiJQ(θi), i=1,2 #Update soft Q-function if t mod freq then
φ←− φ+ `π∇φJπ(φ) #Update policy weights α←− α− `α∇αJ(α) #Adjust temperature θ′i ←− τθi + (1− τ)θ′i i=1,2 #Update target network
end Update memory Mc periodically Obtain updated parameters from Mc periodically
end end
step, where the number of subscribers of slice-A is less than slice-B and slice-C. The adopted percentile value during the training is Q = 95%
Table I: Network parameters in simulation.
Network Parameter Value
Channel bandwidth 10 MHz Background noise (σ2) -102 dBm Antenna gain (ϑn,m) 9 dBi Log-normal shadowing (Θn,m) 8 dB Small-scale fading distribution (gn,m) CN (0, I) Path-loss at distance dn,m (km) 148.1+37.6 log2(dm,n) dB Distance dm,n distributed uniformly [0, 600]
Table I presents the network parameters. We set hyperparameters of DNNs through extensive experiments [25] and adopt a similar architecture for both Actor-Critic and target DNN models. We use 5 hidden layers and 128 units per layer with batch size 128. Unlike SAC and DDPG methods that use ReLU, CS-AC leverages GELU [26] for non-linearity. We compute the performance of the algorithms based on the total of 25× 104 decision time steps and evaluate the average over each 104 iterations with regard to the best 3 of the 5 average return episodes. In algorithm 1, freq = 2 refers to update interval for updating policy and target soft Q-value networks. Moreover, τ = 0.001 denotes the target smoothing coefficient [24]. Note that the curves are smoothed for visual clarity based on confidence interval over 3 trials.
In Figure 3, the learning curve of CS-AC outperforms other approaches in the final performance. Indeed, the CS-AC leverages a parallel rollouts technique via following parallel multiple samples or batch gradient descent simultaneously. As we mentioned in section III, the reward function benefits from a reward-penalty technique, and agents learn to maximize the average reward while minimizing the constrained latency optimization task (Problem 6).
0 5 10 15 20 25
Time Steps (1e4)
0.04
0.02
0.00
A v e ra
g e  R
e tu
rn
Figure 3: Learning curves of smartech-v4 network slicing based on continuous control benchmarks
As shown in Figure 4, the parallelization approach in CS-AC yields performance improvement significantly compared to SAC and DDPG methods in terms of wall-clock time consumption on the network slicing environment. Note that the Actor-Critic architecture in CS-AC consists of 5 DNNs while SAC and DDPG have 6 and 4 DNNs respectively and this is the reason for the lower wall-clock time of DDPG compared to SAC. This evaluation was carried out 100 times over averaging of 50 time steps. To analyze the final performance of algorithms, we should consider both average return and wallclock time.
CS-AC SAC DDPG
2000
4000
W a ll -c
lo c k  t
im e  (
s )
Figure 4: Time efficiency comparison.
Figure 5 demonstrates the performance of CS-AC in terms of latency compared to SAC and DDPG. The agents learn to tune optimal power and computing resources to minimize the latency concerning different traffic demands and network configurations (states). Figures 5-(a), 5-(b), and 5-(c) show that the performance of CS-AS is better than other approaches for slice-A, slice-B, and Slice-C. Indeed, the CS-AS can surmount the curse of dimensionality while coping with the overestimation problem [24] in Actor-Critic methods and stabilize the learning procedure. Figure 6 presents the latency percentile vs. Q after the training, i.e., in evaluation mode with η = [10, 20, 15] ms latency upper thresholds for slice-A, slice-B, and slice-C, respectively. Since the CS-AC has been trained with 95%-perectile statistical constraints, we remark that the three slices are approximately respecting the enforced latency upper bound at Q = 95, i.e. the long-term percentile-based SLA is respected.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3MV1K6mdsB3qulMJZsP79FJKv6JQs5h4aO8FATQLHYRTA2P9hTtb35WdqfAsITiz5mqPUkz2UYK58yAumqUOXOSfReNoioy7WS2pQ1-Q7gwZvhal-zTyAH-d4zWg4fwp_1aF9K=w267-h119-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1Lol5KloyMwFA4uwJOWbXm4hnXuKma81cv3TJtCXmpwlDzmA6_E9io9jTYo_GcDsHIzm4g9jzgAjdtpAnM4cGgK63CR9QrPYmuieRjt2AbcXtGMZmbKypemFEyxjTVERB8QxiESw=w263-h108-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0ZWb2HhZ0gqjC9VKwO4crADF1BJ0H8QXdaLkyUwbCCK1LDGS4IjYk5A-TRv-dXZMpFDfVdRmAI1JRkjIwvLUuZ9XRILlU3EJjFg7X7SWbOSrrHZvQy0GP1bnBVUXC3OcpWmhXKWg=w642-h584-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3jCeg1AhYC68O_LGTjPDp0JvJwNikHz-9Ry2XW5hpqie6owcW9bt9FhdaxexZghI2IUu2Ne22Gopa6B5bLzU4mvv0E3M3_FXNnCl9efdxLXTru32isn7F_BU7Qa5fzzx4P0UKT7A=w671-h63-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2WJTLccBzbEKqFhELezxFJPwtk0QNOGcTOSfZymjtjwv-5fYNLSLOb1eXJmdXUtfD22BBaHvPz_r_bhYnz4pLSlaXfTxwuWtXlJrQFHKMnva6xgbIHE4PbvKvdGvr_0zCFViLN=w642-h584-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0yJijBKG90pXNgfwI2Lh7S4PnnRlNXrpyfwpTsXQuuqY3KJFlXITEupbZjRRW8BrD19B5gK6-EBli59fJLRbS9AXNMgX0pmdlyZ-EngR0K9xdeEXF4LTesUNflfkpx09WRJWHXDw=w671-h67-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2C1k01Sa4y1wHt5fgy2aR10w03vE1xhTTYWCZciQxpoL8e-rRPEYDWOBnDPgZKOc8GrPJ4-ZWsvlu8n7oH7rhxMEDKgrt8ILgynJTCDVpm_yq10aSJdP6MIuK0z1pqg1WHgOATyQ=w642-h584-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2vrFwK-xXAGo-cJeWcWkIimTDM0EVd9SKOaFd1VU7Nt-dls2iCJCjvJk3J7ZcchSEWoSGA_9a8laBAhsk7d2HxK9wz728jE7ozCG31oTbc1fpUFdrrebGloFXSlChDjNz2GPA6Jg=w671-h67-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2rgiQ18eEm_OATmAHQUyG31fzxY8w2NFM3W-aDTa6iDtgUVgUnRzFF3UIWexLu17RmNFGhqqA3FC0b3f2HDUYyZhYrqPzY56cSqn6fk8y6OAJ1wIQO-bGE6loSgrgmVdNtd0afng=w338-h146-v0?authuser=0)

0 10 20
Time Steps (1e4)
0
5
10
15
20
(a) Latency (Slice-A)
0 10 20
Time Steps (1e4)
5
10
15
20
25
A v e ra
g e  L
a te
n c y (m
s /u
) (b) Latency (Slice-B)
0 10 20
Time Steps (1e4)
5.0
7.5
10.0
12.5
15.0
17.5
A v e ra
g e  L
a te
n c y (m
s /u
)
(c) Latency (Slice-C)
Figure 5: Network performance comparison between CS-AC and other DRL benchmarks.
80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98
Q
8
10
12
14
16
18
20
L a te
n c y  Q
-P e rc
e n ti
le  (
m s )
Figure 6: Latency percentile vs. Q in evaluation mode with η = [10, 20, 15] ms.
V. CONCLUSION
In this paper, we have presented a novel AI-driven software-based framework for control massive network slicing in B5G/6G, dubbed CS-AC. Specifically, we have considered a slice-level statistical DRL method based on the SAC algorithm for allocating power and computing resources dynamically to minimize a latency-aware cost optimization under Q-th delay percentile SLA metric. The numerical results of the proposed actor-learner approach have shown that the target Q-th percentile is respected while also guaranteeing better performance in terms of latency and time efficiency compared to other SoA DRL benchmarks.
REFERENCES
[1] ETSI GS ZSM 002, “Zero-touch Network and Service Management (ZSM),” Reference Architecture, Aug. 2019.
[2] M. Asif Habibi et al., “The Structure of Service Level Agreement of Slice-Based 5G Network,” (Invited Paper) in IEEE International Symposium on Personal, Indoor and Mobile Radio Communications (PIMRC), 2018.
[3] J. Koo et al., “Deep Reinforcement Learning for Network Slicing with Heterogeneous Resource Requirements and Time Varying Traffic Dynam-ics,” in IEEE CNSM, 2019.
[4] Q. Liu et al., “DeepSlicing: Deep Reinforcement Learning Assisted Resource Allocation for Network Slicing,” in arXiv:2008.07614v2, 2020.
[5] T.P. Lillicrap et al., “Continuous control with deep reinforcement learning,” in ICLR, 2016.
[6] JS. Pujol Roig et al., “Management and Orchestration of Virtual Network Functions via Deep Reinforcement Learning,” in IEEE JSAC, vol. 38, no. 2, pp. 304-317, 2020.
[7] Q. Liu et al., “EdgeSlice: Slicing Wireless Edge Computing Network with Decentralized Deep Reinforcement Learning,” in IEEE ICDCS, 2020.
[8] R. Li et al., “The LSTM-Based Advantage Actor-Critic Learning for Resource Management in Network Slicing with User Mobility,” in IEEE Communications Letters, Vol. 24, No. 9, pp. 2005-2009, 2020.
[9] F. Fossati, S. Moretti and S. Secci, “Multi-Resource Allocation for Network Slicing under Service Level Agreements,” in 10th International Conference on Networks of the Future (NoF), pp. 48-53, 2019.
[10] J. Zhang et al., “Cell-Free Massive MIMO: A New Next-Generation Paradigm,” in IEEE Access, vol. 7, pp. 99878-99888, 2019.
[11] I. Grondman et al., “A Survey of Actor-Critic Reinforcement Learning: Standard and Natural Policy Gradients,” in IEEE Transactions on Systems, Man, and Cybernetics, Vol. 42, no. 6, pp. 1291-1307, 2012.
[12] T. Haarnoja et al., “Soft actor-critic: Off-policy maximum entropy deep reinforcement learning with a stochastic actor,” in ICML, 2018.
[13] G. Brockman et al., “OpenAI Gym,” in arXiv:1606.01540, 2016. [14] ETSI GS NFV-MAN, “Network Functions Virtualisation (NFV)-
Management and Orchestration,” V1.1.1, 2014. [15] Y. Shi et al., “Group sparse beamforming for green Cloud-RAN,” in IEEE
Transactions on Wireless Commun., Vol. 13, No. 5, pp. 2809-2823, 2014. [16] E. Bjornson et al., “Optimal multiuser transmit beamforming: A difficult
problem with a simple solution structure,” in IEEE Signal Processing Magazine, vol. 31, no. 4, pp. 142-148, 2014.
[17] Y. Nakayama et al., “Low-latency routing scheme for a fronthaul bridged network,” in IEEE/OSA Journal of Optical Commu. and Net., Vol. 10, No. 1, pp. 14-3, 2018.
[18] Q. Liu et al., “EdgeSlice: Slicing Wireless Edge Computing Network with Decentralized Deep Reinforcement Learning,” in IEEE ICDCS, 2020.
[19] V. Mnih et al., “Asynchronous Methods for Deep Reinforcement Learn-ing,” in arXiv:1602.01783v2, 2016.
[20] A. Nair et al.,“Massively parallel methods for deep reinforcement learning,” in ICML, Deep Learning Workshop, 2015.
[21] L. Espeholt et al., “Impala: Scalable distributed Deep-RL with importance weighted actor-learner a rchitectures,” in arXiv:1802.01561v3, 2018.
[22] D. Silver et al., “Deterministic policy gradient algorithms,” in ICML, 2014.
[23] T. Haarnoja et al., “Soft actor-critic algorithms and applications,” in arXiv:1812.05905, 2018.
[24] S. Fujimoto et al., “Addressing function approximation error in actorcritic methods,” in ICML, 2018.
[25] F. Rezazadeh et al., “Continuous Multi-objective Zero-touch Network Slicing via Twin Delayed DDPG and OpenAI Gym,” in IEEE GLOBE-COM, 2020.
[26] D. Hendrycks and K. Gimpel, “Gaussian error linear units (gelus),” in arXiv:1606.08415, 2020.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3DXXRshbzMJX4Z2OQTnLbLsD95MzLrsmbaEZzn_OASdiIgs0QD8F_RyQxHtzxIJXhj-C7WQqrRliNKJBmcjnaL510nqipuxVgWi2RbgWVdOndQqV0UTDoVcGOiCEOfAysjO-3a_g=w220-h215-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0-UlJ4WN4D3-AwbC57w5A8Jpu0OUk2cXevYrLF01kw6yX3O9Q7Y4JYFPDjNowOC0V2cfY6ypGLRk7Ysvz2eVLMeUms1ONg1WGowAcy6_WZfW8bKQcMDDGjmkPqQQzzhuNMwvdTrg=w220-h212-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv293UEv4gyARuOWxeEXKHhURImr8QoOBlUQ4_vvBoazt_nI0qp4Vv6_2OfEXZAtthkg8UWQbj13wNCNseJpBd3LNVQ21N-V1VakQicPiTKYbJvXJGHMM-4riITonlSZ2djW9g1xTw=w221-h204-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv33jBVCgZah56esMAU9q1SuT5w4vXVs73tkElTlLL7vWckS7XuS_WduBlwJlE7l6x4M6zF0sb4m9SzlHxApSQpIVREFCYakaglCR3ks8R7sxcUMwQqUllQ5ZH0GzvZK1jm7P9ZH8Q=w331-h180-v0?authuser=0)
