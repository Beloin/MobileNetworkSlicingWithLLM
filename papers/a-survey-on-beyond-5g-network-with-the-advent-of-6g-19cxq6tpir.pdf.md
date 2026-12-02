
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1_5T51Zf6YmoPdm0s0Pl1P91SypN98u5N7oki2J8kAz2ZQ1f7DYLAnoFyHNYIySBfF9Ju9xFbUg6ApbysqxORR0WmAnb90KKajFGgu_zcX0yDJujE-idMDy119I0VTc8tAbPdI=w190-h46-v0?authuser=0)

Received September 13, 2020, accepted October 8, 2020, date of publication October 15, 2020, date of current version May 12, 2021.
*Digital Object Identifier 10.1109/ACCESS.2020.3031234*
## A Survey on Beyond 5G Network With the Advent of 6G: Architecture and Emerging Technologies
ANUTUSHA DOGRA 1, RAKESH KUMAR JHA 1, (Senior Member, IEEE),
AND SHUBHA JAIN 2 1School of Electronics and Communication Engineering, Shri Mata Vaishno Devi University, Katra 182320, India 2Department of Telecommunication, University of Maryland, College Park, MD 20742, USA
Corresponding author: Rakesh Kumar Jha (jharakesh.45@gmail.com)
This work was supported by the 5G and IoT Lab, SoECE, TBIC, TEQIP-III at Shri Mata Vaishno Devi University, Katra, Jammu.
**ABSTRACT**Nowadays, 5G is in its initial phase of commercialization. The 5G network will revolutionize
the existing wireless network with its enhanced capabilities and novel features. 5G New Radio (5G NR),
referred to as the global standardization of 5G, is presently under the 3rd Generation Partnership Project
(3GPP) and can be operable over the wide range of frequency bands from less than 6GHz to mmWave
(100GHz). 3GPP mainly focuses on the three major use cases of 5G NR that are comprised of Ultra-Reliable
and Low Latency Communication (uRLLC), Massive Machine Type Communication (mMTC), Enhanced
Mobile Broadband (eMBB). For meeting the targets of 5G NR, multiple features like scalable numerology,
flexible spectrum, forward compatibility, and ultra-lean design are added as compared to the LTE systems.
This paper presents a brief overview of the added features and key performance indicators of 5G NR. The
issues related to the adaptation of higher modulation schemes and inter-RAT handover synchronization
are well addressed in this paper. With the consideration of these challenges, a next-generation wireless
communication architecture is proposed. The architecture acts as the platform for migration towards beyond
5G/6G networks. Along with this, various technologies and applications of 6G networks are also overviewed
in this paper. 6G network will incorporate Artificial intelligence (AI) based services, edge computing,
quantum computing, optical wireless communication, hybrid access, and tactile services. For enabling these
diverse services, a virtualized network slicing based architecture of 6G is proposed. Various ongoing projects
on 6G and its technologies are also listed in this paper.
**INDEX TERMS**5G, 5G NR, eMBB, mMTC, uRLLC, EVM, inter-RAT, 6G, network slicing, Tactile
Internet.
**I. INTRODUCTION**
The 5G networks are emerging as the foundation for indus-
trial transformation in terms of digitalization and advance
communication. It has promised to provide reliable services
at ultra-high speed with very low latency. 5G will deliver
both fixed as well as mobile broadband services anywhere
to anyone at any time. Previous generation wireless network
has various challenges related to the data rates, connectivity,
and latency. For example, the 4G LTE-A system ensures the
DL data rate of up to 3Gb/s and UL data rate up to 1.5Gb/s
with the connectivity of 600 users per cell approximately
and latency of around 30-50 milliseconds [1]. Due to these
challenges, 4G networks were not capable of supporting
The associate editor coordinating the review of this manuscript and
approving it for publication was Wei Yu .
various applications like VR, AR, HD screening, video con-
ferencing, and 360◦ video streaming. Whereas in the 5G net-
work, these challenges are mitigated by introducing various
new features, services, and technologies. The technologies
of 5G network are Massive MIMO, mmWave, Full-duplex
Radio, D2D communication, UDN, Multi-RAT, and Cogni-
tive Radio. In [1], the author has surveyed several eminent
technologies of 5G network and on the basis of these tech-
nologies, a 5G architecture is proposed. These technologies
have opened up many possibilities to fulfill the requirements
of 5G given in Table 1. These requirements are defined as the
2020 minimum requirements laid by the ITU [2].
In order to achieve the requirements of the 5G network,
an entirely new radio air interface has been developed, that
is named as the 5G New Radio or 5G NR air interface.
For defining the 5G standard properly, the 3GPP in its two
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Jiul8KldQ7Z73fPgpNaRk1j9SIlJ4VOMGOQmzD_EeqcSceiXyMWw_jbAaEcf_xZm5-wHEFABiURGiXiPUHQuMHUnWc2hJqgxd6nN2uuG5O5iKY07-NSCAR7jnhabL5wZxDVK2KA=w188-h32-v0?authuser=0)

**TABLE 1.**Various technical requirements that are laid by ITU as 2020 minimum requirements [2].
releases splits 5G NR into two-phase: Release 15, which cor-
responds to NR phase 1 and Release 16, which corresponds
to the NR phase 2. In Release 15, 3GPP has specified the
frequency band allocated for the 5G network. It has also
highlighted the three leading Key Performance Indicators
(KPIs) that define various use cases of 5GNR. The three KPIs
are eMBB, mMTC, and uRLLC [3]. These use cases enable
various services provided by the 5G network. The eMBB
provide the service of mobile broadband which will help in
ensuring consistent user experience. The mMTC will furnish
the 5G network with massive connectivity. The uRLLC ser-
vices will open up various new capabilities of the network by
extending its limits for reliability and latency.
The diverse deployment of the 5G network is due to the
addition of various new features. These features are scalable
numerology, flexible spectrum, forward compatibility, and
ultra-lean design. The present technologies of 5G systems
form the basis for many new technologies in beyond 5G/ 6G
network.
**II. BACKGROUND**
The massive demand for higher data rates and bandwidth
with the increased number of users led to the deployment
of the 5G network in the coming future. 5G networks are
expected to support higher connectivity, improved capacity,
high-speed data rates, and low latency. Various emerging
technologies that will be employed in the 5th generation net-
work include UDN, massive MIMO, D2D communication,
SCA, Full-Duplex Radio, and Cognitive Radio. These tech-
nologies have enabled various features of the 5G network.
In [4], several new channel estimation models like hybrid
channel models are discussed for carrying out channel mea-
surements. These models will be adaptable to the different
scenarios of 5G networks. In [5], various trails that are being
carried out for enabling 5G scenarios are overviewed. The
author has concluded that researchers have mainly focused
on eMBB. Whereas, other KPIs like mMTC and uRLLC has
left untouched because the connection density for validating
mMTC is very high, which is very difficult to attain for trial
purposes.
Next-generation systems will enable various applications
that may require high QoS. Thus Power optimization will
be the primary requirement [6]. The use of relays and small
cells increases the efficiency of the system and supports green
communication. There are various key features of 5G NR
systems, which include Forward Compatibility, Ultra-Lean
Design, and flexible spectrum [7]. Forward compatibility
allows the network to support future applications that are
not yet discovered. The ultra-lean design incorporates the
reduction of ‘always on’ signals so that the performance of
the system can be enhanced, and the power utilization can
be reduced. The flexibility of the spectrum helps in enabling
numerous applications of 5G network in different scenarios.
In [8], the author has discussed the deployment sce-
narios of 5G system with NR waveforms, access tech-
niques and frame structure. New Radio will operate both as
Standalone (SA)NR andNon-Standalone (NSA)NR. The SA
NR network will make use of a Next-Generation Core (NGC)
network, and it will require new infrastructure for its deploy-
ment. Whereas the NSA NR network will use the LTE- EPC
as the core network and will utilize the already installed
infrastructure for carrying out its operations. NR networks
will employNOMAasmultiple access technique, andOFDM
based new waveforms that have additional functionalities.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2YJTVBzCxTmhv2KFe7G8QVzDQD0m0_TUp5HzaeeTBMmbAbj6cZ08tgQCfOXAwTjI6Pb3h2c5NlYqXIZapWiRhMqk4cZyJp0kL93d7twvtikFVw7tmTu71p4EY2Nf8GHcesE_L5=w308-h758-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3LjLPNrNt2szqf1mE4YyKLnQ-hGJ0HTyxzSbrDeJoKuoRoCyxJi2i9J2AQ-pwlNgJiF1ZiKj4IuRwAiewOCI5sBmoZrnjDLUNJYevu1PuBveYxnj8tH2fPLnw66Mc82iedXdyDKw=w188-h32-v0?authuser=0)

OFDM is associated with a high Peak to Average Power Ratio
(PAPR) and Out of Band Emission (OOBE), which deterio-
rates the expected spectral efficiency of the system. Several
techniques like Filtering, windowing, and precoding are used
in 5G NR for reducing these issues. 5G NR will enable
various new applications with the deployment of several new
technologies. The existence of 5G network with the existing
network and next-generation wireless network in real-time
scenarios is one of the critical challenges that needed to be
considered.
NRwill operate in the mmWave band, and for the enhance-
ment of gains, beamforming will be an eminent technology.
Beamforming is essential for increasing the link budget in the
environment of mmWave communication [9].
It manages the transmission of data in highly mobile sce-
narios. In [10], a multi-beam operation based on the process
of initial access is used for getting system information, per-
forming synchronization, and providing random access in the
NR system. The author has also highlighted the handover
procedures for Inter-cell mobility. It is suggested that the
handover will be based on the measurements of the down-
link channel which also compensates the requirement of
always-on signals in NR.
In [11], conventional Beam management and Interference
coordination algorithms are modified into a deep neural
network based method. It is concluded that a deep neu-
ral network requires fewer calculations and thus reduces
computational complexity with comparable sum-rate con-
cerning the conventional method. In [12], the author has
discussed that with the evolution in modulation scheme,
a modified receiver must be used that can be reliable for
handling denser constellations. Computational complexity is
reduced by employing the receivers that can directly work
on digitalized observations and can consider error variance.
5G systems will rely on mmWaves, but the beyond 5G/6G
network will operate on Terahertz (THz) frequencies. For
the deployment of mmWaves, new Channel estimation mod-
els are required for carrying out communication. In [13],
the channel gain coefficients are calculated by using least
square estimations in mmWave MIMO systems. The author
focuses on achieving better performance as compared to the
conventional Bayesian compressive sensing. As compared
to the present literature, the contribution of this paper is
summarized as:
The paper provides a detailed overview of 5G NR, its
features, and use cases. Along with this, various issues
related to the implementation of 5G NR are also sum-
marized deeply.
We have proposed an architecture that connects 5G
Systems with beyond 5G/6G network. The architecture
compares the earlier foundations of 5G with the 5G NR
standardization and lays out several ways to migrate
towards the 6G network.
The paper demonstrates the issues related to the adap-
tation of higher modulation schemes and inter-RAT
handover synchronization.
We provide the AI-based slicing architecture for 6G
network that can enable numerous applications.
The paper is organized as: Section III provides an overview
of the 5G NR as the first standard of the 5G network. Various
features of 5G NR and its use cases are discussed as the
subsection. Section IV discusses the network architecture
that connects the 5G network with the next-generation wire-
less networks. During the migration of the network from
5G to 6G, various challenges and issues are required to
be solved. In section V, these challenges are illustrated in
detail. Section VI comprises of recent work on 6G network.
In Section VII, virtualized network slicing based 6G architec-
ture is proposed with its enabling services and applications.
Section VIII covers several backhaul challenges and future
scope of 6G network. In section IX, the paper is concluded.
Figure 1, shows the structure of the paper. A list of used abbre-
viations and various ongoing projects on 6G technologies is
shown in the Appendix.
**III. 5G NEW RADIO**
Based on the Release 15 by 3GPP, the first version of 5G
networks is comprised of the 5G Core (5GC) and 5G NR as
the air interface, which will be deployed throughout the world
over the wide range of frequency bands from less than 6GHz
(0.45GHz-6 GHz) to mmWave (24.2-52.6 GHz) [3], [7]. For
implementing the full version of 5G NR, the deployment
of entirely new hardware is essential with the reusability of
present infrastructure. NR architecture will have both NSA
and SA modes of deployment. NSA will be dependent on
the already existing networks and utilize the functionalities
of present infrastructure. These types of deployment ensures
the smooth rollout of new technologies. On the other hand,
SA architectures will be solely dependent on the Next Gener-
ation Core (NGC) or 5th Generation Core (5GC), which will
operate fully on 5G specifications.
5G NR is expected to attain all the targets that are required
to be fulfilled, as demonstrated in Table 1. For these ful-
filments, various features are integrated into NR systems,
which include flexibility of spectrum, flexible numerology,
ultra-lean designing and forward compatibility [8]. These
features will not only enable enhanced data rates but also
ensures the massive connectivity of UE and machines with
reliable communication and low latency. 5G NR uses OFDM
waveform for data transmission as in LTE with flexible
spectrum and numerology that were not the features of LTE
systems. The flexibility of the physical layer ensures the
implementation of NR over the broad applications. Initial
access procedures in NR are much similar to that of LTE
with the difference that the transmission of the reference
signal is specific to the user only, not to the whole cell.
It will be transmitted only when the user has some data for
transmissions. This kind of user-specific transmissions leads
to efficient network architectures and designs.
5G NR will implement both FDD for low-frequency
bands and TDD for high-frequency bands. It also supports
dynamic TDD for allocating dynamic slots according to
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0zrIA5ZMdJicMabDCWr5TYfxes1QNtiLbL-oJXaevhihIGDb-ISiNhjNWG4bpu1WCsJz5Cc-HTQC4ZaVB0ly0Tknk5B8AIT0PbsaEAjfWQYpJpnmhQvEWhGEtlA110elSkhK7G=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv05p7cfa-BIg7PUx3VD1cWLk6BUynXsnk7qDDJEHJvLSLJo4XfFx2L_GtLHG8nsTM53r8Smd45TSJ_PUVstAIveXIaYKh9nG9YI7yhafoDg1OEp0y5N59drGr_xfHBFmwnHvGS6NQ=w283-h129-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3w-CJBsjjOVXsRgPbdVBi536OgzSY_VhJbzONwoaVad39IN1Cd8HHer5N3Wmb7M5Z4eA3YnjsUiIpKV73VjAYhn_Ku8cBwrFjMRYHWGeUwwtgLiBfUaGDts__nBP_RHSIePM7C7w=w283-h199-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3qYSnROfFpN815c9vAFGO4NktAJ4GbX1lv3A6alfufymtgE4HzJl6z5aknzavvbdOTnkAxfGadqhFzhkU6rFlKJMcCu0NHLtKqfOiQI6ivf35w-OV-mstMUZ1AL07eG4KFfZxA=w250-h91-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2u8_AYBg5tTVmIPsTK8SNJSR1yWJ93DcB3CmNq2CgByahUz3EHw4KKc0a3IgxHvwpN-MbSlExs4DrXi4mLo3oRbjovIdGToUECbdp9Cd9fZqXqv3vrKHsebWmnNPV6a_vMZlbAnQ=w248-h142-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3DS2usZOnqSp3Uy5fQ1jRptwSmBstmZvb56IhVkQfnFhsjiFvoUKic2PieJw7HOM5DdY_zCfn-gGbL-_7tHqBkrHMsS7jwzMEdW3pnkWxF6wZAn_Gp3l-IUJdjYCKXIagbzuHZ=w152-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3iPJqyrxHuWZ9OEDGCcYH2r7okQkhaPiHdysGWvc5BOvyfG8WaUUujz-fPsshUR0FlelqUnPP_vy4KTJE09iXNkzpfu5LO7GvZtbQ13EFL43WWgygAU4_eXcUnUmO0vyawlDIXEQ=w146-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3bxa3V25zCheEcHmG9c4JsYogmBw1HrGiY_064T1M7S8qe3cUUotNAYqTKsaO6lWBZXMlo-fLwnw_BffutnglsYc1b7xpmFTUxViL9BujQU1kuRNygL9H_dUAWMRYz2zzH6_tIog=w317-h37-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2kyuPuv2KNF2Sk3bjuffczsa8k8v4yQIiJXGFnewrtw2Xapit7dOnkENKiIDb7U9k9tyOq1etzuigXVMTAKKG021Iyi1CGXonHU6vRM5uD4JOmcSfwKsIbCad5Uj-RrGakzEuwtg=w325-h39-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2nKtRUaA1STPlazP0ejIt69_tfqFZuri3rvOe6LifGu5cduurGSeaVgPaoLB_vi7fZ6hYgDxkJzQN7-Kh1TFK7ZsUwqQQWGC1Wkyxy1NoPNr4AdTf3NZtMvHXb1VmpXOdpzDgYGA=w327-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv09fZp2Pjm4HHtzrSYTxvCsMPG8nB3zZMStqRkQSosYR3oa0vCSH-a-qbUd3bdSHKu4yQQ4xax4-by_Tw_sTJ49cI9L90O4N5G3zUwqdC_iKpcaOWvfa7mcR-j_BpEWVh6K-fxD=w319-h206-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv17QosajunM1TJSL1VKkCG9UvEmImbEQR8s-RRSeTwYbeF3Wojq_X99cv_Y8q8Jv_vn2hLxqj-odn587ndE_ypqPzNN7BLRS0t_TmiNXybrJ5yyEQFoqYThRdgk3lraUSrW8Zb4hw=w327-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3sNcqWbVKE5xwNvj2OL63fbcDO3wwY96KWBvvLu2KV2BdFazASAvqwd56Kvzl73yvf0msI4gUT3h5U_almUX4MTETissCqoq5jSnLosVec_uW9JnqgRIwgc6oRhfyLjJ0MeqL-jw=w317-h192-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2WqjPqT81nBjPdAKd6eNgxvWkZsJqgV0sYiLFOCNVRWx_HZQjDol2UUPWzGrvvbHnjqQXqy3_PCumFSq_wWhjFIkxvhZsF868JYLOvLUmmihXZSF3J8f48LXsrmQ7dHe33AauSzw=w325-h37-v0?authuser=0)

**FIGURE 1.**Structure of the paper.
the data traffic. For providing high data rate transmissions,
coding of data in 5G NR is based on LDPC in place of
turbo coding and polar coding in place of TBCC, used in
traditional networks. Interworking is another feature of NR
systems that supports the existence of different RATs together
so that mobility and the flexibility of NR architecture can
be maintained. The technique of Enhanced Carrier Aggre-
gation (CA) has been introduced for enabling Dual Connec-
tivity (DC) by combining the carriers of LTE and 5G NR
systems that will result in the enhancement of data rates and
throughput [7], [8].
3GPP, in its various releases, defines 5G as the new evo-
lution to the next generation networks. In the early drop of
release 15 in 2017, it provides some initial specifications for
the implementation of 5G NR and focuses on NSA deploy-
ment, where the core network is LTE-EPC. The main drop
of release 15 in 2018, introduces about SA deployments that
are not dependent on LTE and solely operate on NGC or
5GC as its core network. The late release 15 comprises the
modified architecture of 5G NR with various functionalities
that include backward compatibility and Dual Connectivity
(DC).
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3uvETJTaUkonD8-VdUtpyUW28y157cSUhNI8l5NZ3nz01NCVmiOlv85gtk4xtJLjiHmPKVXT6xvnUPG0PepgKltiNbezs8OJ8H2CjMxhTsl0_g7zweexzzGStxClzzGY9AKfrgLw=w707-h674-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0Nb7w6eyvJL0XuK9lGbfy85LK0V0_-6Iq7328mJllMyHvpS1hUn1RnlraaHW0IecrLWhml57nq7UqTkC06S6_-rDTId4lH2RpLjlLIYM6m9_H6zRxgoeEeX7NKKd53bJFvaRfX=w188-h32-v0?authuser=0)

**TABLE 2.**Frequency bands with supporting subcarrier spacing and bandwidth [7], [18].
Release 15 of 3GPP is generally referred to as phase 1 of
the 5G NR system, which involves various standard func-
tionalities of LTE and 5G. It discusses various scenarios for
the deployment of 5G systems (including both NSA and SA
scenarios). Several technical specifications of 5G NR includ-
ing numerology, waveform, synchronization procedures, and
modulation, are also defined. Further, in new Releases, these
features are modified to support various applications and use
cases [3]. 3GPP in Release 16 includes the extensions of 5G,
which comprises Vehicle to Everything (V2X) connectivity,
Industrial IoT (IIoT), improved uRLLC for Time Specific
Communication (TSC) and various unlicensed spectrum for
operating 5G NR.
Release 16 basically focuses on the evolution of the vertical
industry. Various commercial applications based on Mission
critical services are addressed, that can revolutionize the
area for security and safety. Release 16 is referred to as
phase 2 of 5G NR and expected to be finalized in June 2020.
In short, release 16 concludes the extended usage of 5G
NR and improvement in the performance and capacity of
the network [14]. Work on Release 17 is still under study
and it is expected to be delivered in 2021. In release 17,
as per the 3GPP reports, various features like Non-Terrestrial
Networking (NTN), Extended Reality (XR), edge computing
in 5G core, network slicing, network automation, enhanced
V2X services, RAN slicing etc. will be covered [15], [16].
Various 3GPP releases are described briefly in Table 3.
A. FEATURES OF 5G NR
5G NR will be quite superior to the existing network in terms
of the services and applications that are being enabled. These
networks will provide support to the excessive user demand
for high-speed data rates, higher mobility, lower latency, and
higher reliability. For ensuring these demands, the 5G NR
architecture is made to be flexible so that numerous applica-
tions can be enabled. In 5G, various new features are added
as compared to the previous generations. These features are
overviewed as:
1) FLEXIBLE SPECTRUM
The flexibility of 5G NR is due to its design for flexible spec-
trum and flexible numerology. The flexibility of the spectrum
**TABLE 3.**Various 3GPP releases of 5G NR.
includes the usage of different frequency bands for different
types of communication so that several functionalities and
features of the system can be enabled. 5G NR generally
focuses on using higher frequency bands (i.e., the mmWave
bands). It will operate on very wide transmission bandwidth
for enabling the high data rate services and providing high
traffic capacity. 5G NR system design is made to be flexible
so that the three different use cases (eMBB, MMTC and
uRLLC) can be supported in different deployment scenarios.
This flexible design of NR is based on its flexible physical
layer design. 5G NR will use OFDM as the core modulation
scheme. In LTE/LTE-A systems, OFDM is used with a sub-
carrier spacing of 15 kHz, but NR will operate on different
subcarrier spacing ranging from 15 kHz to 240 kHz. 5G NR
will operate in two frequency bands named FR1 and FR2.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3yidKbfy-IQoPGUHaoEJir7Jo0-7xjQyiWKa2rd878hp8sXdOLRXhBbR7YC3fqrPK9xI9taNVapWWIxS4eMLYQBNxSilhqvgJxfZvYBnqCAA7ABXjQP1OYJ2jp7jDBtWfOhyTYfA=w664-h172-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0XcfjVtyWE-deLyvgs2VcTLhkci6DYHRuoU3jhOUMeNT4HVeEswUIndouAVqYbHzCRmvjOqSfShZQ8ALtbFznnpXTCtX7cBSrImwWtXTO3qs58IPrcsGU6iXsXA5b7G7sWjd7G=w322-h378-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3oUfUXkB2KainW76fMu3Q1leVRSNQtvV2-QA_tgJayes_uHRTaKo9SFeKP_YoCz8D857yT_HJ8zY1lAgcfepV3oVFjoYtrjx466cvWjHfoEWmRYCv3klyOUM-VoJs_vo94K5UyqQ=w188-h32-v0?authuser=0)

**TABLE 4.**Subcarrier spacing with corresponding sub frame and symbol duration.
FR1 includes frequency band from 0.45 GHz to 6 GHz and
FR2 includes frequency band from 24 GHz to 52.6 GHz [17].
For addressing the requirements and usage scenarios,
the spectrum is divided into three different frequency layers,
as in Table 2. The first layer is below 2GHz that basically pro-
vide broad and deep indoor coverage. The second layer is for
coverage and capacity and it ranges from 2 to 6 GHz. The first
two layers are included in the FR1 frequency band (3GPP,
Release 15). Furthermore, the third layer is for frequencies
above 6 GHz and generally used for sustaining applications
and cases that require extremely high data rates. This layer
is included in the FR2 frequency band (3GPP, Release 15).
The frequencies of the second layer are capable of enabling
most of the use cases of 5G NR. Frequencies within the
range of 3.3GHz to 4.2GHz and 4.4GHz to 5GHz are best
for providing extensive coverage and maximum capacity for
efficient fulfillment of all the KPIs [18]. It is recommended
to allocate almost 100 MHz bandwidth from this frequency
range to each network of 5G NR. Below 2GHz bands are
beneficial for mMTC and uRLLC applications. Above 6GHz
bands ensure high data rates and capacity and thus enables
eMBB use case of 5G NR. Flexible Spectrum will help the
NR systems in the following ways: X It provides much lower power and lower bandwidth
options.
X It enhances the channel capacity.
X It ensures effective bandwidth utilization.
2) FLEXIBLE NUMEROLOGY
5G NR supports scalable numerology by extending the spac-
ing between the subcarriers of the OFDM waveform. The
spacing ranges from 15 kHz to 240 kHz depending upon
the service requirement, deployment scenario, and carrier
frequency. Table 2 stated various frequency ranges and sup-
ported subcarrier spacing (SCS). The Below 2GHz frequency
band supports the SCS of 15 kHz. For above 2 GHz and
below 6GHz, the SCS will be 15/30/60 kHz depending upon
the service. The Above 6 GHz frequency band will use the
SCS of 60/120/240/480 kHz. Corresponding to each SCS,
OFDMsymbol duration, Cyclic Prefix (CP) duration, and slot
duration will vary as shown in Table 4.
The SCS in 5G NR is scaled by multiplying the factor 2n
to 15 kHz. The 15 kHz is the SCS used in the LTE system,
and n will be any integer whether positive, negative or zero.
In 5G systems, n e[0, 1, 2, 3, 4, 5]. Thus the available
spacing will be 15kHz, 30kHz, 60 kHz, 120kHz, 240 kHz
and 480 kHz ( for example, 15 × 20 = 15 kHz with n = 0
and 15 × 21 = 30 kHz for n = 1). This spacing leads to the
formation of mini-slots which provides an additional feature
to the NR functionalities. The availability of mini-slots will
result in the successful transmission of a very small packet.
Mini-slots are the smallest Resource Blocks (RBs) that can
be allocated to the user. It carries a control signal with it and
used for enabling the low latency communication [8].
The frame structure of 5G NR is highly flexible and sup-
ports both FDD and TDD. In the time domain, the basic time
unit Tb of NR is given by [17]:
Tb = 1
*1fs*×*Nf*(1)
Here*1fs*is subcarrier spacing which is scalable as the factor
of 15× 2n kHz,*Nf*is the FFT size of 5G NR, which is always
assumed to be 4096. Each frame of 5G NR will last for frame
duration of Tfd sec, which is calculated by using equation (1),
such that:
Tfd =*1fs*×*Nf*
100 ×*Tb*= 10ms
The frame is then divided into 10 subframes of duration Tsb
sec given as under:
Tsb =*1fs*×*Nf*
1000 ×*Tb*= 1ms
Thus each frame of 10ms duration is divided into 10 sub-
frames of 1ms duration. 5 subframes together combine to
form two equal size half frames. These subframes are self-
contained, which means the information in one slot can be
decoded without dependency on any other slot. Each sub-
frame is then divided into a flexible number of slots based
on*Tsb 2n*. For n = 0, the slot duration will be 1ms, and the
number of the slot will also be 1 and for n = 1, the slot
duration will be 0.5 ms and the number of slots will be 2.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2JdSubZ2a2exWSBB4lMs6rVBNXorsS91rrttIaTlmHZfxvX8_wegILiCZf33rIfL8hEheHPApAS9EdkHhYb7tHTEk6dsJdM6XIx-tvmXvY2gd9rsrEDM4UCzBp_zE4cZ_qYu5-=w609-h191-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0R44u_2F15oTTU7PjZNIDK8SQKI72iMA_3Sd6Pdk9P18-82Nx5nu6su5fWxMx2iY6m6LOgraRvNuTI0yYHtAfxpI3BzMM8ZCh4PEe1qCBeUOgO4Cd-Rz4HA4MIbh61sUzkcsmY=w188-h32-v0?authuser=0)

**FIGURE 2.**Structure of frame in 5G NR.
Each slot consists of 14 OFDM symbols with different sub-
carrier spacing and different CP lengths given in Table 4.
Figure 2 shows the frame structure of 5G NR with subframe
and slot durations. In the frequency domain, 12 subcarriers
are combined to form 1 resource block. 5G NR will support
flexible spacing of 15 × 2nkHz between these subcarriers,
depending on the frequency range as shown in Table 2. The
Flexibility of NR design will help in:
X Providing minislots for enabling lower latency commu-
nication.
X Large subcarrier spacing for reducing the inter-carrier
interferences.
X Support narrowband IoT with better power efficiency.
3) ULTRA-LEAN DESIGN
In the mobile communication system, some signals are
termed as the ‘always on’ signals. These signals include
synchronization signals, Broadcast signals, and the reference
signal. These signals are transmitted in the cellular network
after a regular interval of time, even if the user has no data for
transmission. Due to the increase in the density of users, these
signals may have some unacceptable effects on the perfor-
mance of the system, as it can limit the achievable data rates
and reduces the efficiency of the system by increasing the
interferences. Thus the next generation networks are aiming
at reducing these types of transmissions so that interferences
can be minimized and the performance of the system can be
enhanced [7]. Ultra-lean design of NR system will help in:
X Reducing the expenses for the operation of the network.
X Increases the energy efficiency of the system.
X Minimize the interferences in the high traffic load
conditions.
X Enhances forward compatibility.
In ultra-lean design, four primary reference signals like Phase
Tracking Reference Signals (PTRS), Channel State Refer-
ence Signals (CSI-RS), Sounding Reference Signals (SRS),
and Demodulation Reference Signals (DMRS) will be trans-
mitted only when it is required. The receivers use DMRS dur-
ing channel estimations for performing demodulation. These
signals can be beamformed towards the specified user only
at the time of its requirement, both in UL and DL chan-
nels. DMRS is transmitted with the synchronization signals.
PTRS is used for tracking the phases of the local oscillator
and provides compensation at the receiver terminal so that
any error in the phase noise of the signal can be removed.
PTRS is used for the transmissions over high frequencies,
generally mmWave. PTRS is also specific for the user and
can be scheduled over the confined resources. These signals
are present over both the uplink and downlink channel. SRS
provides the scheduling and sounding of the UE. It is trans-
mitted as part of the last 6 symbols in a slot. In 5G NR
systems, these signals are made user-specific as compared
to LTE. CSI-RS are used for performing beam measure-
ments during the mobility of the user. Various parameters
like Reference Signal Received Power (RSRP), SNR, etc.
are estimated by using CSI-RS signals. In 5G NR, the con-
figuration of the CSI-RS signal is highly flexible and occu-
pies any slot in the OFDM symbol. These signals can be
transmitted periodically or aperiodically depending upon the
requirement.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2JV1y4QQDgJjF7u__zTKl1SWmDCsQ2WCPpypCz8pqoiI0ZV1hp0Otds64WG0r4WzFE4PDT6X1cc7YaHCOExO9pDBq4fG_5rhPV4vJUVyo9Doi65SMEaijRYdCNFgdvkPtYFmnHnQ=w652-h357-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1ICgysz024gycInZufVGk7dw7VeHL6gMlZXshOAOTepjJfkfC-5HkLBh-gWG3YFj5Z7mPrVru8nDdivNWA9Qk-a6aROiL3N2BjA_f2ISo4BLAkLP620xXJhjWi-j0ocmUiWEQhbQ=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2MeOLYfPbCzSg2Uf07Xv3VAKMsiJHBERwEa6f7yr88jQi76VynqUxeSuvA2Au684RJ_sTRA34oBN7Rg44S8OkZF_kFFhyYyeTQiIOdWN7ElpCzfCJ6PHyVGOqaNRGKobCkFqACsw=w460-h378-v0?authuser=0)

4) FORWARD COMPATIBILITY
5G NR is expected to be evolved even beyond 2020, and
forward compatibility implies the feature that will allow 5G
NR to support various use cases that are not yet defined [19].
There are two design aspects of forward compatibility. First is
keeping some frequency and time resources blanked and uti-
lizing them flexibly for supporting those characteristics and
requirements that are still unknown. Second is the decoding
of data in a particular slot or beam is performed without any
dependency on other slots or beam. Forward compatibility
can be ensured by minimizing the always-on signals. It is
necessary for future evolution. Various features of 5GNR that
enables forward compatibility are as under: X Blank subcarriers in the 5G NR framework.
X Self-contained structure of subframes.
X Scalable numerology and transmissions.
X Dynamic allocation of uplink/downlink resources based
on the traffic conditions. Forward compatibility ensures the system compatibility
with the future systems or versions, likewise backward
compatibility, which means that the system can process the
information even from its previous versions. These types of
systems are not resistant to any modification or any upgra-
dation in the hardware or software. These upgradations are
generally related to programming, protocols, signals, and
interfaces. For example, the future version of some software
may not be able to process the data from its previous version
if its designing protocols are not backward compatible. Sim-
ilarly, if the present version of some software is not able to
process the information from its modified version then the
software is not considered to be forward compatible.
The above-stated key features of 5G NR, imparts flexibil-
ity, extendibility, and novelty to the network. These added
features help in enabling countless applications. Flexible
numerology leads to the formation of minislots that will help
in ensuring low latency communication. The ultra-lean design
promotes green communication and reduces the excessive
utilization of bandwidth. Forward compatibility provides a
platform for those technologies that are not yet discovered.
B. USE CASES OF 5G NEW RADIO
5GNew radio specifies three primary use cases that are speci-
fied as theNext GenerationKey Performance Indicator (KPI).
The three KPIs are eMBB, uRLLC, and mMTC has been
shown in Figure 3. 5G NR will make use of the diverse spec-
trumwithmassive deployment and unparalleled services. The
eMBB services will drive the requirement of high capacity,
high data rates, and better coverage. The uRLLC will ensure
prodigious reliability with very low latency. The service of
mMTC will provide a platform that can handle a huge num-
ber of devices simultaneously. Various use cases with their
features and enabling services are described as under:
1) ENHANCED MOBILE BROADBAND (EMBB)
It is one of the primary use cases of 5G NR. The eMBB is an
extension of the existing services provided by LTE systems.
**FIGURE 3.**Three Use cases of 5G new radio (5G NR).
In future, the demand formobile data traffic and video content
will increase significantly. Presently, 4G has been supporting
the video resolution of less than 720pHDwith 50msmobility
interruption time. Whereas 5G NR systems are expected to
support 1080p, 2K, 4K, 8K full HD video resolution with
less than 1ms mobile interruption time. In [20], it is stated
that in 5GNR, some applications require eMBB services with
hard latency requirements of 1ms and 99.999% reliability.
These kinds of requirements may lead to the problems of
scheduling due to the coexistence of eMBB and uRLLC that
can be optimized by using a null space-based preemptive
scheduler.
In [21] the problem of coexistence is removed by slic-
ing the available resources on the basis of the demand of
the users. A risk-sensitive based approach is used for the
distribution of resources on the basis of the sensitivity of
demand. The eMBB services will ensure faster data rates for
better user experience and aim towards providing the required
QoS that we are currently enjoying from fixed broadband
internet services. The eMBB service will enable enhanced
broadband access in highly dense areas like stadiums, offices,
conference centers, and special venues. In moving vehicles or
high-speed trains, eMBBwill provide the user with consistent
access everywhere at any time. Various services that are being
enabled with eMBB are AR, VR, MR, 360◦ video streaming,
immersive video conferencing, real-time virtual interactions,
and HD screen display. Various features that are being sup-
ported by the 5G eMBB use case are as:
The peak data rate of 20 Gb/s for DL and 10 Gb/s for
UL.
Area traffic capacity of 10Mbits/s/m2.
Increasing energy efficiency by 100 times.
Provide peak spectral efficiency of about 30 b/s/Hz for
DL and 15b/s/Hz for UL.
The user experienced a data rate of 100Mb/s for DL and
50 Mb/s for UL.
Supports high mobility of about 500 Kmph and
1000 Kmph.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2Yk0gzWkS6_NJWOMjbJ1wFe_W753UYTWC6yd1IUpb7zGgczRPaGFe82M0-ylIQ0zL2NbI-NQ9TOqa7b7v1UDhEumaZLxlsQhtc_rac9pkNVXLHSOB6Om3qPXz9aWe8o429AWojOg=w311-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1jjFR23B1TEX-8LBgRIrsbYHLmx3Q1CbjAiP_7OQdKSr1H6rIOxmQhtjJiQYGeKzztqbcFbvcBOgbUDQP68QoZN-BO9q4IXEAnL0_9Oz649bLOae4sHu7_2SL3zHJELr6kSZ3EOw=w188-h32-v0?authuser=0)

Less than 1 ms of mobile interruption time.
Mobile broadband will provide better and enhanced con-
nectivity, which does not only include smartphones but also
involves connected IoT devices. It helps in resolving several
issues related to the connection termination in highly mobile
scenarios and crowded locations.
2) MASSIVE MACHINE TYPE COMMUNICATION (MMTC)
Machine type communication deals with communication
between different machines without the intervention of
human beings. It is anticipated that the total aggregate of
connected devices will reach up to 50 billion in future. For
communication between these massive numbers of connected
devices, mMTC is presented as one of the primary use cases
of 5G NR. Various applications of mMTC will include health
monitoring, management of fleet and logistics, autonomous
driving, factory automation, smart metering, surveillance and
security. In mMTC, the data from the input device is auto-
matically interpreted by intelligent devices and based on
the input, the respective response is generated. The uplink
flow of the data packet is generally much more than the
downlink flow which includes only the query information.
The size of data packets is very small but the connectivity
of several devices increases the total traffic volume. Massive
IoT (mIoT) is also categorized in mMTC services, which
deals with the connection of numerous devices with the help
of the internet so that autonomous functions can be per-
formed. The 5G mMTC use case will support the following
features:
High connection density of 1M devices/Km2.
Wider coverage.
Low-cost IoT
High Mobility of 10Km/h for indoor, 30Km/h for dense
urban and 500Km/h for rural.
Existing cellular networks are designed based on the tech-
niques that can handle only Human to Human Communica-
tion (H2H). These techniques are not sufficient for providing
Machine to Machine Communication (M2M). When the con-
nection between the two machines is established, it always
require reliability and security. There are various applications
of mMTC, and each application will demand different QoS
and QoE. In H2H communication, Radio Resource Man-
agement (RRM) procedures improves the spectral efficiency
and energy efficiency, but it is not enough in M2M com-
munication. In [22], various RRM techniques for different
applications of mMTC are surveyed and various challenges
regarding the implementation of mMTC are also reviewed.
The mMTC, however, can become the leading cause of
network congestion when numerous devices try to access
the network simultaneously. The massive deployment of
devices may lead to the increased latency and packet loss
during severe congestion problem in the network. These
problems are not desired for the efficient working of 5G
networks. In [23], an algorithm is proposed for controlling
congestion in a distributed network of mMTC by which the
available resources are allocated to the user within the spec-
ified contention period. The algorithm is helpful in scaling
the resources so that they can be utilized effectively with low
energy consumption, low overhead, and less delay. It pro-
vides better access in case of congestion than the traditional
Random access procedure.
In [24], mmWave based NOMA technique is proposed
for mMTC so that the drawback of the massive connectivity
of devices and high delay can be eliminated. During the
implementation of mmWave based NOMA for mMTC, it is
assumed that multiple devices will share the same allocated
resources provided by the base station. The devices that are
sharing the resources are acting as pairs depending on the
distance, either between the devices themselves or between
the device and the base station. These type of scenarios thus
results in improved outage probability and reduced overhead
as compared to mmWave based OMA techniques.
3) ULTRA RELIABLE AND LOW LATENCY COMMUNICATION
(URLLC)
The uRLLC is one of the most critical use cases of 5G
NR, which provides novelty to the whole infrastructure of
the next-generation system. It enhances the quality of the
network and makes it potentially sufficient for supporting
several applications. It enables the expansion of traditional
boundaries of already existing machines and enhances its
functionalities. In 4G, the network is associated with lower
reliability and higher latency, due to which these network
does not support various advanced applications. In 5G NR,
the service of uRLLC ensures the lower latency and higher
reliability of the system, which is typically less than 1ms per
packet with 99.999% of reliability.
The uRLLC services can be enabled in two forms: 1) By
replacing already existing wired link and 2) by native uRLLC
applications [25]. In the case of link replacement, the already
present links are replaced with a new uRLLC enabled link
so that the quality of communication can be enhanced. For
example the devices of industry 4.0, which deals with the
replacement of traditional wired links by the uRLLC enabled
wireless connections, like in cooperative robots. Whereas,
the native uRLLC connections are not the replaced connec-
tions. They are fully designed for uRLLC applications. For
example V2V communication. Various requirements that will
be focused to be fulfilled by the 5G uRLLC use case are as
under:
User plane latency up to 1ms for uRLLC.
Control plane latency up to 10-20ms.
Reliability of 99.999% success probability.
Mobility interruption time less than 1ms.
Latency and reliability plays a very crucial role in real-time
applications and mission-critical services. Several applica-
tions of uRLLC include intelligent transportation, industrial
automation and remote surgery [26]. Intelligent transporta-
tion generally refers to the management and synchro-
nization of traffic. It generally involves drone delivery,
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1F4BaPa7GdfoGNC-IfF23zujOs8bDPMoETERzGIUJIkOn7yJBvF5AsEXEWn4zgFRb4noNy5Sb57qfZA5aRdxY5ZM8ScRkSjgf9Bh9-dmHQVpUoqDqyW5PuWYUdI5-nOVJC5S7QYQ=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2JF2TwSm99bVqaeRTQCmTod8QakgQlh905d4FlqfEc54tLTVjasJ52QbebGonfSbqIFha8BKxeuZJIgKcCYu_HvogWS93LK6q7fmOp7PauDIMaqajvUt9veWJ9wYBxzoRVM4v0wA=w170-h44-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3EjkCjnyDjMOXopspAoC0zp1gmAQHVBPoz88mIo7aWNVHdx2CyXEs26PYPUVBMGJNBhR1p7Ra_Gv1uhpQgLIn8habIYdl9ErNLnV9dNF9rHNcKeca6VQNAEy0yfSd0s4HBgY-j=w143-h45-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv34uIV_R7lEfdkjOeXGvDh7cA-sFTi_SjmW9-94sikP3SOdcLUAzEz2zS7z-otYvmNZydXIdBTMQjoLNS-MOq02YQzKQMnI-rgrHQ4k0w-bNqTHMG5nTljaHJEErfLqJo3-2dJTaQ=w166-h95-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1gUuVszLr7FqGbOcwWuLRQxJckpWvfi_kYrjVrqYNadqXAWp1vUBQpyPA2jRJsX1LrJqzWZcsnMl8MeDTpYQzqsoYyPs6KiUbf2vwfrX0U0OgSw6eic63eZ9w4XxxcriA4any46Q=w166-h45-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1pvGUqDSS9iCSHxq5MaXKpjOBL4063qHheVazBP3rXiNDIX2nnWuMWPaPjmhAhYbMECahWdnc7tGFi2Ij1X9OBY4vGt41L0gqcmedbJVmzWbOagaHdkYAFubr7025CX4fLxGrwJA=w119-h166-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3G7MeO5yO68xozY2Zj4SNYKIo6wjAmmr40Hfpa2Rtx2HygS0pU2gQP6rh_1Eq7GCHVWd6OKEosXKdyWDD6d2SDaOr08YuYdqrsrGhgm1menMNnIoZ1HMBcNV26YyONfVJkUWe0wQ=w116-h163-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0Smu4_pI6pTA_UBXR8CDZCPtAgyf_Bf3oVs700CdDdbaV9GsZ8yEmpXN1OokbGuasSibIPZuFBYjo2j3XdDxY42qVOj_yw3zYrfElqbmWd8eyh0EjOS6hs2NsTFppDcg_yQLwxHw=w122-h166-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0IKMRDLayel71iu7YmMQ_pstH5Bh3Td0a3x1Rn9rFUUci5qU-pTAl12lnWClCuNPIAswnaHDbLMxotRxhLMLd-VlOvTBwjm5D1t4lqLyEQ-KkDXDzhnaXqOn67_SpVVsx17VVD=w118-h163-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1-WR5A4YDdlZA7plZvAr06hPL9M7SLpOWEdXwPiAEhGWDZKP9acGGc-egWeMyH9hnSDlZtjWHuGnWHkQXhVjiXl5T5RLwO4uZKNKbQGUii1UJE-qjsiAZWMhdljHePULrFsijz=w147-h206-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1oVuNZQgqXayro1_n-6uixmfStoB7w9TuKu5CU4hatJEDocfBgMYYcjDGfgrRSCa4CsO4G7XyAV1MVtqpcJAvjZyl3CK-Hay18S1q1pXNrzDHr_66hKcMvnIPFeMRI46018cfY=w144-h203-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3JayQNg67m-J_egHerLkCnTaqH-tobnhvCfFOhHD3UdsFX3PkZFM1CvU1650hzkin0p-8ynavvpn78RscU5rIj_UsVlwmiumuYkEZ-6xtWHvLiMwsapxrVBHZAdO_LzgHZ_h61ww=w147-h95-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0Ry-Sx-POHVrMJSemvQpA_b_zcqJKk1BsNGJvtCu0utrA4F-d7OHPNCDbO3xhYXVJIcqaKenXQL6ObbMUg2REjWHfjCpBhymX-bjVR7AJ3MZyybvHIP5AKqAN2wgsVIEYKc2riJg=w147-h47-v0?authuser=0)

autonomous car, remote driving and vehicle to everything
communication. The importance of uRLLC in the area
of intelligent transportation is self-explanatory. Industrial
automation defines the controlling and monitoring of indus-
trial processes with the help of robots. It includes indus-
trial IoT, remote manufacturing and training. Similarly,
Remote surgery involves the diagnosis or surgery of patients
from distant places with the help of robots. In such
applications, any latency or delay can cost the life of a
person.
In 5G NR, the strict latency requirement and ultra-
reliability are quite challenging to attain simultaneously.
In [25], technologies like multi-connectivity and massive
MIMO are proposed for accomplishing the targets of uRLLC.
The author has focused on the application of machine learn-
ing techniques for getting the prior knowledge of the envi-
ronment, which plays a vital role in achieving the required
reliability. In [27], a prediction based resource optimization
technique is used for maximizing the supporting uRLLC
services. The future states of the devices are predicted in order
to achieve reliability. The coexistence of uRLLC services
with other use cases is also a critical issue. In [20], a null
space-based preemptive scheduler is proposed for immedi-
ate scheduling of uRLLC without influencing the overall
capacity of the system. The scheduler forcefully transmits
the uRLLC traffic with the eMBB transmission and reduces
the queuing delay, which is one of the major obstacles for
ensuring low latency.
In 5G NR, the flexible frame structure leads to the for-
mation of minislots. These minislots are helpful for small
packet transmissions. These slots are self-contained which
means they are not dependent on each other. The novel frame
structure of 5G NR is responsible for the immediate schedul-
ing of uRLLC transmissions [8]. For supporting uRLLC in a
TDD system, a channel aware sparse transmission technique
is proposed in [28] by which grant signals are transformed
into the sparse vector. Further, the adaptation of LDPC cod-
ing ensures the high reliability of the communication link.
In [29], the generalized LDPC codes are used for uRLLC
transmission that outperforms the conventional techniques.
The service of uRLLC is not limited to the 5G network only.
It is also extended to beyond 5G networks, with more strict
latency and reliability requirements.
At last, the three use cases eMBB, mMTC, and uRLLC
impart novelty to the 5G NR architecture and differentiate
it from previous wireless generations both qualitatively and
quantitatively. In this section, all the three use cases and their
potential deployment are overviewed, and it is discussed that
future networks will provide a vast set of services and features
that are summarized in Figure 4. The novel features of 5G
network will enable numerous services and applications that
were dormant. 5G NR bands and its flexible utilization helps
in its extensive deployment in almost every region. Thus 5G
networks will ensure extensive connectivity and coverage
with high capabilities.
**FIGURE 4.**Various services and features provided by three use cases of 5G NR.
**IV. NETWORK ARCHITECTURE FOR MIGRATION**
**TOWARDS BEYOND 5G/6G NETWORK**
The general 5G network architecture comprises of vari-
ous essential technologies like D2D, NOMA, UDN, SCA,
MIMO, massive MIMO, and Cognitive Radio (CR) [1].
These technologies will focus on fulfilling all the require-
ments of 5G that are regarded as the minimum 2020 require-
ments. UDN is helpful in handling the ultra-high density
of users and increases the capacity of the network. SCA
network increases the coverage and offloads the data traffic.
MIMO is helpful in increasing the diversity gain so that the
maximum number of users can be handled. Massive MIMO
is an extension of traditional MIMO systems and is helpful
in enabling massive connectivity in the network. Cognitive
Radio is another useful technology that is helpful in utiliz-
ing the available bands in the spectrum by varying various
parameters for concurrent communication.
According to the 3GPP release 15, 5G New Radio is
the first standard air interface for the 5G network. 5G NR
architecture involves the deployment of the three use cases
eMBB, mMTC, and uRLLC, with the help of technologies
demonstrated in 5G architecture. 3GPP has specified two fre-
quency bands in 5G NR. These two frequency bands are sub
6 GHz (FR1) and above 24GHz (FR2) [17]. The FR2 band
comprises the millimeter-wave band, which uses very high
frequencies for enhancing data rates. There are various added
features of 5G NR overviewed in section III. The flexible
spectrum and scalable numerology ensures wide coverage
and enhanced data rates. The High frequencies are generally
associated with high propagation losses, due to which the
mmWave implementation is limited to small areas. The limi-
tation of mmWave can be removed by increasing the antenna
gain through beamforming. Beamforming is a technique of
focusing the maximum power of signal towards the direction
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0vvD3INaLvKABeMVVWmyaGR4mo77ie_m9K96RMYSQo9xUbXEgjAfoy85cUS7vRVtW1E4Yq4-RljYb7NZr4ZXcKChHjqBPgT-12gCM0BD0nxtrwTa6LklUInhAmnNTxSjl5WJedCg=w335-h276-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv29-cS0u0OwHmF17e2qkoNEMEBpIAZ_M_gQ5sL3x5yCoKLvLhr4GHnk1ll1hlAncqjOtQfAkkZaVQdi5LHsD43BYcVdEFHSR5HJkIxwTIJnPBqUlA3rWAtVEUKk_Z2Ao4SqpNaQ=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2g0DdH9S_VpqAQNQNcJr06WQ0b1Q2EtJAEoShSF-SsNOv7SxounJASSH9se3vOYb5LBuigFRQCIZ0iKd097R057CfRQ0PGu3ECF8ZRGgSmzxCPLpyU660Cuav0X6yUmyeTHXuhbw=w299-h392-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0MaB7kvkLUodwQlCXUVL7Ge6CDVBo7jL4SCDbMqkwGS1gPellmzD2z0o3dY_0AdFso59U_erx56wiyK6aRDv08xxKE9d5lYq8XHpjv5Wff-ZgvOSLBL-pMN4HMb8fPh1DBHpeg7g=w600-h158-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv30mgyFTfbcDuJNOTwTRw0ATPfnid_C6Neknt-YeuSU-AHg_TRudjJ9xjfau3oLqoM1ee6f_8iajOOKyXGkMbBN-VAIKI_8_HxLUU57egYVQ_5VjKlcII42uyePRktNDdV-vRTC=w121-h158-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1DrIPR9NBe4I95rDDrzOmIuxvS80gB8t-mP9vflaKaZZC3dAOtJYin5T1V9EaJF7g0MTMrE8qbLbMr86pY16VjEoetjWg8NpHvxKxJu3RGURtTIVgwyg9E1NeqC7GKHSFR7DdmPQ=w360-h53-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv11OfxgqpI_swMONSsY8WsUotwEONkBhIxUCa92Zi_dwoabFK7FGdHLoKS_tJt78NcH5zQqJktQoCzTjwCYhj4Tczj7SAMdh3b7vDLv890yG99mYi02DMmAojAHMUTNMo1gSwJysA=w121-h106-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv07xYICRS5ZDW39kCi_pLjWEnwE-VvfK5u0Ao9kXwvhaqhf8-OEIFj-wrET-S2g1tixV2Xf8hvEbFTBi3N_LISt_V4-g2aihiKa35VLBCMKWiYgENB0XgwFx9q-G1RskWK_ToCCDQ=w300-h106-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3IByIWrPACTi7NFLkTCK1PkuRfogB482n7YPWV0zmj5MJSZRJdek1RUi3W9Yxm-3t-WU0CH-F3aCxAqHPQBCEOyoHZ8R4hk5ViDNgMa5NQMnLUPFWr7R_JZveMMiEjM073xqxNpA=w61-h53-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0hBQRdQWq9n9C7sH-I_qVf-4UvBpWnPQpuYUC-N0O17mC4fRt1lJIcQxkeM53nYx-mn3g6DwXmHK0xy9kGqyfV2wxabscUBOwdPdPe4ffyQvhTOoq8GvM2KAVf2CCvOa3XDysslw=w138-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0XsFrR_ohIj3nzMZ_tgmuF6_ck_3eFAR4XBDtL3rTT24jCte14OSYy6-VLOYYpu4zs1hmDd4lQJFZkkQ3futcBye--G-TlQ5r9DBuiAB2gtM9grC8OJldAvh47C4RBXLlJZuJOGw=w55-h90-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3NqY1FX61J0zs8AAUrjsyuw2il0Yn8JgZcLzHG7ucLfeo6S71wO25vBXA4Qi2RDMYqUeDz2zYP9jYlFFI18QQghWnxPXKzCHmxOSQNpcmFDqpk4pTvzf1uUB9UVTDffasbonyn=w194-h125-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1n6auj4Nkx9AEtekjTAzcvAqiJh-INiiMTaggjdWLXSyiNe68GJYe1aW9oXUgSYWs03UNyxXYR2dA5x7tl8JHJFg3Q3Jv4LuXMC6R1WVc5iHFk7cbmg5F1TKNfimhJw-IK5ptbJQ=w147-h80-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2_fyNJ5ncKqFABlYe7uBy84AUSdCvYimS_6u7ZQrb4KZbpPuwrqk512-DfQKzPmdKNQSDztHbfbGVpBAqOUXTtkQyE2PcShkvSuNmBFA-YZUzjlbN-iKqCHAec-_ajRseaTLmS=w33-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3tcGX-2wBRTh3_eoOVEMPXlYKfJOMT7Q3XkN8eq4HbWwWCZ0gyhgkxWF3y0h3KUbcOGtkTpzxE-XpF6inWsCif06GhLwxS2fV0R-RiLdCBSilMf6psJM27x5k9IGkgzLTLADOfxg=w33-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3td-Pvz1WYk6h5q0BRgEG7BFOtM3gNtbux19VNKdFXm77so6E3DWJjIUmjjcuDoK_ZNuCBI3HQhWMLoLs_-qzejM_-UzJEJ95HwEwUTv3qZdMoOIk2Ua-pK6zj1VGZc-bQPEfeFg=w89-h70-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Y85Qq-JGGuJQN_8ZNBADCi15OtOaLaAAZrStdetbqxBivtHlNr0uYnYJoqFDhh6oL3YpjuBnF62Ky25OdtgSEpCq6dRH1JEYVh0_zFj12XSnSRFpzaVhkGJJIznLGqP-1M10hVQ=w148-h70-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2htHoIvXCdlV3KiGjDgBC8l0DDe9rv2kUpH8A-mPgOhfyXi12ddlu2dqf2wa70D7E1knsjNs7Ym-ZOne41hLWYKkORmmHOMX60X0apDX6jKvpkzwlzC9k9nL3C7kmiVzH56Jkp=w58-h44-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1b300qK53aG_9VNEj-RYaE53Uh69Wk8jJe6S88NyF1lVQ8lnnBfSFDDtzzDdKBP0ANHZTPrWjHb_QELBRjKRDlk9vr0SgYe4dk1bZFxjvpc7C1z8ug66rX3fOOhUVM7FPclkqjRQ=w88-h66-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv21R_ZQgJTmsPcioaQHbVeu6GEwQIZ2renbioSvOtbgzqmrL6sO54MRYYrfzLgGEl5z2JA_0uAPvWFTeIAtLpahLaJpVj17_3Vl0eyjYXIZmVJFsdLmPulKQfXTrrUO0FjYiiLM9Q=w59-h39-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0u4kynfEkIPpg3nPo7IkryzD-ilswDxx4k4y5VsPef5v8Fy2zzu3NWB06DuMHRMS1Ffw_g2h9GTq_DEpKgF3wGaaWVTTTECciKSwMnFAmPSZPcfklC0GdIUN4iZcDS1dv2fmsm9A=w246-h185-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0-oBd86Y8OrQbcWVgXHbT7B43Y3IkKTTcdZsmA8L3DzzHp-emO1K2X_kkVpHIAXUll7DI1RfV03xvNh_fNL9Kva06NoARTAa7TOUNfPnpvNTF9Cy7zGaE8Rc6mzDoM3WpMKfwM=w69-h147-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2mY6r4o3SDK1JUdj9qHA3bHud0pB_To2-SkurD0jhgKUpDB-FnO9qvMrE_jUI-O7WTzboQwK4u-9px1HGcaLHwBGhFnE2GW4yM6Igf3bQLB9Sr9y4nquHRlDvyG-g73g-O5Ne9SQ=w101-h100-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1-CWRYEyzaCRCYJnF6JH3kXuYtvvpzR4xKtEymFCNL2O_yk8zQ0AMncKD87KSElz3OnELG1ptcJEa4rhH-YGGjO-zgPL8R0hKkaObPArr0WMsAvbhNJv_vtazPkQXRYnoI3hagOw=w78-h52-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0rKYtLJrV7yHeLreTLao1VWBjgTgg8pB33H5Ugq5NNKmzLmdh8Er4EfP9W99itgFyUI4bOl6See3Ay4GGsx-S8iP7kqLHrfo6tNyroIy298U_lfuPags2OjnKhFBLc3LTYFG8Y5g=w33-h37-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0jIGxQQZRgqyyzyjiFNirID1BTLIew88aVvFSSgb8zfo8s0N9aMnbm90_gIs01fsUYvvH3NfzyLlZs5jcqjaIr5H8Pfu35d9x2aIw42hKde7jxu53mOlNQhiW0gGXtFiM3XR81KA=w34-h36-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2JDow43l4OA5LS5LHh_O7fpzxv2s7g47qRdDEOaP661qFRtR1FCOlJVdQN9lTu6asbr_0oEuw9QEgyWuuWWED3kAcE4n6DNJzOsiDnFf-ClvsgQO0KerGIKpckIZKbT0JmIXclFw=w104-h111-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1G2ZBWkaZcQRyPy8f-pNziMFZFU4MtgGkyJy0tHROmCiipkRQVG0sSJIZ2EWlyTzrTMTU6bDE4rBVKWbTuU3jKz3y4IN73I3KCzb7EBENfvP32EqTG41HUri7MNvrOlT6442BjJQ=w98-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3UwSYOpwTQR360MJomWXiw14J1HtnyG3CJHxAocAnHHx4he4BK9LHfRunn0EEWKKCWYwj0YXv0wm3im18a9HK-OlVemztL3lih9sxautE2f0eZUzc5hwZpWGQ5Q42Egf6vAoJxpQ=w92-h45-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3x1lgJTQ4TGj__g9yj75Y6GMr2r9Hfqgal_Lt9FcdYhMrGAz_GkhAUWRdkmzVfnx_CXSEcDdrw8SfDcpZaZNycM9fXwIip8Z034mU8fMbUpzsDGrCgZxEsV6VPEyIxRlqDQ0GYog=w74-h62-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3zPBOqm1OgttAMQZhd95gk4kYSbJygtjJt_HZ-872-dy7FfRTc2_9_QwQr6LbpAlz2yh3WAsDd8To_VdDEjrreb28C-96jGg7GbpYpav6gepBWJw_Ur_iA6KnmB63zY-TD-dbmng=w48-h58-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2QwDonhKLHPjAf1KzM1eSZDaMttE9RqdD6r-Ia_bJErd4GyZoMQWNB5Ul7kDyImpR-Qriqa0ItaYBFDMcL69cLineKKMMa9hnCfQ1cpp3aP2UIhRxc6mWNAzxVI0jjnfkDm8jHKQ=w91-h40-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3yL5AZ-Hyx7cbash_yxpjNhqWfeq-Tssm6KI5chR4_p74G0Z9IQjEvSeLDcImKr5V48fhryUikRhLin4oP8IkByfKTIf64PbEkl5g88JbccWoNZGV9E1D3QenecN5aolAIVnUkLg=w83-h83-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv06zaieFwq7SzfEWuVDzTh9L_Qm2F5EKbcqg2T2yDO8rMQd6kcbFaeEyXvEki74XNknadzY3AyQ2mTAjWOKXsX4ITfVCZxFG33ZHDMWtazT3cgfHRCNLLT0RaHfFYd4YUu1zDISpA=w84-h39-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1ND8e8XaIjKl7y7_qyKpZAViZnCnoBoa7L_Ef1GOAlw4Jl6MrqjQR8-9w3mdeOgtw4l5nyzqwakhyJCnODDzVGopxjyFXV5VaL3lVEzaN1WR5VQ44FdQUZme_ST5cEZSfjPAVG3A=w199-h98-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0sWOXHsg5a1A16y1dHA0vk9oiu44tlhcYFzFd6a394RjF_f33DJitmYum2MLmbXxRNqlBkgcm9pcPu21GZlLE5CJP8Pyrbtt7OPf4cSNkHeXf24APRMtfS7M0FPqWPIlJKACtYWw=w54-h54-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2C0qQAyZg4ANn4ZI864lPinOKUOzmztSHFpnRjEI1MFdLyri_VD8sQpetvaOLOy6dbJP06xBDRfYaLXLFz1lwsyTUjHtRD2kYOkC3RZMmKdgafyMmkg4TyIYJly5BWzaCs1FPwjw=w53-h54-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv228YsiuTYr0UXHPNUb3ZATSz25WUuI0NISDYQpcExw7Nf7adecwtzFsmgARjijNCAXKL8VwraUxxCNWkVkp4cLAAb-uBOAX6WEXnifP7rOj7SpFsQueQ1H9JXYJVQ-K-bwlfm1SQ=w77-h64-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3ND0sFwA0OHUJm8ZZbY7dr1ZhZNzKZvPyyt3xvHsYec_WsENrqlo8j5an-ZlvS047fHaKz3-2TneOIPjpu2FYx1YwDl_ZZTJykExCOiHwCsgV1WwtlqCwNHL8rd_BqpADwohmrXg=w147-h68-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3SRaeijfGcVL9rbCTx4iYqJM459ySW3J2cVEoyTRPLFLNO-X2xlbSV20RdRWIszIP_9s8e93YudqvY-u2giPH7IV8fVkXbB_fQBMy_00aOqFzvDeBEgBhV24kT6z91-EDHShQbrw=w144-h65-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2SgezaWmqxcvr9K4gxYttDNw-sTdD4n0pMgwypHBvsbS8-fkguZKCQsHTVNGHcpc1Iw9YN6SQutMRVlq3qZpQJO5jL4qS54T508b9BEmVw1aOEpRHtk40Ni6PGoSN5pYwVVwEaLw=w125-h52-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3iMM6Qmjf-gMbVkU-Di2ONCzvWm8MLPRFUXDcY6YxVGhMW4-PRKqqtBw57g0L6w1HHDXCRUC8EOUQalR0zsBIuiGmH2k1Yu1aCqsMUFKR84aV3O9OgHzcULeWtqvgZaThA0yFGvQ=w34-h36-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3dKnmsBj1XSgVmshgY_uA8PTqSLKhD_CMn2vHqFte7raj0jPXP4U41BmMrGHvJnqalAVH1qu6-2Pp5LNeMRCs5IicQ-OM3JeUNA61Vm_dN1lME-LafXq56HKe87J28CedHeEN1dQ=w631-h286-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv14XhUeDhHiohhgrY4VK_gkyy9XP1GkPD-ZtwDemBGPvrPjtJD7Pq7447RJrFK-iC-kEQMeS863AK287qDW2PlU1XZV5gF3wKGGQ5zqYrzV8QThCtlJQ28NaxQK47IHobYvDre0Lg=w180-h75-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3nUgEa-p808AhC59mWRyFbVQd9vv53vhWqyhcSOpHY81nq_b5sOeb7vY6qTuQGNXdY_gx-Zghauh5ee0PIk8bQ1wL-3nwC8_TjMsUHwjcEDQKaAdiseuZvLaBt2k55jl4GCeWBCw=w183-h149-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0J0aaH5i1hcIcZNnv1xhiPCoP-KYxc9h3kA70SIj8fJKyu0MAOZpjGSypPTmve0BgYC89aTVgvzrQqMsvVc2GsjTmXnnJu_FRR0FQ3t8xsbiMs8KcBEkYUSZOKnIapl2K_wtcIpg=w141-h35-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0JLwTkmoBzubdP9YvEmu0MxR_48L-IDfke2OhLTgTx9jn4j6Q9Q81qsLny8o5VEBblPIVrGT8W56dHGcW26eqwUpao_16ZVrgZbvBxWYHhnPnssRFn13RSd56WVQNV2TTgsg1qmw=w158-h57-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2qRc9oaptbPMBD_ahPNef5_3CCRu2x7Lf6cUpn_pDgLrESS9MS9RtLrT8oqqPfAPWUBV6yuEMI-8sV8o6aIOLMMuNfh9vtt72m_TL2MMXBRK9b0O3geqodRQnrFtsKBmKNObJJ2g=w51-h35-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2sZCZ3nKLGsOx8kFlGEQAA_top0IM37hSNCPbPenc3_bg0ACXSZp57lWuvajjK-6C777BjEbv4zTjHCYfXEwIRgpEcjL32sRVcliAaJw01BXwipeHHAFxRmSB_wbUbsYHuZ0rGTw=w325-h140-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3o6VRAjl1PkfcL9aYimmNrgJUC_OfreV5Fo4RYF5WeQi9TFmBX_27-RPyq_yhJEBBhXGuotrWs95eK5RZsIAe68JIiMo-uJhTQqZmT8mii6OU8LQ1nmA2WcnZH6fo72K4q2fEX-g=w82-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2HmolObjPxkxFCYE1YBkMJ-3_YJjkwtbg_tG7FbsrmL-bI-daxwU0JNQKdY38DyCKjBL9JGA4JVjd4Vno12ZhiYufB3QEQIlks-zaIz98nc6aNquIPow7WN9TmQ0EGMZcX-xmpOQ=w100-h46-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2GiPro6iu2RPh10lgy_oak260-aLp0gzNoCGHQR1yzWb8SyWhsc52IjWvih3Z3wyoK_ZxY9RvkVxJ0hGFcnUkrlTF3Jrj8K5-ThJMH4m_-fVRTRWSb-kpauGwhJ38ROd6EBIoRCQ=w34-h36-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0bXqH6isZ5tS6Muuq-J4Yz0il-5_nJyRaEWbj9xN8tV_dPYz7HAuYhHqfcOnHClpD4VSOz6qAkoSTgKO3pr2bp5_GqZoWvyulm7cp5B6FfFtDDw6KYd5e-JMqFaW3fXGnsgZAOMw=w63-h55-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2irLJC-iVGveY58dqkprLyM1-b0z1z3PtxNZ69DU1rDZNGl413oOXr0CnwkjMvWhXGstIAbvcw37ymFtqc0pU7iA0HRdNMXliwgzaniaK9P6BNJLWD3UAMv6TTmTrKfPx-RK-2sQ=w49-h36-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv15Nohhk7JlH8KUuzxpimJG7tqNuPa8aQo3syapdBNIs5ViY_kDYYIdUHO4J6QKEk2U6awDtCLScgVpO5SL9F_823r4VlP1DDt1IoaYZCxLV4kpUD0NjdlcZ6LFUY_F6pWgku_uxA=w39-h37-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1ZbYThfP6ImIVX91RTa9AGWIWW20pnkQOOZhlYxn8GJJeYvJ2x9WfzvGjsLDs6jeYGv6dHaqu8v8AFKYBie6Aw_Aj3ShRZGu6QaknPr9vHNNhry-9i6DcKAGN39SdNYLoHQQLiWA=w96-h40-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1uTOyUrp9pXGFxGuUAGuuUJ_-4psUnavF3_vwoSCf3pkOt_QWJO9jw_8YcKbwFrkVYyBGB08CAiybAA8FUul15Ou3CXZ9ZDvDtCSH3s_5ykrQN9N4mu7fHWlc1b_wbi4wrBUUx=w77-h40-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Y1gyBSyUUaJ6kn87DZtLbZ3Kca9p1xESXLy9m4qO9c-MHSelz8OgjOiuQ6NFDs7aTqyFgI9ikd-hj-MEyh3Wa8AN8v04f77CvLwdd5ACMM8C8-k5mAajOTgnY01BfqjpsZODobg=w484-h83-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3YoWOzWAr9mVS3wCloWO98R8FmWeaTXE_HcaXSR1EnTg5ar27uImP7NDjQVpdFu1UukzW3kgcptl87FbsXZPD4flaq929n1-rKjl9vAkmydvlv9uyG8X75wFzR758dGImFZBmZrA=w73-h46-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2XLl45JW0yJ3ERvL9FIcYuieAPlBlW-cNUl-0rbvvBT8FLkdtd3QlscKQEXP0NOkEJxlkuKdIPlmOxHkvNhEviZA8xWh5T_7FGKYmFY1H2T_aGTZ2DTbSLztliADKd8STBrWvS6g=w46-h49-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv25CGo7rJzaDeRN0W2Sz_inbOHnOqUItwAIKCmSQWfzMEWDREU25CCKdMTXxSilCyutIHPcmGuC3_oWcFcwCNt0t5LvkXK4TwSxj56asYvMXxTQ0KKmtPC2pGM06zTAhMdfCyqM=w75-h47-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1QFg19ANG2VGYZNkHI5X_wY3TZnD5f_n68MmY1dxncCDnXmsnAcFlTBSsVkvWFc8k-0DzmH0PuamDN2dO9firDGJUrcGTgZXYTvGrODalDDoyy8Lip5pvYfDwr9TWLvGvfo75s9A=w75-h47-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv05p0kh80jmDjmdrWQXy09O-uj3uCPmrS2VNSq-7H0czOsLDK3pWY2q5bv_galnAEIb9zn3KcS4wI5-2kL_LRlx9vYT57suXz669_t2kEQWmuExlJKMWEcwD8hNpFJYyDR400gG=w92-h50-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3UhSv6-m4uJmI4AlrD1GvNUeb7tFKlwMqbUe4LFqffcQuJy4p-spvQSq5_og6knwKn0Gj6cjHIvJH04MhuCPPCdRdmIsmMHMt_fcvp7HDDviAeC59FvJHciK1tnQFTVnXi8L29tg=w91-h51-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3NyRD5XUbdDCLGDdx952XuPWWl5jD9Cwytskjs1AWH7L5QO6dmtlwe7fT4eDkXhMEugAIX4XnupNV1FwDT44-L0jWR5yabZ9N-2T2owilQAxEaq8ERW8cdmXXq0IdIvr91jnexWw=w63-h33-v0?authuser=0)

**FIGURE 5.**A proposed architecture for next-generation wireless communication.
of the user. Various other techniques of beamforming like
beam merging (two beams merge for maximizing SNR)
and beam broadening (for increasing the coverage) help in
extending the concept of beamforming in 5G. Various appli-
cations enabled by 5G are e-health, fleet and logistics man-
agement, smart city, remote surgery, industrial IoT, vehicle
to everything, drone delivery, high user mobility, ultra-high
definition video and, 360◦ video streaming. 5G networks
have focused on the massive connectivity of digital devices.
The architecture in Figure 5 presents a bridge from the
5th Generation network towards beyond 5G/6G networks.
The architecture also defines the applications and services
that will be offered by the 6G network. The 5G networks
previously rely on sub 6GHz bands, but with the requirement
of high data rate, the mmWaves are introduced. It is expected
that the 6G network will operate on terahertz frequency for
enabling the data rates up to terabits/sec [30]. These networks
will use Optical Wireless Communication (OWC) for data
transmission. In OWC, visible light bands are considered to
be the most promising band. The communication enabled by
these light bands are termed as Visible Light Communication
(VLC). Visible light frequencies are advantageous in provid-
ing a high data rate (terabits/s) and promote green communi-
cation. Future networks will focus on low power consumption
and extended battery life by deploying the techniques that
are energy efficient. Adaptive allocation of resources will be
helpful in reducing the power consumption level in the 6G
network.
In [31], Artificial Intelligence (AI), Super IoT and ultra-
broadband services are studied as three main aspects of 6G.
These networks will deployMachine learning and deep learn-
ing based algorithms and techniques for enabling automation.
The intelligent cloud-based services will make the network
an intelligent and smart network. In later Section VII of this
paper, the virtualized network slicing based 6G architecture
is proposed, and various services with enabling applications
are also discussed. In the proposed architecture, the 6G net-
work is divided in three different layers. These layers are
Intelligent Cloud slicing layer, RAN slicing layer and Appli-
cation Slicing layer. The layered architecture of 6G network
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3t9YdCdm9VertzKGOnmi7npXmPsExrPMQP1YBWqbi91fCPLcD-iJbEgoiQWO9mWyoZBbLIOk5J2PjpDLMVu8kvexZgAXBhoXWKSZIodAzxVCeQmyLO0Eb5u3KhZhCJNlIvaVhBMQ=w188-h32-v0?authuser=0)

will provide a platform for enabling numerous services that
require different network functionalities. 6G will enable tac-
tile based services that will revolutionize the existing wireless
network. The integration of touch technology will direct the
wireless network towards a new destination. Tactile internet
is the evolution of the IoT network, which include human to
machine and machine to machine communication. It enables
the real-time control of IoT devices. The tactile supported
network will enable haptic communication, which includes
the human senses [32].
The proposed architecture shows the transaction of 5G to
the 6G network. It forms a bridge between the two different
generations of the network. Although the migration is chal-
lenging, it is expected that the 5G technologies will form the
basis for new technologies of the 6G network.
**TABLE 5.**Various challenges for the deployment of 5G NR.
**V. RESEARCH CHALLENGES**
5G networks are in the early phase of its deployment and
now, everyone is talking about the development of the 6G
network. These networks are expected to enable real-time
interaction over the wireless system. The migration of the
5G network towards 6G is however, tricky. Various research
challenges are needed to be mitigated for the easy ascend.
These challenges are summarized in Table 5.
Many researchers have already emphasized some of the
stated challenges. Numerous techniques are used for min-
imizing the losses due to higher frequencies. In [33],
novel hybrid beamforming is used for multiple users in the
mmWave MIMO system. The proposed algorithm is robust
and has low computation complexity. Presently, the mmWave
band is being used for enabling high data rates in 5G systems.
These bands are associated with many propagation losses.
These losses results in the reduction of gain at the receiver
end which can be maximized by using beamforming. 6G net-
works will deploy frequencies beyond 100GHz (generally
terahertz bands) for their operation. In [30], the scattering
behavior of THz frequencies is studied, and novel antenna
technology like the cone of silence is used to improve the
performance of the system. The author has introduced the
theory of directive scattering for measuring the scattering
parameters at 140GHz, and the effect of increasing frequency
and surface roughness on the scattering behavior of radiations
is also studied.
There are three main use cases of 5G NR, as already
discussed in section III of this paper. The coexistence of
these use cases altogether within the same RAN, can limit
the services of one another. In [34], the non-orthogonal based
resource sharing scheme is used for supporting the heteroge-
neous services offered by eMBB, mMTC and uRLLC. The
author has presented a slicing based model for two services
in two different scenarios. The first scenario includes eMBB
and uRLLC, and the second will include eMBB and mMTC.
In the case of eMBB and uRLLC scenario, the uRLLC
requests will be decoded first and then eMBB. The slicing
of the network is the best solution for the effective deploy-
ment of these use cases. In [35], the RAN slicing based
offline-reinforcement technique is used for the flexible allo-
cation of resources according to the user’s requirement so that
the available spectrum can be effectively utilized.
Likewise, several techniques are proposed by different
researchers to mitigate the challenges for the deployment
of 5G NR systems. However, some of the challenges like
signal distortion due to higher modulation schemes and
Inter-RAT handover synchronization are not yet addressed by
any of the researchers. Thus these challenges are adequately
discussed in this paper. For smooth ascend of 5G to 6G
network, these challenges are required to be resolved that are
stated as under:
A. SIGNAL DISTORTION DUE TO THE ADAPTION OF
HIGHER MODULATION SCHEMES
The technique of immersing the information-carrying data
on the radio frequency carrier wave is called Modulation.
The characteristics of the carrier are varied according to the
data that has to be transmitted. Nowadays, data transmis-
sions are generally digital transmissions over the wireless
channel. Since with the growing demand of users and lim-
ited availability of spectrum, the type of modulation that
is being employed, has become critical. Higher modulation
schemes are being implemented for increasing the bandwidth
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv091jHmAJZ9lbdfeawKdqp5Sykn4Y0zDcTbZRwEWZsPurHsQ1vpQ7KfK6GXTA29oLRfbts5DtRBLxR37SsW9A24JZjFQ3YZoWm5XnPNJ-EV-JL_ebENP-PQfZWV5I_LpWTOK48i=w334-h495-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2IRpgJGnwDvhrWXM_K17s-_wTeke4oVmOvEyrKjsQB8VKB3ON0lgB_IWtAzvCuJBiMhgqnCrqe-u-LIDyGdTDzqdJsLb5BN3jffIM99gtcNoiRjAJ79kR4T1e67lSU8NhXOKICWg=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv14g6_nCxIlcW3RGrCAK4qaDQCIKIRN8Zv50uXivVBjq2Md92B_t0kicKEgTtNmSoTxR38pKqG1F3VFrcgZrFa_mBqvuIIfAVZJdgT2o2DF8i2PpzDLH8m_-cGUY5N-ahaTVffZCw=w256-h256-v0?authuser=0)

**FIGURE 6.**Error vector magnitude in 16 QAM.
efficiency of the system. The modulation schemes are also
getting evolved with the evolution of wireless networks from
1G to 5G. The higher modulations help in providing higher
data rates and better services.
Whenever the information-carrying signal travels through
the wireless communication channel, the message bits in the
form of symbols are mapped as the constellation points, and
any change in the position of these points leads to signal
degradation. These changes are due to phase noise, amplitude
nonlinearity, distortions, and IQ imbalance. If a signal is
supposed to be passed through the ideal system, then it would
have all the constellation points at the ideal locations. How-
ever, if there are some degradation or imperfections in the
system or channel, then these constellation points will also get
deviated from their ideal location. These deviations in con-
stellation points can be the source of the signal degradation.
Formeasuring these types of signal degradation, Error Vec-
tor Magnitude (EVM) is being used. EVM is defined as the
vector that specifies the difference between the ideal position
and the measured position of the constellation points [36].
The Error vector connects the I/Q reference signal vector with
the I/Q measured signal vector, as shown in Figure 6. The
determination of EVM is an essential factor for specifying
the performance of the digital Modulation system. It is the
ratio of the RMS power of the error vector to the RMS power
of the reference signal constellation, which can be expressed
as:
%EVM =
√
*Pe*
*Pref*. × 100% (2)
EVM(dB) = 10 log10
(
*Pe*
*Pref*.
)
(3)
Fourth Generation wireless systems such as LTE and
LTE-Advance has been using QPSK, 16QAM, and 64QAM
for themodulation of OFDMsymbols. In Release 12 of 3GPP,
implementation of 256 QAM has been discussed [37], and
recently in release 15 of 3GPP, 1024 QAM is introduced [3].
5G systems will operate on millimeter-wave frequencies and
will use the higher modulation schemes such as 512 QAM,
1024 QAM, 2048 QAM, and 4096 QAM. These modulation
schemes require tighter EVM, which is quite challenging to
attain, for efficient working of a device.
Table 6 shows the required EVM for the modulation
scheme of up to 256 QAM. From the Table, it is concluded
that as the modulation is getting higher, the required EVM is
falling down. For 256QAM, the required EVM is 3.5%which
is very small for a device to handle. In 5G systems, the mod-
ulation schemes higher than 256 QAM will be used. Thus
the EVM requirement will become even more condensed and
poses various critical issues for the proper working of devices
at denser modulations.
**TABLE 6.**EVM requirements with the modulation scheme [36].
There are numerous techniques that were put forward
for estimating the signal distortion in the system. Several
algorithms and receiver designs are proposed for eliminating
these errors. Some of the techniques for the estimation and
elimination of signal distortions are given in Table 7.
Let I or Q,1, Ior Q,2, I or Q,3, —– Ior Q,n be the RMS
voltages of the in-phase and quadrature components of
the Ideal symbol point of the ideal constellation diagram
and ′ IorQ,1,
′ IorQ,2,
′ I or Q,3, —— ′
Ior Q,n be the RMS
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv26is5or7X8ICjmTQ4f37NtziRF-ttSOjexZkKF6D7_BrWrJWBJalm15loMVMG_88UijcOrS9nKcCXNV-oVArnztYAidfkoZFS7rAx0ile_z_58110Yg_tB5jbRiMi-YFDqpGdY=w583-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv16OFwC3lhwnQ6YoS5-IcYd3hs_y1ZgJp097x19hILY5IwixpdoEVGNxRvke1e1wTXI2t6xY0fixpn9loPxJAJ6OYHUjtqAOPvZJG5jy21MipIzLVqhA_STbawcUdzMetF2w60qkQ=w315-h144-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3a_c3ojsMyG9Et-z-2TEEVLK5cDuNkZiYcl_Hc5uNquEQsnx_tSddLcfzdGHmnYiv946Y77SxdNUZ2QeVo74TJFeGIyd-VgFthWUvoxzqi2UbQUyzhslhXVE-1GAL1S9IkYXvA9Q=w188-h32-v0?authuser=0)

**TABLE 7.**Various techniques for the estimation and elimination of signal distortions.
voltages of the in-phase and quadrature components of
the measured symbol point in the measured constella-
tion diagram. Error Vector is the difference between ideal
symbol voltages and measured symbol voltages that is
( IorQ,1-′ IorQ,1), ( I or Q,2-
′ IorQ,2), ( IorQ,3-
′ I or Q,3) —
( IorQ, n-′ I or Q, n). Let N be the total number of unique
symbols in the constellation that is N= 4 for QPSK or N= 16
for 16QAM. Then the Error vector magnitude [38] is given by
EVMRMS =
√
√
√
√
1*N*
*∑N n=1*| ′
*IorQ,n*−*I or Q,n|2*
1*N*
*∑N n=1*|*n|2*
(4)
n is the total voltage of ideal constellation points. EVM
defines as the ratio of error to the total signal power.
Whereas SNR is defined as the ratio of signal power to noise
power (η0). Thus EVM and SNR bear an inverse relationship,
which is given in equation 5.
Here the noise power is additive white Gaussian noise.
SNR is one of the essential metrics for determining the per-
formance of the system. Thus, the EVM can be inferred in
terms of SNR (ϒ) as below [43]:
EVM ≈ √
1
ϒ ≈ √
η0
*εs*(5)
Another performance metric like BER is generally cal-
culated as the number of erroneous bits that are received,
as compared to the transmitted bits. BER is directly related
to the noise. So, the increase in signal distortion increases the
BER [44]. It is calculated as the bit error probability, which is
expressed as:
B = 1 −
(
1 − 2(
√*M*− 1)
√*Mlog2M*
*Q*
[
√
*3ϑblog2M*
*M*− 1
])2
(6)
B = 1 −
(
1 − 2(
√*M*− 1)
√*Mlog2M*
*Q*
[
√
*3ϑs*
*M*− 1
])2
(7)
where*ϑs*=*ϑblog2M*and Q[z] = ∫∞*z*
1 2π*e*
*−v2*2*dv*
Here*ϑb*is the SNR per bit given as*ϑb*=*εb*η0 , and εb
is the energy per bit.*ϑs*is the SNR per symbol given as
*ϑs*=*εs*η0 , and εs is the energy per symbol.For higher modu-
lation, the probability of symbol error ( s) will be higher and
it is defined as the number of erroneous symbols received.
Probability of symbol error is also known as Symbol Error
Rate (SER) which is given as under:
*s*= 1 −
(
1 − 2(
√*M*− 1) √*M*
*Q*
[
√
*3ϑs*
*M*− 1
])2
(8)
Both BER and SER are essential for the estimation of error in
the signals. In Table 8, various equations for the probability
of symbol error and bit error probability are derived for
different modulation order. For the given value of*ϑb*and*ϑs,*
the probability of symbol error and bit error probability can
be calculated.
Table 8 demonstrates that as the system is moving towards
highermodulation,*s*as well as B is also increasing. This can
be explained by considering various examples of calculating
*s*and B for different modulation orders. For example, let
*ϑb*= 15dB and*ϑs*=*log2M∗*10 15 10 then*s*and B for
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3mj5CtNCxvquJtiZDXDjWHkk0hObGM92eDQNqNl6sM0U28OC8_NObEGnHYv7_UCC-GaeOkQ_Xjnn7y6BfJKTl8jBFfgKBeABA8vqyhvALchnAKk-IEocRdV3DC7F1TGHGaJTrE=w702-h360-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0CD3YgA9cc4f0jbFISeurQikI8EmKUvLUpN7A65mhxHP36XhZBBzow--Xv3emhunKI1fMiYtk1uXqzKs7eyLc6s3RvTzAUypV-HcQaJ1biKFWDjcky2nT_WW2leeeVhlaEnauj3Q=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3H9D0hRg_zMNzrCImggvmvg84-vjB1ivhahV0JyhwdTwnk0PgFhHwS2AYOs8Y-se55TyofkkaStRMvdtvu8WXQb6VkIbvEnPqGxS40FosU5c_2XVUAJelH9cthwRN-n7oX7QlS=w462-h332-v0?authuser=0)

**TABLE 8.**Symbol and bit error probabilities with higher modulation order.
M = 64 is*s*= 7.54× 10−3 and B = 1.1× 10−3. For M = 2048 and keeping*ϑb*and*ϑs*same, the probabilities are given
as*s*= 0.97 and B = 0.15. This increase in error due to
higher modulation becomes the cause of signal degradation,
and hence several techniques are required for reducing these
degradations. One of the optimal solution is to maintain EVM
adaptively at higher modulations for carrying out high-speed
transmissions.
B. INTER-RAT HANDOVER SYNCHRONIZATION
The Synchronization procedure in 5G NR involves two
phases: the first phase is the phase of initial access which is
carried out by the idle user. This phase confirms the estab-
lishment of a link between gNB and UE. The second phase
is the phase of tracking mobile user once they are connected
to the network. This phase involves the adaption of the beam
with the changing channel conditions and the management
of handovers for avoiding radio link failure [9], [45]. The
initial access phase of the synchronization process follows
the operations of Beam Management (BM). BM involves the
establishment and maintenance of beam between the UE and
gNB. The established beam is responsible for the exchange of
information between them. The process of BM involves four
different beam operations briefed as under:
1) BEAM SWEEPING
During beam sweeping, a set of beams are steered over
the selected area after a regular interval. The steered
beams involve the transmission of Synchronization Signal
Blocks (SSBs) in the form of Synchronization Signal Burst
(SS Burst). Each SS Burst consist of a different number of
SSBs. Table 9 shows the number and the indexes of trans-
mitted SSBs, depending on the subcarrier spacing and carrier
frequency. Each SSB is transmitted with the periodicity of
Tssb = [5, 10, 20, 40, 80 or 160] ms in the form of a beam
towards the specified direction. The beam sweeping proce-
dure is shown in Figure 7.
**FIGURE 7.**Beam sweeping in 5G new radio.
2) BEAM MEASUREMENT
It involves the measurement of various parameters that are
required for estimating the quality of the received signal.
These measurements include the determination of SNR, Ref-
erence Signal Received Quality (RSRQ), Reference Signal
Received Power (RSRP), etc. These measurements are made
on the basis of reference signals that are received with the
SSBs. Measurement of beam parameters is essential for the
determination of best beam and tracking purposes.
3) BEAM DETERMINATION
During beam determination, based on the measurements
drawn from the beam measurement process, the best beam is
selected. The selection of the best beam is made on the basis
of a comparison between the calculated parameters of each
beam. The beam with high SNR, RSRQ or RSRP is chosen
as the optimal beam for subsequent transfer of data from the
user to gNB and vice versa. Once the determination of the
best beam is completed. The information about the chosen
beam is reported to the gNB through beam reporting.
4) BEAM REPORTING
When the user equipment finds the best beam through which
it can proceed with its transmissions and receptions. The next
step involve the reporting of its decision to the RAN as a piece
of information related to the quality of the beam. Based on the
information, the serving gNB will optimally align its beam in
an appropriate direction. After that, the gNB will Schedule
the RACH opportunities in that direction determined by the
user itself.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3_13oSOzPiTCXqMIuLltXme10C2ewenqvVVc4SSnqM9rNA89Y9ObyP_K122R4sspMQrJzLHaHOPMCYRafIJJoG8bsf-lT9cTdA1RFMzW8FtTGfMmwg_93jRQGgr6vqz0LOxvq9Iw=w330-h385-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv23FQ3HVWnDII-q7KvQzzSinh0h2rly9l7OSWcHUwH0RQzu588oz_wQZM08dvyDB2iou_EtxMppoENoEKeqky-cHH-EyDys5OP8YqmA-CFim2CCORzMJ1mkQASAKYP-Y3xAv_I28Q=w313-h195-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3s0rdbY6pxL8hQ-VgZstsVsXDsaKGrbrZThSxJtum8mcPtTXykbdBDrk-XABis32nmyb_fSHKBLmIRj141A4shvK-genjw6ZrARmDlXlwsWIwX0eYNGapjbQrSST6FMwWcX9RHkA=w188-h32-v0?authuser=0)

**TABLE 9.**Maximum number of candidate SSBs and its indexes with respect to SCS.
On the basis of these four operations, the process of syn-
chronization can be summarized as: during beam sweeping
operation, the gNB transmits multiple SSBs in the form of
SS burst. Within the SS burst, these SSBs are transmitted
periodically with the interval of TSSb = {5, 10,20,40,80,
or 160}ms. Each SSB in the SS burst is transmitted as a beam,
with an already defined direction and interval [17], [45].
The SSBs carries various Synchronization signals (SS sig-
nals) with it. These SS signals are PSS, SSS, PBCH and
DMRS. The DMRS signals are transmitted along with PBCH
and generally used for measuring beam parameters. One SS
block spreads over four OFDM symbols in the time domain
and 20 Resource Blocks (RBs) in the frequency domain as
shown in Figure 8. PSS and SSS use 127 subcarriers and
are transmitted as 1st and 3rd OFDM symbol respectively.
Here 20 subcarriers, 10 on each side of the SSS signal is
left vacant. PBCH is transmitted as 2nd and 4th symbol over
240 subcarriers and as 3rd symbol over 96 subcarriers, 48 on
each side of SSS. During initial access, these synchronization
signals are essential for correct estimation of Frequency and
Time Offsets (FTO).
In 5G NR, there are a total of 1008 cell IDs which are
organized in 336 groups. These 336 groups have 336 different
cell group IDs. Each group consists of three sectors, which
are identified by the cell sector ID. UE will evaluate the
cell ID as NC−ID = 3 NC−Gr+ NC−Sec. Here NC−ID is the
cell ID, NC−Gr is the cell group ID which is determined with
the help of SSS such that NC−Gre{0, 1, 2 . . . 355}. NC−Sec
is the cell sector ID, which is detected with the help of PSS
such that NC−Sec e{0, 1, 2}. During initial access, the user
starts the procedure of cell search by using the SSBs received
during beam sweeping operation. With the help of these
SSBs, the user will be able to estimate the correct FTO and
decode the physical cell ID by determining the cell group ID
and cell sector ID with the help of PSS and SSS respectively.
After the successful detection of cell ID, the user firstly
detects the index of candidate SSB (shown in Table 9) in the
SS burst. These indexes are estimated by decoding the respec-
tive PBCH andDMRS associated with that SSB. The UE then
**FIGURE 8.**Synchronization signal block (SSB).
carries some blind trails for decoding the Master Information
Block (MIB). The MIB enables the UE to successfully deter-
mine the sample timing. During the decoding of MIB, the UE
also estimates the System Frame Number (SFN).
The decoded DMRS is helpful in performing beam mea-
surements. It provides a piece of information that helps
in estimating the RSRP and RSRQ measurements. Based
on these measurements, an optimal beam is selected dur-
ing beam determination operation. After the estimation of
best beam, the information about the chosen beam is sent
to the RAN with the help of RACH resources transmitted
by gNB with PDSCH. The PDSCH also includes System
Information Block (SIB) which is decoded with the help of
MIB and provides information about the serving gNB. User
equipment makes use of these RACH resources to transmit
RACH preamble and after that, the gNB responds with Ran-
dom Access Response (RAR) message. This step completes
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1NRt752NCOm5X7pr0LBlo3kM18_eQktHq8t0Cd1W5HSNxCwyUwKyCBLGzTMFVYpNCsmveA4bVRqo_TTQLfGthVgzw1aLfvgLF_OIJj_4eADF4biwu2IRrud_dZaf7i4rhaCZw3mw=w685-h219-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2qty-CM8Lp9jBvWvluCDATS8mpz1TOetaigo23dFBy5SIbrJM6dvm4f1Ditix_eFxdGIuDjFOg1o4bnWcKFLYHKdmsGCOqcqwfY6Y1IltJaTYfhNsC6Qvw9RQvteBdBBXRXP6fBA=w216-h328-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2ZA0SNXIPCjtaGrG6WHhcl6eeXjppAFzApboGTVKY0rmb8Tt_IL0S-pRwu2VnGUI94GjEMmmQ8n7m0QVYziDi4rb2gmnrOOkR1tlPEMscsGG4NL8twqwV4MAHvESIX-ENCrQdbWA=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1vTmiy1Wpz6u2brxEQhWWFVErfv9P2_aNOugMSciZIrxGxIBbFKr5GsbZd4GibN5FjsOy6Nq6PQz0jciAADrEsA06xfJwNfpvz6FYjxXtz-HAYJVJFIz-IFRxcoj81wnjkplAu5A=w85-h85-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Qhv0hWyU0ryxoZT9j3FEQSPfLj6tl6FlxcwDJSOfh7RRTmAgvHIi4pB98l-Uea4t5gvs602j_FtGlUWHLzyJrMM-vsQRSV1vJNUxkEhKA85bWCNj1nM6iNE5HMC3azm2TpumNtg=w85-h85-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0_0LLenffS81InWDVFcwlrBcG-IROLrT-2eSgCgUcJVVD5cwfkMPXZaiXuDB65yE_UuY8h_ALE5Mz2s7nMM4o2IxlcPZLKKWk6rJ8HCQn1PrbUaI3kXGX4t6WSFKFrfUrDVlp11A=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0_ck2teOvTjvvUdVcjTpJddWElFBJiJV4bucf6DhDwgwg_-HtGEY5sfHJqr7fzGlsWfuw4hsJLGKVhygM_AdTavtBdjNg8Qrz10fsWrgi_OcD-la95JSyQC9yiQNXbfeTI_0QE=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0YD-bpwTq9cI3UDDpQUQYcj_S2xdUXM-i00exLo7SfPbs9GC5C1qGjrHLmXQ6UNqLPaD6Rs5JTwcMfYjYkTMO-Rh3UPB_Bk-6KryBYSO2tk4JlknbybpiJGRytmoysoj4-GUMGJw=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0Sci1xjEL4pnZTiq83khOR1r3cL5SNIjl3ESwzudgpjQKCQHNHr8UNFp-1MCEBC9hnDTEMxsJT4oeqOxNGDSFiU1fHBvQFwbh4t4B-TI9G0NL_B0sJHeMh7ojkOfLvlgiVMr26Kg=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1zIAbmgPmSPj8R1I7GZnOIzErKNvfmuUh-X34-puw9XivCGvJLRQp-h-6lhrNeHRWmJTNDJsLfkP8yLZjXo35c0Ie15MCOu4pf9hRv7XL6q0XEli4jBBou645AHP4WTwpO5rFKrw=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3TjCKfQzYHAvIw2ynx_xYfOPVAYj8Zcxc60lm96y9-Ci0z2yqLHlImlxFWw0sV7_5gZ-REOHsmV5IPyem3Na-9GocXNtV4-cASYiioCTXVA3sT4AE3S6dYPj-HSUI13aYZgf3j5g=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2A-z8KjCaeF6zQI5OA3uC0zN_4e3yONjPfILROhDpkHV9pO-A4JePFd8PdauDumlZaR9p0_esagbdiKXpNZppglyJqINX5JgQltrbBx0afX4ruCb6VXRmo6cEyiYdU3Sxf4Yc5=w128-h128-v0?authuser=0)

**FIGURE 9.**Non-Standalone and Standalone Configurations of 5G NR.
the establishment of a successful connection between the
gNB and the UE. Once the connection is set up, for mobile
users, the synchronization procedure proceeds with the sec-
ond phase which is tracking the mobile user.
In the case of beam tracking, the user is in the connected
mode. The beams are managed by using the CSI-RS for
downlink and SRS for uplink [46]. These signals transfer
the CSI information and control information between the
connected user and gNB through the already selected beam
and update the information about the connection through the
selected beam.
C. NON-STANDALONE (NSA) AND STANDALONE (SA)
DEPLOYMENT
NSA deployments involve the connection of gNBs with the
EPC or the connection of eNBwith 5GC. 3GPP has standard-
ized the feature of multi-RAT DC (MR-DC) in 5G NR sys-
tems. Several configurations of MR-DC defined by 3GPP are
E-UTRAN-NR DC (EN-DC), NR-E-UTRAN DC (NE-DC),
NG-RAN-E-UTRANDC (NGen-DC), and NR DC [47]. The
option of dual connectivity ensures the mobility of users in
different RATs at mmWaves. Several NSA and SA config-
urations of 5G NR with established Control Plane (CP) and
User Plane (UP) are shown in Figure 9. NSA architectures
provide a smooth transition between different generations of
the wireless network. It helps in providing interconnectivity
between different RATs and enhances the performance of
the system by providing the reusability of already deployed
infrastructure. NSA configurations provide high reactiveness
in the case of link failures and also decrease the effect of
overhead during the beam reporting process as compared to
the standalone Configuration [48].
SA deployments involve the connection of gNBs with
5GC. SA modes are totally dependent on the core network
which will be based on the specifications of the 5G sys-
tems. It will not use any previously deployed infrastructure.
SA deployments will solely target the 5G architecture and
enable the three use cases already specified in the previ-
ous section III. There are various challenges that are asso-
ciated with NSA and SA deployment. NSA configurations
are however, easy to be deployed, but for enabling the full
potential of 5G applications, SA configurations are foremost
required.
Some of the challenges related to the process of synchro-
nization are summarized as under:
Correct estimation of FTO during the handover oper-
ation so that the cell ID of the serving cell can be
recovered. 3GPP has not provided any algorithm that
can define the synchronization process at a wide range
of frequencies that are operable in 5G NR systems.
Moreover, In case of NSA and SA deployments, the FTO
synchronization during handover is of primary concern
as the device is moving between two different RATs that
have different specifications (EPC with LTE specifica-
tions and 5GC with 5G specifications).
Beam reporting is one of the essential operation in beam
management. In the case of NSA scenarios, beam report-
ing is easy as the UE can easily send its information
about the selected beam through the legacy connection
provided by LTE. However, in the case of SA scenarios,
the UE has to wait for RACH resources as UE may
require a complete directional scan of multiple RACH
opportunities that are directed by gNB 50].
The frequency deviation in crystal oscillator is defined
in parts per million (ppm), and the cost of the crystal
oscillator is inversely proportional to its ppm value.
Lower the ppm means lower the frequency offset and
higher is the cost of the oscillator. In the LTE sys-
tem, a 10ppm crystal oscillator is used for generating
3 GHz carrier frequency and provides the frequency
error up to 30 kHz. Thus the frequency generated
will be (3 GHz ±30 KHz), which is tolerable and can
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1CaTQ_GyUXhp-JimE9-FpGZRvktVXCWug5eQcsnQZfTEvzU9IHLNnIUIgNmAZXYEVbV98VikyI76Y2mLyHi0yFPK8FhTFgwtLyQMKcAZbRy7BIi7Ly0DjqMYa3jM24oN7EnTgoyA=w568-h277-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0Pzm_ZUMeh340-Gw3-OtxnAU3dcmmenkRXHRqeZOaBQo8XHWNN2LTNKhYNfkcNgUvttd4dhUJJagRMlxLuuhrnLX3LwfqonGOeMHi_SXVLXMoYsjRohtPKtO74zT-tU0UN4V9vTQ=w188-h32-v0?authuser=0)

**FIGURE 10.**Synchronization problem in Multi-RAT scenario of 5G NR.
be estimated during FTO synchronization. However,
in 5G NR systems, the carrier frequency will be very
high (above 6 GHz). Thus crystal oscillator with very
low ppm is required so that the low-frequency offset
can be observed, which may result in higher deployment
cost [45].
For easy ascend of 5G to 6G, it is required that these chal-
lenges will be removed. In this paper, we have addressed the
problem of synchronization during inter-RAT handover in the
5G NR network. As it is already stated in the above section
that 3GPP has standardized multi-RAT DC for providing bet-
ter throughput and high mobility performance in 5G systems.
Multi RAT involves the working of multiple radio access
technologies together. It is an extension to the DC feature
of LTE system through which one UE can be served by two
RANs. This feature is helpful in connecting the user with two
different RATs for ensuring reliability and quality of service.
Multi-RAT DC, no doubt, will extend the functionalities of
the system, but it requires a tight inter-networking among
different RATs.
5GNR architecture is expected to deploy bothNSA and SA
mode. SA mode of deployment will not be dependent on the
LTE core network. Instead of that, a new next-generation core
network will be used that can operate on 5G specifications.
NSA mode of deployment will be dependent on the LTE
core network. NSA architecture has many benefits over SA
architectures as it provides a smooth roll-out of 5G NR and
combines two different spectrum (LTE and 5G) that will not
only extends the coverage but also improves the data rates.
For enabling NSA, the inter-working of 5G NR and LTE is
required which is referred to as EN-DC/NE-DC. 3GPP has
introduced an architecture in [49] for interworking of 5GC
and EPC so that any user registered in any of the networks can
easily access another network when it is out of the coverage
of its parent network.
The architecture defines the combined modules that can
perform the functions of both the networks for enabling inter-
working. Network Functions (NFs) like Home Subscriber
Server (HSS) is combined with Unified Data Management
(UDM), Policy and Charging Rules Function (PCRF) is
joined with Policy Control Function (PCF), Packet Data
Network Gateway (PGW) is aggregated with Session Man-
agement Function (SMF) and User Plane Function (UPF).
Access &mobility management function (AMF) supports the
mobility of the user and manages the connection, authenti-
cation, and authorization of users in 5GC. Similarly, in LTE
EPC, the Mobility management entity (MME) manages the
authentication of the user and keeps track of the mobility
of UE. Both AMF and MME are responsible for managing
the mobility of the user in the network. Thus by connecting
these two NFs with the N26 interface, the mobility between
two different RATs is possible. N26 interface is similar to
the S10 interface of the LTE network which interfaces two
MMEs. It works onGPRSTunnel Protocol (GTP-C) andUser
Datagram Protocol (UDP) which provides a tunnel for signal-
ing messages betweenMMEs during mobility of the user. For
providing interworking, the N26 interface is introduced that
connects MME and AMF [50].
In Figure 10, a Multi RAT system is considered in which
5GC and LTE EPC are two different RATs, and the user is
considered to be moving between these two RATs. 5GC will
provide all the functionalities and specifications of 5G and
LTE-EPC is operating on 4G specifications. The connectivity
between two different RATs is promoted by using the concept
of interworking. Amoving user is assumed and the concept of
Beam merging is used for maximizing the SNR experienced
by the user at handover regions. We have considered three
different regions- Region A, Region B and Region C enabled
with the services provided by gNB1, gNB2 and gNB3 respec-
tively. The first two gNBs (gNB1, gNB2) are supposed to be
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3tRLKkjNUviS2Vt0Q2-VG3Z4FezJ49HmJFLFlRoi4UeLJn4_C7HoQXSHYdl09ut1WkHo0Wi4K0SW9CB89f4N8nLUsFG9AKuPZ1PfZc17MwTs4qO_qPqlgN1QOWi75FPE8nhEX_=w570-h300-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1yKLZqwJhii__6qkVt1mrbSfNkyTM1KGs27qFo6zkuk-SlGug3DboIlK6rw1PCfS4Mx4UBuKOZOsnFd_xZg4Q61cGsVRYMblvWZoytD9pOJDVpQ0l8MqiqLe-ge4U8mfiotWuqWw=w188-h32-v0?authuser=0)

connected to the same 5G core, and gNB3 is controlled by
LTE- EPC. A user (say ‘X’) is moving with speed ‘v’ and
starts from region A under gNB1 and driving towards region
B which is under the coverage of gNB2. In between these two
regions, the user will experience handover in region D. At this
point, a smooth handover is needed for experiencing a reliable
connection by the user. As the user is in the same access
technology, beam synchronization between the gNBs is easy
to attain. In 5GC, the AMF network function is responsible
for keeping track of user mobility. So the information about
the behavior of the user and its traffic pattern will be easily
intimated from gNB1 to gNB2 as they belong to the same
RANs. Thus gNB2 will get enough time for proper synchro-
nization and will steer its beam according to the information
intimidated by gNB1 for user ‘X’. Now the user ‘X’ will
travel through region B and get served by the gNB2.
In the second scenario, the user is considered to be moving
from region B (served by gNB2) to region C (served by
gNB3) with same velocity ‘v’ and will experience handover
in region E. But in this case, the handover will be a bit
difficult because both the base stations gNB2 and gNB3 will
be of different RATs (gNB2 getting access from 5GC and
gNB3 getting access from EPC). In EPC, the MME network
function manages the mobility of the user. Similarly, dur-
ing handover other network functions will also interact with
each other and gather information about the user. The MME
afterward, buffers all the information towards the gNB3, and
it will steer its beams towards user ‘X’. The exchange of
information between different RATs will introduce an extra
computation delay, and hence the gNB3 will not be able to
get enough time for the synchronization of the beam within
the required interval. Due to computational delay, the network
will not be able to provide handover to the user moving with
high speed and leads to call dropping. Thus, the inter-RAT
handover synchronization is an open issue which can hinder
the reliability of network.
To fulfill the promises of 5G NR, devices are required
to operate in different frequency bands and different RATs.
5G NR not only needs to coexist with existing commercial
wireless infrastructure but also with the upcoming future
wireless network. 5G NR mmWave operating bands in FR2
is overlapping with already reserved frequencies of FSS earth
station. These frequencies are 27.5 to 29.5 GHz for UL and
37.5 to 40GHz for DL [51]. In these situations, the incumbent
may have to priorities the frequency band and will need to
sense the environment and modify the behavior based on the
policies and requirements. It is a significant challenge during
the implementation of the 5G NR network and presents a
critical area for future research.
**VI. THE ADVENT OF 6G NETWORK**
5G networks, with all its services and use cases, are in the ini-
tial stage of its commercialization. However, these networks
face various challenges during their effective deployment
(Table 5 ). The challenges and paradigm shift of technolo-
gies have led to the development of the successor of the
5G network. It is expected that the next decade will be
devoted to 6G networks (2030-35) with the realm of ‘‘every-
thing connected’’. Various countries have already started their
research on 6G networks. Finland in 2018, announced the
6Genesis flagship program for the development of a com-
plete 6G ecosystem [52]. ITU has established a group named
‘‘Network 2030,’’ which is focusing on exploring new tech-
nologies for the systems beyond 2030.
Next-generation networks are expected to be associated
with high bandwidths, terahertz frequencies (up to 3THz),
and high data rates (up to 1Tb/s) for enabling various appli-
cations that includes the transfer of senses and emotions.
In [53], the subsequent generation of wireless networks from
1G to 5G with the vision on 6G has been discussed with
their innovations, services and issues. 6G networks will focus
on improving the satisfaction of users. It follows the tra-
jectory associated with the previous generation networks.
It will include different communications modes, like satel-
lite communication for extending the services and coverage.
In 6G, the transmission networks will be modified to comput-
ing networks with AI and ML-based automatic information
collection and decision making, for enabling personalized
services [54]. Table 10 shows various comparable features of
the 6G network with the 5G system.
In [55], the author refers the 6G network as a user and
data-centric network that will provide customized services to
users. Several applications of 6G like eMBB plus, big com-
munication, 3D integrated communication, secure uRLLC
and unconventional data communication are summarized as
five slices of the network. 6G architectures will open a way
to mobile-based AI applications. Approaches like Machine
Learning and Deep Learning will play a critical role in opti-
mizing various operations in 6G network. Advance Edge
Computing with AI empowered edge nodes will integrate
billions of smart devices. It will make the Internet of Every-
thing (IoE) a reality [56].
6G will support ubiquitous intelligent society of devices
that will integrate spaceborne, airborne and terrestrial net-
works for extending the coverage and enhancing the capacity
of the network [57]. However, 6G is not limited to space,
air and ground communication only. It will also provide
coverage and services for underwater applications. In [58],
a four-tier based cell-free network architecture is proposed
that covers space, ground, air and water networks. Satellite
mobile communication will extend the global coverage at a
very low cost and will support high-speed mobility of users.
6G will incorporate AI and ML-based interfaces, extended-
spectrum, specialized slicing based architecture, extreme net-
working and enhanced secured schemes for carrying out data
transmission [59], [60].
Several use cases and technologies are discussed under
6G that are beyond eMBB, mMTC and uRLLC. In [61], use
cases include Computation Oriented Communication (COC),
Event Defined uRLLC (EDuRLLC) and Contextually Agile
eMBB Communications (CAeC). These services will differ
from conventional services in terms of their flexibility and
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv21Hn5ktNgDaIdT3JHOPKReprc2pXboG3Hud-k0PIIHf2gko2p8o_p8rkblS3Q_nJQ6iEvrdvXAq_9JkV6SLzhQfrDYE3vaZUopt79qHWenU3TVuX6AXHbK9fZLOsN_yvfT2xeI9A=w188-h32-v0?authuser=0)

**TABLE 10.**Comparison of features of 5G and 6G network.
adaptability, and hence makes the network, flexible, agile
and adaptable according to the changes in the network con-
dition. In [62], services like the ultra-High Speed with Low
Latency communication (uHSLLC), ultra-High Data Density
(uHDD), and ubiquitous Mobile Ultra-Broadband (uMUB)
are included as the three use cases of 6G networks. In order
to realize these use cases, three leading technologies are illus-
trated. These are computational holographic radio, Artificial
intelligence, and photonics-based cognitive radio. Photon-
ics based systems are capable of providing high bandwidth
and full spectrum capacity. It is an extension of microwave
photonics. In 6G, the photonic technology is integrated with
machine learning for supporting AI-based intelligent archi-
tecture. The author has presented an all photonic RANs based
architecture for computational holographic radio. In [31],
super IoT, mobile ultra-broadband and artificial intelligence
are discussed as the main aspects of 6G network. Technolo-
gies like Terahertz (THz) communication, symbiotic radio,
satellite communication and machine learning are demon-
strated as the promising techniques.
Conventional networks has been using radio links for
carrying out communication but next-generation networks
will make use of Optical Wireless Communications (OWC).
OWC generally includes the usage of visible light bands for
wireless communication. Presently, the visible light spectrum
is widely used for illumination purposes. But in 6G, it is
expected that Visible Light Communication (VLC) will be
deployed for achieving high data rates. Various 6G tech-
niques with their drawbacks and use cases are discussed
in [63]. Based on all the applications, performance metrics
and use cases of 6G network, a new class of services is
proposed in [64]. These services will include Mobile Broad-
band Reliable Low Latency Communication (MBRLLC) ser-
vices, massive URLLC (mURLLC) services, human-centric
services and multi-purpose convergence, computing, con-
trol, localization and sensing services. Several potential
techniques of 6G network like holographic radio, THz com-
munication, Large Intelligent Surface (LIS) and Orbital
Angularmomentum (OAM)Communication are summarized
in detail in [65]. LIS is the large surface made up of electro-
magnetic materials. It is cost-effective and energy-efficient.
In future, LIS based communication can provide the best
solution for better energy efficiency with high data rates and
low cost. Moreover, OAM based novel access techniques will
also help in providing high spectral efficiency in 6G network.
**VII. VIRTUALIZED NETWORK SLICING BASED 6G**
**ARCHITECTURE**
Avirtualized 6G architecture based on the concept of network
slicing is proposed in Figure 11. The architecture consists
of three layers: Intelligent Cloud Slicing Layer, RAN Slic-
ing Layer and Application Slicing Layer. The architecture
is solely based on network slicing which provides flexi-
bility to the network. It is one of the optimized solutions
that can boost the efficiency of the system and helps in
enabling the services that are required for providing vast
applications and harness the capabilities of the network effec-
tively. The concept of network slicing was described in [66].
It was introduced as an essential requirement of the 5G/IMT
2020 network, which involves the division of both control
and data plan. But it is not limited to the 5G network only.
The concept of slicing can be extended to 6G network for
enabling network virtualization and ensuring flexibility. 6G
will incorporate several technologies and services which may
require different network functionalities. Network slicingwill
provide a platform to the 6G services like touch technology
(haptic communication), that will incorporate ML and DL
based techniques. The technology will enable the network
to provide real time access to the product from anywhere at
anytime. In order to utilize these distinctive services effec-
tively, the virtualized slicing of network will be a promising
approach. Network slicing defines the capability of the net-
work to construct and manage the network slice according to
the requested services. For efficiently handling the compli-
cated task of slice management, machine learning is proposed
as the best approach in [67].
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1b0n6Z1e4KxPEjdP8A9FX0EIGsB-m5MtZyxwEyOSsF2WgSD032qFgzmFF_786apSR3tjTXxZUoSUyc0zZtu3_ZmcXckxmYo21fT6RvHTzRGxHQP3fkMA8Vcy2i9Ryf2CntoyFaug=w318-h537-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3iOxavnnKVYfV1SRIC1FjXIfCi2DyNHjDiX029T0k2g3xx8N1_YPNbyLVXNtiwMT7_cB7PQgfYxKO9hTXkGU4YzZOZ8D-_UxffTS_YPKDVNWwKyf1zFMRuzemC9HORuvIIsAghtA=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2w6CgEx4nTXTNrHSXSoTvsY2HysaH3eLCy73Jh1MOAKRWA4v-2S3MvCYNPEyNsJPPHvQ-e3cbbJz10gRc6JXPxBm3xbgp28QNj6TZz_4dWZCQvshtE0RyWsCmnjzTAnIPGG8dI2A=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv11mQkvJqDbc5sfHt3vDiYzPKScXOFtdXGQl6JSL8Xt4ZLkAnG4VBOYKRXMjTRc0XbKrQZvZmoj3QsI1tLAWSMF4CHW08cgm4f4nUCnyprpbdwFxALPTpJZKdZbE8sq4VzO5CHrhQ=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2zcPVvEhaY-fwKK0zMwZ_tVDac4IoFIQ_dxi-p8vX2W-bgIq_QTl5Mt0dTlO3ag-N4umWYKAFn244_Yp9ks9dWe9ajaGxa-_OOion2baiS-2aRMcojDTKCcBC72msZHhUb-ps6Hw=w36-h56-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv00bOuJTqJ1JprqFR9-XE5JncxfLcy6nIzD0m9XtzBnaWBpq2mf1REo0g0Nlc9DWLLVwYzZEIYpOEcqTmqYV9p7HfqBpv9475YPocBeE9HBHhxO0KDgvT-jKQMsU4p_9FV7cEjR=w36-h56-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2KhYOedgxLI7zTTdbDukigO9iwrP4B-FlZYT9Qfug2Hl0zMAHI89hd1PFfnsvu3pqpIzoXxGS6vMSCNPsOuXHpV-dn2gn56RhzzUjmt8bzLiFpP0-71Pb4IgzT5x-g6rcPdNCG=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3QBrVyBXfyoh6i5UuujqejE4SWIcjgTG_q1gvQRhbXuwtKGteet2n6nKbzHYgIvlc-9I0UpeTxHY202nndS3mkEXtwCZDiahqrs0LyHRCzZj_BsNyX8Yt3TDaBGvfFB3HmpzbJlA=w193-h113-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3y2NM61icLv5Vk_-mLMl98BW_LFPCxGcaeMcOPCdSrFzMre22gc-pL60vqF7YEQjAhWPkoAPS_R3hq7QMVCB6b-suF7XqezbVn54yVXrcnXImtuOEbzjbqvoK2WKoL6hOd6HpABw=w189-h153-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2MBeF7lExgt9rGX-gXZjUbBZeP8GClQDm0EqglNJSsuiv5fZUAo9IZG6_-cbn_JkK9BFQhRcXKUusV0YZHSJX9xmXgBXpD9gkWjYhUxqD95p21jWDi5mPx_RjuocrJDUhSkLUezA=w58-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2HEXQcsun1FSd_YM9QBxBlQ64_T1GNnKXgWLYaxrJ3gBujgCqgCNnWfPbRWkhyrcm7Pnrm5C4twx_B2uZjCyf709pqdXJEzHDhsznamCEE57v_wodWKl22L7jMtN6wz5BbRrSKUg=w61-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3OEVIzLTxmOMs5ug2TSGB7RSH1H7TlCzLktIx-po3XNd-FQk8EtlLvgDw49n0mCpia1i3owAcZAvgxG_KKHpFtyNmr_YfLTsNAp2NAdnxJoGMDHVTVx68ST8j3jrKncp9E0Tb9=w80-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3k05ozjSIs1jiW1mE60z7oaJGIC50h81lQafKqOAiuwEeovVMlgjVBiQS_1YAD-Olt1APPKYt5zkZkwCNMREpH_9gEoM6QEp4JuLJe-OumDakqtEAM5EZLseNNg35LM1Ui2GN7=w46-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0UdKyGMh3OENvgJoxd-k-veAz7bSH-VsD3r6bs5TJJb1zY4ijucEK0XocfG2AxhIyAw_owtgbGVIfadddxcJtmUwv4RkNKIUj110ljxa18dfo5KAmDvkZfH1wYx-iYjLToI5k9SA=w123-h40-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3KE11xshgd6HVEyFa_pCMvDnn2Lt2XWPOHBNI4qOuGwTbTBla-59tIpQcKqWIneGCYPU19ZZW9EXlFFpitsrUgYaoSC-IJOTULGX7mASjUYay7fbcby5a7L4OaWB9DO3ZIsgd5=w74-h72-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1eRUQ2evkahsfvMOMyvvihFtckfkEMvfkPA9zHK6umbrMOTP-TJ3gGN7ZM87IYsU_FQwWq5kIX3rnMng7cgUbDx_cch4rU4ao82CuMWRaL5J6eWfd1A4nBDYn0ODpP2e3N987m3g=w359-h88-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3ntXtDftLWo1nwgATTfUUvUjLtp8FtOObye_Vsw6pniQGCmJo2y5LAdsJHf4xszKVBQ-aJPgYy8y1BubET4m3-G3rJD9C_-tOtSfqcFzj3jT-5R6bqKkOpd6P2C2ubTgL3NHzP=w487-h52-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3H5Zqa7V5ERxjBnLOChSU_rU-t9JpahDRXZtnbk0MS98_eKfVBr0I9nQAHRmZprPANPX-L8qRP-Fm0kpT6Ne6gokHUr_Mk5BP5zxL3TPY1E_WFW7oq-OSwr16c1K_a-kExs9OPLQ=w264-h50-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2Ll50F4hyF5Qoq6W5ZPYEKZxELHau82WThWHPvXcw1ks-2c-1jFsY7qDIsSVz3qGeb36iNeOCE38-2aaESDUNx9qloGkc5GzBWb7boyuM7P08y8YhZtUfd3D-hvJZbx9AJJAJFBA=w572-h133-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1KgoiMvMKe_v2MX64L04GCBHRz_RWNJkjEB8bTHNpZIg8mLQBxB8LRe73ywGw4J7Y80A_Zfpm8MCXTtRlPiKa4KIFi2l7MniawZROpn8n0rGWqj85Ie3sd_pTB1ylk57db-XSMuA=w132-h88-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3temtcQ3YDjYkM48Y70FsYi37oLt4t_dSZhFH5HIT7FjrlRJx3_cH3qQQ_ba1LF7-qWvOPW6kIydEulWRebPArsGTN7Fzy_v3UhX4CfZi2gfk-ZGFDnD3svvaCqK7Z68ge62_fXQ=w131-h44-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0tubTngyap4FziyZBiBUf9yzGaCmQNQGisJxgXekOioT1684Eiv81Ksh5--zPNhoNwBT_KUPn-GQlPgf1er5TO7N638sMBF8thiG3Ems51O8QLlstf3YOhHNQEupufOqjGCJG09g=w131-h44-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1R0zu4vGFtP-cNBH9zRSgvtCCPA8XP_ou6SvdJu7Ec-yTHFloay_ua_obYHfKYEZ00lF5qm0aLc_dDFYUyH8EeuQ4H_ipEfK3ex_9KNkUvPLv8jmBwLrHnJ_BSEHagd7kTYcg9FA=w116-h40-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3CXTgdrAAv5ryct0hSpPyUM61j5wvdl4W7Pkb3XfskSv63346lRxejrUzhTEfUulgPNuxc6mpwr-Eee7skuUdLUw09tBitbMG5Fwg_7XSvNg-7W3u-_h0bhPBKFG3pHgySfc16mg=w116-h39-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv32RYJcU0ZSnBaYLx3AiJrCc7SqVh80N6B4l-lRSVc4NjSmWEI0JqHuQS-dehWDFI8m6iygPwLnualMAC3zj1i_ELN721_-AwSDLNn6_-FZT4J8T3_KlzPQdIois30U_8qEppOq=w130-h49-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2lmXy5NKOKrHLqqb9YjJNL9aYhBZxr9ljHPQL5OZF8BL3TyoXpcxDxyhfrBJpDq_0L1sfBSmYdF-DsJFV50gDVqTtF0fM9BZ4tt59husKucVlLPon_EZTrMiYKMShdKtb_rsVKWg=w42-h36-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1BTMLWidIBRu1nt7k7HNF3aQ09xQiDi5nfjetYSDhOPz2NOuaFrcxPVCKwiEs5WK47lurol-GVSzEtPa4PmcbT-ydfzMYvdevJBMOPLL-jwICa6rq2IYr-IBxC3KhxjeLCDFQ-Ag=w49-h51-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1Ot8L8CV0wQQumzAqnMSzbUnGlQC0TWsj1uv3K09BoAZqV8UkNCskfw9Ges7ss0cSY4ZwM3b8FusLWm_79R9ivLY2TCkNQrrPp1qlhoiXCT-3sC_0xNhMkffLGgmAsg5TRfzmB=w42-h36-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0199b2-2tBcsKhJVRqb_ZqfuITb9kuYB0sDOgdM2RiIIQ0Uqnnvl-i37yY80_ZvcfSSn-Vftgk5E_H_QEsebtxY-69qjmKuYgy0uKBTvQrGOu7Yf9Yx3kqRQJdYWQw8tuoJLtClg=w256-h227-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0diE1aRhdYPAZpd0dVA1e3OhnSSinHaNBxdN9SUcdYOzLVHK92Z4jHlJv3ydPvKpjMPrK84T7eNTScrhbcRh53xon-kv30LD7OBGzstIfHTidcaVQ_XUtXjfK2tD-aAwmLFvXA4w=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1n3jAClG5yBkzVhosC0lpGxWhC0ztubCItyiDghwSHYGPsKCibTLaS5g2DLsyWDzBW1ZkHH_6FSEzM8WtqdBhan-M6ziqBnEr1xjJTgXpgDGCJugVMAdXkaZdM2ppS7slGjeL3Ew=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2QlyR2HQWQJ9wuxzTim4VHsdmLh82jt9U9HVr6IemvMyeemofvR4Sh2qOBCC9FFUYQB0noFKIjTPzNBNmS5Ks15h63rtVgMqf8sNspkfMMpklmrEBrE1-2uhoEGgJKwr64PeKcRg=w128-h113-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0UTbLOqK25lk7yvc4TVG4fqOT5_fztXKOWuni87G4YWCGIlm350snpjnAN_lAWcQAOmxjEluA3FyIZsbSvXD8UAnrppy9jznAbJo-IVdxEG8t3bjY2_huzNoHlcWENLa6-IByINg=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3dZGou7mvf2voLewh3gThHK0QsoVcsILqBqfsuDp3eB7GvfKhenfU6HzhdTBGkbdsJ9DKYVeBjTYOKz0XL5pzssD_QXEHKu5Qw5xkagFFc1-t0OCrLwnoriWEdfoOutmQNuvtJ=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0fnwEi-6yHkVl3nVFhKHmCg-nmlYvI68m46AQ2Bhcy0KiVoxKuHN9zSH8UFajpM-ZpN4zspRKLrryuTzAD-JjhEWXyNpB4mB2T51BqcgUeixra7VKs3yhPAyU0PAOjx0BcX12ItQ=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2kk1a1dywLIjYztY8_IlyTq2i-L32RtMPCO6bGhNMNzJoIF-4swmNH0rm7lSUIjl5vdA-tz8dWnLelCt1SnasgkbtEvN7MzxQQbTn8GKc-jo1naLTOSLIUUHbaEy70OBlPGu5nnQ=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0YzZrhweMGQFtwV6uF8QkguzHdRb8rZcR-nMreQdq8CNwxtarXKxTTTB6Nw3Icx8tFZHoZjwP2xm9p-qml45EhxN6CInrcUO-uMq8m1FGIl3Phc6NBnm_uoX3th8xli0w16xZ-hQ=w308-h51-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1zdGm2l5hvrH-8D8OkQUdCR3sAZodp00HDmg9GmuSxBKLYX2aS4cdekSmsHJUvEkmrQDuo1S4k3grl-7dZ8HsM8Px8VDVsmGfjVZI7jlS0dnqBx7Ipi3cp0PSFTFAv_9rh-UOY=w112-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1P0K-maxQWCvfYAU1K-6EFiLm-WKxogzWekSYSsuTAXLEDH2lbvuCrUcbeqTm7D7Ndkg20LfKHtm55FHEpsabmWxgf6zUlMWPMZ3eiDy9gh5XKdfLa75rZKtOPDaBMIryfqpaZ4g=w112-h61-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0MbjzU5uemSYPOGiQLu6l4GiLZ3iqatGc8qcbK2VxfsN9id40M9uYEj_rk4-8BTjvCfTOXtjfpHOOhVScw7buKdc5bdA5nGiOWDyyxuaUNbheg1WkOln2ItqjV4V9WAFOzlj1U3Q=w112-h64-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1_SBnc-Gr77-JSmi_hTynmWoky9obL6-cZXaqsGD3RCZ_wWzZJTNEM8oZvtzeOmG65rSmI3bD2LTqPm2w8Hb7Ldbd2G-kzsuwcZqLnvDGqew_K2ziy33GV43Konh_K4-5puYAZag=w256-h227-v0?authuser=0)

**FIGURE 11.**The virtualized network slicing based Architecture of 6G network.
In 6G, for enabling various potential applications, the net-
work is divided into various slices, and each slice is
configured with required protocols and policies. These pro-
tocols and policies are already defined and helps in enabling
the specified service on a slice. Network slicing uses the
concept of NFV and SDN for providing virtualization and
flexibility [68]. NFV reduces the cost of the infrastructure
and enhances its capacity. NFV is also termed as Virtualized
Network Functions (VNF) which includes the chained net-
work functions that are virtual to form an infrastructure which
is generally referred to as the NFV Infrastructure (NFVI).
The NFVI consists of storage blocks and network man-
agement blocks. It includes Management and Orchestration
(MANO) which automatically configures, coordinates and
manages the network. MANO architecture is much respon-
sible for enabling the services and actualizing the NFVI.
MANO architecture will include Resource Orchestrator
within the network. It takes the help of Virtual Infrastructure
Manager (VIM) and VNF Manager (VNFM) that manages
the life cycle of different VNFs and also collects the informa-
tion about the performance of NFVI.
SDN enables the network to be controlled intelligently and
programmed by implementing software applications. This
type of networking ensures flexibility, robustness, and virtu-
alization. An SDN controller effectively controls the network
slice according to the policies and apply rules and regula-
tion when required. These controllers significantly affect the
flexibility of the network. Various SDN features that help in
enabling network slicing are:
(1) Centralized control makes the network to be controlled
intelligently by using the centralized topology of the network
so that each element of the network can be viewed holistically.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2kSB7b7JbYY3UGvMzwPulgGBkF5v7nKbQrwlsm5lDg_mUe2dHWssxfMf--uXYtrSGOdbi9J_aYogMTalZ0FaBHfs1fyRwOramw9hnN3fQpvXwqE92cJJdtgLzVIWESXGAWEOsXhg=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1fP5aAkmN1BwtS58ucks0Qq5H4L2W574dxR6-k1AqtgXhqMXD0kQKMNAzbM6maHpODvs6c_xOwaNwPMGx2q_eDIROMogcN7JO8kzhISJE3EPy5spmH3dCtbpXqCvYHZS-gJQwwgQ=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1IcRYTgPX_zKRs4Zpe2uMCVZHQTtzz9NC86hAZnh9JV8jt2GYucnyJZK3L0eb2xo2hPv_CIjmI1bgAUZ3BdABga1jVQxRQ-vZot91fEbSxYgFtSjCtK1M-Q8lzgwCl6ixjjUU0IQ=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3or2NlMxHJ3shSAuWq61_luC6B7JOtIAvaw1Md-sriNkK1OQK7I4EVzhyHMR9k5MGWkeQwkcEURCNjpKk-DQyROO5sopTVY-Avke5j0yZ7qHcaZMTfoSMZdOrRija2Ht7ih61XxQ=w467-h73-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Zqh1v-T2tCVm0rwSqvz1L-6_iiBwiyWxVxYw5HobA-llIjFAQB85t1a8tCc4TD7j-JgnoHXYmykA-ZVHX77l75lpfAaluoDtdoO9tIDsKlzyNLKbqQSLDRmEdCHGi9LRuyF-MiA=w42-h49-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3R251vsvw3GzpBOkXz7gB9ZZsC13aZvfdaT-oeq0itu-cOy5jREqSm3O3MV2Ry048ijxeEJX3xAQ4PeKs1CwVCUa82MvPrfhkVx4e1bgsuFHLbDia6rNwOAyS86oETWOVVn6eF=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0LLO8KM75mVijEBDwQWm9bQunuy1i5qFkQLArfmyQBYilb4DdVoXk1vpMoPEfoDKCa2Cq67SXd4QwZdpN2VHnqSHMgk2LY5pP0Y-rP-y1C-ztmWvXO6X0epZ1VCMFGT5E8G79-AQ=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2pQfBVjlEd9gA4RxIbCrfl4LwSL4huIkjCh8fiAE_1eFFq2Ovh5S8Ou5WldPvCKoGSzKQER3akgWkrvR34EI4i2lJuHkJKQ46AlwgbNWCgXExz4cH2VL0gMXwDLb04OQ7DNoHq=w256-h205-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1OAyRjp_3nz_xrQw6DTVn6jhlmw8Hj6yHwfQXlxrxND40rErGBJ9MrvDONFyuVQvh-62RojLyq0CZNsGJmdBvjIy2Ol4Y2fwqhFOLsgqkWULgOCQT10gO0RsQWqys7-UWVL7egxQ=w256-h165-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv13qs0XwCla4KXXcLr0Crxjh_sH3M8POzBSE05X29_g7Bv2gJgHVwCfwg6SLTWSEWgrHc_aVtg5oyTFUhViWcdCRs_ol10D20rey6Ki9Y5YL1VKfWlNncqQZv4BayEGYw5bsS0NSQ=w256-h165-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1bA0wrkB5k582t6qoqllRhughs84dgiIz6AnyMoaNPIGuOX6N8_cDK2ZmRwWrIHwMfEL528UrY4trsMQYvitXAunimXCTXEFVEMP8XIo1qSU4SDGyDEuuDNpKc_d6LVBakz9Rrvw=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3sPa9jWMMSZP_fCCwwU2bsOk1mSIbrDvUhO6GOxFkhkWP_F6yg8QXxNNISuh5MNLrLUn8kOfCelOa75-9wcZmNbMPsU2zdcefjjffQEIfU6EJN1O8IcULcpEW31YDZqSXlgu5XxA=w128-h128-v0?authuser=0)

**FIGURE 12.**Virtualized network slicing architecture.
(2) Programmable Networking makes the network to be
programmed according to the modified services. The changes
in the hardware are merely required, and just by making
some software changes, the operator can support various new
services.
(3) Flexibility and Openness which makes the system to
support numerous program interfaces and interoperability.
Figure 12 shows the virtualized network slicing architec-
ture. There are three layers in slicing architecture: Infras-
tructure layer, Service layer, and Business layer [69]. The
infrastructure layer accommodates edge cloud, Core Net-
work (CN) and RANs. The service layer enables the services
of the specific slice by grouping the NFs in the network
function layer. It is directly connected to the business layer
and enables various applications. The business layer works
as an application layer. It provides support to the three use
cases and collects all the details about the demanded appli-
cation and encodes it. After encoding, all the information is
transferred to the service layer for the detection of the slice
for that particular service. Similarly, the concept of network
slicing will be helpful in enabling AI-based 6G architecture.
6G architecture will be divided into three fundamental layers:
Intelligent Cloud Slicing layer, RANSlicing layer, andAppli-
cation Slicing layer. These layers will be formed virtually
on the basis of the demand of the user. The three layers are
discussed as under:
*Intelligent Cloud Layer Slicing:*This layer is the same as
the infrastructure layer of network slicing that provides vir-
tualized resources for computing and increases the capability
of the network. It helps in isolating the network slices, based
on the services and establishes an interface with the service
layer so that the respective service on the individual slice can
be enabled. It enables the feature of resource orchestration
based on the network resource request from the operators.
Modern virtual technology needs infrastructure virtualization
and intelligence, which can be accomplished by utilizing
SDN based base station, virtualized RANs and intelligent
CN.
**FIGURE 13.**Intelligent cloud slicing layer.
An intelligent cloud consists of an AI-empowered cloud
that has excellent computing power and extensive storage
capabilities. It provides a platform for the functioning of a
large number of advanced technologies and services. In 6G,
cloud slicing provides a definite solution for enabling vari-
ous functionalities of the network within one infrastructure.
In Figure 13, the cloud is sliced into N number of cloud slices
to support various RAN infrastructure. The computing power
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0WYf5s6ew7UIq5-MaP7PzatFBWLEj36WZs18xjDR3j59Xkx48kuw2LcEN_gWWV3kFhsnjRY5z_G_TGRIDGskXgtiomNNoKlmj4knhRspeG03_XKnGpuWsj6rmVtJrsU6WFlavv_Q=w622-h402-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1ffgBvsonRiyqT_3twXtj9QSzCW8Jf_8AP4r_X1U3lOJujkrz3AqDFhsKsXfU5QkHponItcUvb8rVxAylVqqFVBeJpVKqrCQH4X9PADykkphYQkWcdAeqdjTsKYec-_RqTTPf47g=w329-h159-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1sTHBgoPQIaTnEf-ES5DL6ueJ09iJih4OMwc2pVQ8i3j0Wiknt8k0ParB8-aSG8xu247mrbEBT0V92nKYmHMBpOoFkSrDIiAABg2ates-pUfPdzGgcESAXlY5RsPkFbv5kZIkpnQ=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1mzUWGwNve0nN53q0RFFz2JmbH4x9DQasQ3_05OzySS5FNq6z94znGUGudcmjkahvqlEA3UrSzBPxMpRl_B8DPLpeAWqyKY_BYODZ35Ll1nh9RgqR6nYrcL69cOotp-5sD1X51Jw=w161-h76-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv20z0hfwbmhnTtknFMBUvl_CnyixpcmjuQkf9sPxFXaV6g9GwYaiNnZVVAaBvu_508XDwkIlqhIP1SFRcinXqS4PtnNa4_0DZtulTncmwKZOiIxmMOi39CbH_KW_0EI-dGoh53ayg=w48-h57-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Vd0EWpNDTK4ZbgMlf_gtrIdNdYhuRmwQhyYM5p6uNaCgo_nMeNNO-7WyYzyEjBXvi1xf2H4aeqx2qT4OopSX35EzFEx7JNNzOMXILEoiAFZ87_ws9-eVXG6c6rbhkxl147h0_=w256-h256-v0?authuser=0)

of the intelligent cloud is enhanced by using the technology
of edge computing and quantum computing.
A. EDGE COMPUTING
Next-Generation networks are supposed to support the
connection density of higher than 1M devices/km2. The intro-
duction of the massive number of devices has added several
endpoints to the existing networks, and it becomes compli-
cated to process such an immense data with less than 1ms
round trip time. In [70], the author has broadly reviewed
the edge technology in the 5G network. This technology
will provide cloud services at the user’s end. 6G network
includes tactile internet services that require extremely high
data rate, lower latency, and extended reliability. It will enable
the physical interaction of human beings with the object at the
remote place. For enabling these type of services, Edge Com-
puting (EC) is incorporated as the technique for reducing the
computational complexity. It processes most of the data at the
network’s edge rather than transferring it to the cloud network
that is far away. It provides a local source for the number
of devices where the data can be stored and processed for
minimizing the access time and thereby reduces the latency.
Edge computing is advantageous with respect to:
Increasing the computational capability of the network.
Reduces the computation time for handling the complex
tasks in real-time applications.
Reduces the latency and access time.
Reduces the bandwidth requirement.
Optimize the processing data for higher computing
layers.
Acts as a complement to Fog computing.
**FIGURE 14.**Edge computing with different applications.
Figure 14 shows the technique of edge computing for
enabling various next-generation applications. The network
consists of various Edge nodes. Each node has an edge gate-
way that connects the edge devices to the local edge processor
and local edge processor to the centralized network /Cloud.
Edge device includes various IoT devices like sensors, actua-
tors, smartphones, cameras, smart devices, haptic devices etc.
The local edge processor performs all the necessary process-
ing near the network and then buffer only the necessary data
to the cloud network for further processing, which is then
sent back to the edge device as the response during real-
time applications and hence reduces the bandwidth utilization
with enhanced performance. Indifference to the Fog Com-
puting, Edge computing is associated with the processing at
the device end rather than processing at the local network
provided by Fog computing.
6G will implement AI algorithms on the edge nodes, gen-
erally referred to as Edge AI. It enables the devices to perform
specific tasks based on the information harvested locally.
Edge intelligence will benefit the network with low latency
communication. In [71], techniques of deep learning are used
for enabling uRLLC. Federated learning is applied at edge
nodes for effectively exploiting the limited capacity of edge
nodes and devices for uRLLC. For competent working of
an edge node with millions of connected devices, several
mobile edge scheduling and offloading policies are required.
In [72], a Computation Offloading Method for the Internet
of Vehicle (IoV) named as CoV is proposed. The CoV will
offload the data from an overloaded edge node to the idle
edge nodes by estimating an appropriate destination with
minimum delay and offloading cost.
B. QUANTUM COMPUTING
In 6G, conventional computing systems are going to be
replaced by quantum computing for promoting parallelism,
which is an inherent property of quantum mechanics.
Quantum computing will enable parallel processing of
multi-dimensional and large size data. It will enhance the
algorithms and techniques of ML and AI that deal with
a tremendous amount of data for training. Quantum com-
munication can be useful in providing high security in 6G
networks. It can be considered as the key enabler of 6G tech-
nology. It enhances the network efficiency for keeping the
knowledge on a real-time basis and provides a rapid response
to the user demand [73]. Quantum computing based net-
works can effectively support several applications over a long
distance. Quantum processing and computing enhances data
rates and reduces delay. It helps in achieving the ultra-low
latency requirement of modern technologies. Quantum com-
puting uses quantum mechanical phenomenon for manipu-
lating quantum information (in qubits). General features of
quantum computing are:
It provides faster manipulation of a large number of data.
Rely on qubit (quantum bit), which is the unit of quan-
tum information.
Promotes parallel processing for supporting millions of
devices simultaneously.
Helps in processing training data for Machine learning
and deep learning models.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2gYtT6M_RZC3BjGqodDDsR1qClTP4uFLBdnwrPRd12aeM2VZZGCaVMQlAsRz_vg6qq69z5REfYarSrG-vmr5xM9u8Fva8IW2NJze0Z9JyOBQr7M-Fk8Z4t_dJHZ5FhjSmsrg7h8Q=w335-h290-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv14G4jNkpIgB71sz-4GtQjfLjdzZn5rFnaWxXGjm0pA-6h9EXXPKW3EpHav18KUn3_AoUiyenfVuVVyRQpu2sqzJKHpG4TqdGuIRiBw6mG7FswqqYQ1WCUjDmlV7OiYYR3Yx1GpaA=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1hKPGhJTatCvdyf1dAemVovTLTe7SbzoJ65ukMdzJweZMxgbMbwEUftddOYwbE3APpPF493IyzjQLN9vn8MJ8x4s0FsEM1T9GCqqTb57UNwGzLigBIv_bktVsaHMOJg1TnEuPttA=w201-h169-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv33RYVFWM81u0mO-cBkH4awNe8EuKdBPlKFxvJnSfQ81bsTG64IL4njquL3KjLXQdLFq3LgLjyyg63-wHEazhHkm7wt4FVvukcWgmvqxEOZ7DYAMr5bdnbj4ZqIvZv1q5FjIuW2=w193-h225-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0csI2lbcRMO3er4SHyrv9CXv555jTqEf6Gg5ZHdKTPU_osrVLY7_J7QiULtzJVn9bH8f1qwRcHxHNfJPvPtpd-glXM57uUSPsr9ZJW4VReMejAIVey2keRK27zT1le_5KebU7cwg=w259-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0OccCthfo2iI4nuP1gH54d9EWenVDJN3py1HUz3PY3VNqgabfoQosAbAO_N-d02pcLdINlHGGg5E8xRiqw2HzJo8EjFT6hu7rvTJYCX3jAzaDcqSuFz1Lfv_W-fmJlrNTXTIxHnw=w61-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1K62-q1JfHL2K-LeN5sCtIxcVMDkzOVyYFW1Q7m-5MyNotqN-VHEKHuj1taAQ62P3mdKtfqzKgU9Bi8Qmt6nL_Z_1HIN2-U83YhjlIUs94LpB49hvZaz1cI90kES7prCp4ko8k0Q=w64-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3mLNgl9k4p3im5f7o3BHSpUDYC9YJTXesdms4Z790OtdxXywrxJhAs1IwWR142Q1t6sq5w0uw-floAnX48Fuz-PbP14hhxP7BrBd9ol_8jmj8vkaWj-mFdDg6_tXAuBAD6CmP3CQ=w79-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0NAQSxA14dz7ZRV4uqATPcEUD9GOCPhN7aPLLeuZFERsMNo65SD9l1avdDVfSNCnblZRwKQUv4miXNk1I2vwfLt6adjpy35n22Dz-hzRX5B6MMy1_PtxPqiZOLIU8qncGx4_ulkQ=w45-h42-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2jlUk7bdn0ciJvR9YHauIKoM8lxzgR4a82EaFdzMXGJTL75T_zhTzoWxwC5Q8D5FyeuPgcK6Xbah1Ajmbxltw5p_09JPgJlcjhrscN0SDMi9LqngnfmqyVSzKRqR6Lrr-jtDPFDw=w128-h59-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2xFYCFaIkc1xkYFjiwTbxydDEJzxCf5FV8Fh8OMIGGZNrsSKIbNiHl2dzOPfZpuvdiMUz77XDWPA7YE2p1YhUXc28n0knTTKFU8yis3E3CnMbyIDunFmm_g7M6I6qTLptjbO9htw=w120-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2zaOoFbQzL6V1QG6IXDWvq12aUsP5rsevjoVT3lHquoB4dItOYy_LcW1cZ4u-ety7TAGoMVxB7HzDv7FxJQFZzKE_-INpDqjzM-ImX1QUbyNwCnYYmJe2qDuwAtAU04nMH_Y8lmg=w122-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1gQK5rNShz_oCedq0veBFp4xef4YK5MReI3iXLkCYHpPioa7UqecH8hUtmGCvV77e7OJ7KaxCeEAdkzqf-ojKXMYL7-foyhCDoX9p_5oG7izyzf9CAqSg2h03sBfPE_RXznQkT=w56-h39-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv33f8lglDeMvEqg2nTxQNIDTQYvovi_Ed9mNwu7pzIGycLjUBy2Bu0q4G25MpcMlJ2EUL1Qe6uPvvKSnhSSC07dXH277Uri9eLNCFUAXYrFiwYFKG-K24mKjm9gxYNDpUbcjVBR=w59-h40-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv25H47TJKYVSw06kVqj2MoCkt0FAYtpnKHFGTPPy1Gld2mCOA4M5y_Ebj8_y9Rdn61oUtQrEXOyOs2JhgZ1EtYhyghanNdGP9DmAPkdYg2sgvMsl02OSYMz0nHxQnmSklpRav5_QA=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1U3BFr7d2oVqvR27exVJvAOMVcOzhcYRl7E43q5o9T2bBU09zLwnEfjnkmPmLs6a5fwFUZ9qg8Y-DhYyb1aIi88weZg681s6p8iqjwF0Tt7c8iTolYdo38B_sIsqfXtumAxYLPDQ=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1LDzYA_zt9FYjKYSmbecS3Geu35sK9f1V_NuwgzCM_wzPpHvprQPNeCvEBzWf2r3Jrqyy3StoFnaxo_9xSMFuw8V74Z5VQhoARqk8kdYIa7l7CUjBNfJMsaDd-k-OZn0zAwxisdg=w271-h65-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0qTeaBHgfMA6oTRhm2umHRe7xQNsm1B4EuIg7_naZvnc_73u3cMpgJpcHr2s9JCSffMgj_lATwd4f5fnBLAr-fTOZP12bSho4yrXfMWP0LnPiFB_sgDzj3AaQe1TEFujJUMAl8=w34-h43-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0AvWDyY01kXLvgCdtlMgXOYGkcMIwzT9uFfzKvk2YzglSher93TFMZMGgXuIEfTzlaACBOpDh0RNj-iOwpUU0R1bMy0mmT6v72mAVTDAUYFA46rVDlxBOxdmkkXa6ijI-Fqc3p=w100-h113-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0UyD2RrkVP62J_gqYshYc1I7gOEXMKcWsQZrXFKPFnTOhZDcmz-InmZXBbRz2I9ZNTALP2IbjeWO2OFkU_wVxbrGykl0Z0Lt_Omkv-e209mBi0TlkMjv1tZSUzvjOEzgZxCj8plg=w100-h91-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1kLe-9Ge-2cSS10BTwv4g2c0gMLAtgGvfO6wiHmlJUqdGEbB6f_VHmZ-_RMaO8CSNjNOftknvBENYuCNnXgaz2SZvbLAT6pH0Y7pHnA0oBsXFsBlSyqoAk11Yu60dGQl3ew9kO=w100-h93-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3OiHjDts68yeYOYzhCuilw-6dqqdT8pPGVTmErBKwWrNrCBFl9sYqpCzIUfUJShb9eiq7slkb5jDyNeqCelbaLU9OMjLatwBCIFI7bbG0FF0MKjU7qHfhZm9hdg7ENTWghEavo=w128-h128-v0?authuser=0)

**FIGURE 15.**RAN slicing layer.
*Ran Layer Slicing:*RAN slicing is generally termed as the
sliced RAN infrastructure for enabling those applications and
services, which require different functionalities. It performs
the same function as the service layer performs in network
slicing. In the network slicing architecture (Figure 12), based
on the demand of the user, the service is offered to the
customer by using a virtual slice, which is being managed
and operated by the Network Function Layer (NFL). NFL
is also a part of the service layer. It deals with the network
function orchestration andmanages the life cycle of NFs [74].
It behaves like an end to end link that helps in meeting
various functions that are required for enabling the service on
a specific slice. NFL will chain the necessary NFs, based on
the performance metrics. These chained NFs are then stored
in a repository. The repository is like a storage block, which
stores the complete set of NFs. The created slices are also
stored in the repository for future usage. In 6G architecture,
the service slicing is accomplished by slicing the RAN into N
number of slices, as shown in Figure 15. Each RAN slice is
supported by specific intelligent cloud slice to enable specific
application slice.
6G networks will provide various new services that are
beyond eMBB, mMTC and uRLLC. In [62], the services
are classified as uHSLLC which deals with the extremely
high data rate of 1 Terabit/sec and very-low latency of less
than 1ms, uHDD for supporting the massive data require-
ments and uMUB for high-speed broadband services. In [61],
the enabling services are defined as COC for computational
accuracy, EDuRLLC for ensuring the spectrum flexibility
and availability for uRLLC and CAeC for providing eMBB
services that are agile in terms of network context. These ser-
vices will help in providing support to the upsurging applica-
tions. In a network, each of the above-stated services require
different functionalities and performancemetric. It is difficult
to effectively deploy each service within the same infrastruc-
ture. Thus RAN slicing will virtually slice the network into
different RANs, such that each virtual RAN can effectively
enable the specified service. Various novel techniques that are
being used for RAN slicing are briefed as under:
C. TACTILE INTERNET
Tactile internet provides a platform for enabling real-time
applications, which range from actuating robotics to haptic
communications including telesurgery, autonomous driving,
AR, VR, and XR. In the tactile enabled network, lower
latency is combined with enhanced reliability and security.
It is considered as the key enabler of haptic communication,
which incorporates the actual immersion of human being in
the virtual world empowered with the sense of touch and
physical interaction from a remote place. It integrates the
senses (touch) of the human beingwith an intelligent machine
and has revolutionized IoT networks.
The conventional network doesn’t support the transmission
of haptic data with traditional systems. Thus tactile internet
acts as the platform that provides support for the transfer
of haptic data. It includes the transfer of feelings, touch,
and motion through the network. In [75], [76], the author
has divided the tactile architecture into three different zones:
Master Zone, Network Zone and Controller Zone. Figure 16
shows the tactile internet-based architecture as an enabler of
haptic communication.
1) MASTER ZONE
It consists of a Human-System Interface (HSI), where the
haptic device converts the input from humans to the tactile
input with the help of coding techniques. Haptic devices
are the programmed device that permits the user to operate,
to touch, and to feel the remote things from bidirectional
haptic feedback through a haptic interface.
The haptic interface is of two types: Kinesthetic interfaces
and tactile interfaces [77]. The kinesthetic interface acts on
the basis of feedback which is related to force or movement.
Any change in the position of the device is only because of
this interface. Whereas, the tactile interface, acts on the basis
of feedback which is related to the sense of touch or feel. The
haptic devices have direct interaction with human skin and
stimulate the nerves so that a person can feel the distant thing.
Various new haptic devices are required to be developed so
that the insights of tactile internet can be truly realized.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3pcO3sUg4Y43lJIAjUSD0UvCX0GO_40w6qI_DJ8fmWfNAHpr3U38w2CdNqTuvSjLe5Ra6opTnQtsodUQY1RwHq8Z57l7KrKbbhtLPV7DCBLp_ibgsqgeYzpZJsGJHcKWhun8Vnag=w621-h231-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3qIuU0AUImdoGj8QUabuAE7GqsdALOkaDSVwa9SzI5cU30nhzzfogQL31v7P1-EmQWGbM2jXtMFwDgmpWwJFlpfIfSOKR_O4AK2Q1gJ4WOrPtL9PZaZQrMJ9pXIvVzrJF_39h7=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2hGeYALktE1B4O8gWGOCG72Wa7k6QLiug2sdGS3GW5zk3usno6wKZ4cnNQ1UNwHM6xFsvzvdyy-zpHCCN2AT6lQ98vA_bt6E9NlsbDtlTFn39qnCRvZkKOjdUh4H3IDVPeC7bjBg=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2X6a8z68Hptmy35X2BQ30r6NzQDdKIi4uiN2JI7RZ1L12Z4pokn34KilBILU7UPVxprwRs7pZ6khX1uTtK8FQhQj7sy80Uarw_xk4UBv-fw3_MZh2dBqe_hTXcx7UJboKsV2BQrQ=w68-h69-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1OUWgVhcCaZw3b7F6TX_zEyAeP0uO1fRuEqe7MIhjYpIPbYD9WmoKIstTPqzUcL5bTkOq-5ZA6BwUXWP885zlAr-Z5E9QZq1hogtdBb_8f1lZPu8k0R2avlU6OfYUqzA1MTI77=w106-h35-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3o_jXpq4KLQE1FWIg9gGHNj9h5x2hfI9g7yAsDv6zpxdeNmRxo6R7l19gwvqA7SyjqAI2WKGPqTwSt3uWi5FUB8VTqjSyqp310QKyu_kVTtoAyHWXT1aptSTQzn3zkqUe9zfhrSQ=w106-h35-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2PPHXO76RR491M34bZiaJAlDZ2Ta8ytBZ6K9XdtMswvhKpug_ncHrpcS4QRi90jdi2BRMFeqvXxcF3uBP-GP7XbBfYWq63h8LniLB1pM-nLTI9suy3de9ddjwnt-Bdrr4X3O-b5A=w141-h80-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2EBFHwkLYmGEDekua6cbtXxxmbWmVhW_G74UNpgx-U8KPPaQDSf43ILH0p2JOnxJdLbrq1smdz5UyOE3bfYBVOHEOq1--7EhxEdlsYe12PX80W9xOqe2Z3RfQabv1LesuW0Mmr=w256-h256-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1vuTXYCIan-mlwM9A522opz24tluuTY-5ra3whnDYsXtv-_v0x6a96soHG7n9x6E8ZUzCgFjVU3vuofA96_fydBRBfjVgJdM9xMEF5rgnxv5eUdZdfDS3AHWxzN7ei-RCqR7JchA=w94-h93-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3BBrEPmlBN_JFtpzfypt48gEsM53AOh_zGLH5-wQD29QCGUnqIoX_PxgMKNDtSQR28m4-N-944wHkAxWV6XonZBKmpSd0lEGtOIG4W7QTau7ynR674tj7OsD_U1nyEqo3Kt8Lu3A=w78-h80-v0?authuser=0)

**FIGURE 16.**Tactile internet-based architecture.
2) CONTROLLER ZONE
This zone incorporates a teleoperator part of haptic communi-
cation, which interacts with the objects that are at the remote
place. Any change in this zone is due to the command from
themaster zone. The haptic device in themaster zone converts
the human input into the tactile input. The tactile input in the
form of haptic data travels through the network-enabled with
tactile internet. Based on the haptic data, the required changes
will be made. The haptic feedback is a bidirectional control
link that helps in controlling the exchange of energy between
these two zones through the tactile internet-enabled network.
3) NETWORK ZONE
In the network zone, the access network is supported by
tactile internet which provides required functionalities for
carrying out haptic communication. This zone connects the
master zone with the controller zone. The traditional net-
works require a lot of modifications in terms of protocols
so that it can support virtual interactions. For providing the
real-time interactions, ultra-low latency and highly reliable
links are required. The total immersion of operators in the
virtual environment requires an exceptionally high data rate.
Thus, the handling of high data for high performance needs
an efficient network.
In 5G systems, uRLLC services are the enabler of lower
latency and highly reliable communication links. Tactile
internet is also based on the uRLLC service of 5G NR, where
latency and reliability are its critical aspects. Some algorithms
and techniques are put forward for improving system per-
formance. In [78], the author has discussed that reducing
Transmission Time Interval (TTI) and HARQ Round Trip
Time (RTT) will enhance the network capabilities by reduc-
ing latency and improving reliability. The author has used the
queueing model for studying the behavior of the Physical and
Mac layer that operates on the concept of dropping the packet
if the queuing delay exceeds the latency requirement. But,
it will result in reduced reliability of the network. Thus by
reducing the TTI and HARQ RTT, the time period for HARQ
transmissions is extended, which results in reduced queuing
delay and improved reliability. The short TTI is achieved
by increasing the SCS and reducing the number of OFDM
symbols in each slot. However, the reduced number of OFDM
symbols in a slot will result in the utilization of more RBs,
which indirectly increases the queuing effect. The queuing
effect further reduces the reliability of the link and can cause
jamming in the network. Thus, it is concluded that TTI and
HARQ RTT time reduction should be made wisely so that it
will not affect the system performance.
Tactile internet is itself very vast in terms of providing
services and enabling applications. Tactile internet has its
main advantage in enabling both haptic (deals with sense) and
non-haptic (deals with force) communication. It incorporates
almost each application field of automation. Various applica-
tions and challenges related to tactile internet are presented
in [79]
D. OPTICAL WIRELESS COMMUNICATION (OWC)
In the future wireless networks, RF communications are
being replaced by OWC. It includes the frequency bands of
Infrared, visible light, and ultraviolet radiation. Among these
three, OWC generally operates on the visible light band for
data transfer. The type of communication through the visible
light spectrum is termed as VLC. In VLC, visible light is used
to offer both illumination and communication, along with
energy harvesting. It provides an alternative for providing
faster data rates to the indoor user with the help of LEDs.
It uses visible light that is Terahertz (THz) bands for transfer-
ring information which does not have any harmful impact on
human health and thus promotes green communication [80].
The upsurging applications of the 6G network will require
extremely high data rates (∼ in Tb/s). Such a huge demand for
data rates can be fulfilled by extending the frequency range
of wireless networks. Presently, in 5G NR, the mmWaves
(up to 100GHz) are expected to be employed. These high
frequencies are associated with various looses that are being
compensated by using the technique of narrow beamform-
ing. The frequencies above 100 GHz are expected to be
utilized in 6G/beyond 5G networks. The frequency spectrum
between 100-300GHz is defined to be the sub-THz band and
300GHz to 3THz as the THz bands [30]. However, the opti-
cal band/visible light band ranges from 430-730THz. THz
communications are extremely secure because these com-
munications use narrow beam and small duration of pluses
for data transfer which reduces the probability of attack.
The THz frequencies are non-ionizing and have less thermal
hazards than RF radiations. These frequencies have a very
less harmful effect on the health of human beings.
E. DYNAMIC MULTIPLE ACCESS TECHNIQUES
6G networks will provide a platform for AI-based applica-
tions and thus require a completely new framework with
AI-based protocols and adaptable multiple access techniques.
As it is already stated that 6G will integrate all the network
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2GndXqpayROqZxQfDcUZfxg0P4NtMGxQlEDaw6FbYUlbyuitJReURTu0ga8JebFSF4JBJ3hqfuKjYwMh5WcW4fF_Ggf9UQpNoJyhmotidWLKdunpSYXg3RpVmXIDFM13c6M6Ab=w321-h275-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv35Cph2rpOl8nprO7egIl71nYlIHehC2qVErkbSbGzVJP3cvdnAahxnUnsAIGM8mEn57bAuQJhMkiXXOgIaeaJD07d4_hJteTSByHdeXq5TKUsx8inWjJVz9e7yA1WjuLu6NNKoSA=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0MYP9zfpxsx06vrHelITgmDrThsVW3SHJ_NsSFcYELFTXCEqMGjQlcPpi8OlLJsMkHqDtqJblpypx6eIg2DTFIOQEsKdBdC1D-0Iyd0E6QdxvIVt0F7C_n50-PtrGBRV7kjsQwvQ=w241-h261-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0M2OSkqr1A2-p3pxLVYEHCN1dZdqsLec0wiw9QMgtm6X7XJ8Sd_yhz35srHOLsQnjpHr4dvVUezRvxwFtF45EAHPC6OqaXAzw5QabDhugKoxNdKHhvRKyaeFFoNJkX-tdnZK5aVA=w241-h257-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv052x15aP1HZddaXsxbbeQHcgMDqQwIqsp0C9OMH9yarb5rZ3d6SXs7Kwjkn-3ZXXh01AsRmGwJxgIiqiDtQE3R7JvW4QdWNISrqpxuqXcSLKtnBBWt0aHzitzVdz5AdDzcVNyrBA=w377-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1Ce9UHozXsZDBJqS0pjF08VXp-dHhjnyW8PCqUEGH4Lk1cZls9JyTNsAupv0H_km22CLcS1Dglr2K-me5N9KTAH3XWtQWHFnKVTiljMhhP04l2ni0V1MzpIfzrFbZ2V0rcpjFy=w65-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0WKNLotnOUVL-jLCp7AjNE_nV5ATptGOW_lvzW4ZYqMfKM6dR2f543szRkIUDvs0PN1mRs2G6LYXUDoGQqfi4_9rDdYAnocadrb2-CnGmC_1v6P0AG_szik_hBP8cc15XxmNaQKQ=w37-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2ohwFDqlx4L48NimmAQteANYxhPLLP0gjJz07wKZwHY3qbgRVmB76JNxw2kD1UsjDErwOEZb8-O0jmJgk8VX-zZ26jBPoAZkIev9ByADuv35fjl1LyO666xFFz-Q4u77zKVo2gzw=w39-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3J4LEgkU4ISMBXbQZe_9pNmxwDw_3CeSlw-8d9JprTjnLdRoRmEf4_tHOygQja3fRskkrhlpzcmYmYmG0f-Uls_0UkG5vZ2oTRPMS0JYTCpDaTa_J5TX9TTUhPiDdNzKGD5Jy3MA=w65-h33-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Xi6K1h0qCYTznU_3QWcr1_8NPoOU4tI0bIAc24Q057Mw9QaYx06H4KCoRWc3OaefhoU5llBVGuhST2O86jKWj2HXWHcPm7pWt-ctsMAwtold5PmGtchzuoWUiOaN6JxwE12DMhw=w44-h50-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0D86pTP3i_UaoTAZS3NWQOedgg2hKmNsvKc6F-sFnFp_8xCA4j7mrJ17Cgpechn9lDB-tkXKBOI-Pbbt5WTzrnp5QlVz45wTv94qUk7dsPfNDOhPtqp1mE-tCBbBsNWPKBggl24w=w131-h46-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1CxewtZolGM9jZUBqA0UPMEHvAB4p92xIqz5F6SlYv8VWtwrlLEKO3wRmQtj6HU7Yw8isrg3cSknLY3V1vbr9MTbm30pq73VY9SiSED5pqM2wp5nSJAFtAo7yOsoDHou2IN-PA-w=w43-h47-v0?authuser=0)

domains including terrestrial network, airborne network,
spaceborne network and underwater network. The collabora-
tion of these networks will require a highly flexible and adapt-
able system. A new framework of protocols is mandatory that
can adapt themselves according to the channel conditions.
It requires several dynamicmechanisms for providing smooth
handover in different mobility patterns of the 6G network.
Thus, it becomes essential to develop novel AI-based proto-
cols for providing access, handover, and authentication.
In [81], the author has reviewed various multiple access
techniques for VLC. Among all the conventional techniques
of multiple access, the NOMA ensures high system through-
puts and gains. For magnifying its performance in VLC,
the transmission angles and receiver’s field of view are tuned
by adding MIMO to NOMA. MIMO based NOMA further
increases the system throughput and its spectral efficiency.
However, several challenges like LED non-linearity, imper-
fect Successive Interference Cancelation (SIC) and imprecise
Channel State Information (CSI) can affect the performance
of NOMA based VLC system and thus requires novel tech-
niques to be proposed. In [82], an extended technique named
as Delta Orthogonal Multiple Access (D-OMA) technique is
discussed for providing massive access in 6G, with improved
outage capacity than NOMA. This technique can signif-
icantly help in boosting the required spectrum efficiency
gain for 6G network but possess several implementation
issues. These issues include power allocation among D-OMA
devices, effective SIC and selection of cluster size. In [65],
Orbital Angular Momentum (OAM) based multiplexing is
discussed as one of the potential key technology for the 6G
network OAM based access technique is advantageous for
fulfilling the required demand of high spectral efficiency and
high capacity with enhanced reliability.
In [83], a Rank based access technique is used for provid-
ing access to the user based on mobility. Pedestrian users are
assigned as Rank I, mobile users with a medium speed of less
than 30 Km/h are assigned as Rank II and the high-speed
mobile users are assigned with Rank III. It is assumed that
the user of group Rank I are highly susceptible to the secu-
rity attack because these users are low mobility users and
are under the influence of attack for an extended period of
time than the other two cases. A proper access technique is
provided to the user under each rank. The low mobile user of
Rank I is provided with NOMA so that reliability and security
can be ensured. The users under Rank II are medium velocity
user and are assigned with Hybrid access (OMA+NOMA).
Highly mobile users under Rank III are assigned with OMA
as the multiple access technique.
The Rank based Hybrid access technique is helpful for
enhancing the QoS of the vehicular user. The next-generation
networks are expected to use these types of Hybrid Multiple
Access (Hybrid MA) techniques so that the performance
of the system can be improved by the effective utilization
of available resources [84]. By grouping the users into dif-
ferent ranks on the basis of different parameters, as shown
**FIGURE 17.**Rank based hybrid access technique.
in Figure 17, the Hybrid MA technique is employed for pro-
viding access as per the user’s requirement in 6G networks.
F. BACKHAUL NETWORKS
With the emerging technologies and services that are being
promised by 6G network, there is a requirement of feasible
backhaul network. It is essential that the backhaul network
must be sufficient enough tomeet the requirement of capacity,
latency, cost efficiency, availability, energy and long-distance
reachability. With the exponential increase in the demand of
bandwidth, further improvement in present backhaul network
is an important requirement. Passive Optical Network (PON)
technologies are being deployed widely nowadays, for real-
izing majority of the networks. PONs are point to multipoint
networks which includes an Optical Line Terminal (OLT) that
acts as a central station and connects a number of Optical Net-
work Units (ONUs) through an optical splitter. OLT will per-
form downstream transmissions by sending modulated data
(on specific bandwidth) to the optical distribution network.
The optical splitter then splits the data signals into multiple
ONUs. The ONU receives the signal and after demodulation,
signal is transferred to the wireless frontend. The ONUs are
also responsible for the collection of upstream data, upstream
wavelength assignment and upstream data transmissions to
the remote node that is OLT.
In [85], the author has focused on Hybrid optical-wireless
networks as an optical backhaul for the next generation
networks. The optical networks are advantageous for large
bandwidth capacity but requires a lot of infrastructure for
long transmissions. On the other hand, wireless access net-
works can provide flexibility with low infrastructure require-
ments, but cannot handle high bandwidth demand. Thus,
by collaborating the features of both the technologies, hybrid
optical-wireless networks are proposed as an optimal solu-
tion. The hybrid networks are capable of providing the
requirement of high bandwidth and high mobility. In this
paper, the author has suggested an architecture of hybrid opti-
cal wireless network using Time and Wavelength Division
Multiplexing PON (TWDM-PON) as an optical backhauling
network. Likewise, a lot of research is required for the devel-
opment of efficient backhaul network that can effectivity
support the growing demand of the users.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2omHhQKKVUGbzCHdseN06qt9_aSgWh200fo-pnHNqSbY0GbVeGYKJCbwz4mjQGvsjRswvsizf_I4rPKnVw5eA706Lx2qR93ksjWe2_n3-IKPdo3LFZVs4jzb5hMZc3JjTreUGZ=w333-h166-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv33MCqY32D68kINIGrfIPilAZTfuSBTcYjxXT7AggC5ctTn2LnRNoOKMw5myoqCO_nrsmePGKfeu4awmV0fUOEZxZiOajJpAttpJoyCwL5sVf_D_AVa5IHt35wanWudfxci9VkLEg=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv22v07hWhA3NX7HirR1-3v3vy6b4ASMEHPo1CWwesLNO2UUSQp6Hfm6FFxw0AIUyHZzyqvoRpZvCfUxTU489kDIxnqGluri2Vl58Gi8CgtDSSA1sAZVkmwxDhzCzumbLMukPF70SA=w117-h57-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3POetndbfgjyTeUleNNjpXHz4E_XP498LxN5gD2758UkpFc3ui4Y5TjBoJ07iaacGJ9JHssCH7n49H3Duof5yZhR-oLaV9a4pc2T345RNHULKlr2aecIyOj8kpgxKwHS8TgMLkUA=w213-h127-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv17vwOEEhWtdx9yq8UEGTO46mJ3eg8ySZhqbmSeP-VRMvI4LW1DcFKCs4dYH89dxdzehIP4l4P93QevjXwPS_FTTrQ-WhqEIXIlba0u-eB-PUUyiBeV8Z5sfU6-X3VrcypLqlMU8w=w213-h127-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2BaE2701L75uHKv8jxouU4aH7CqbZSnaqun9cjdJFEoxFsNAkkdsHxzMbyeWsl2mcXZlWBAw-oObpYY8equxCVepgJFx9_vvxSqwJOjgnTElGid2uFeOty4kUVcx3Uxd_41IFp=w107-h64-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0mgmxVwiNzADpvAIqp_9t0JsRQVIu6ICTLx6CsJJ19vtikEG7JZ6W6QnRbubAQKx2-h2cublJljo1paSykfj7zOBQAXyWxn69ySRyWi3okFFTr2vmpbr4aFNK9BltMfa6esm1j8A=w463-h72-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2Y2Ms4v4fMeBJnNzeN-BrIdPTO72CQxG4asRolSuhfhkVrplQAiKbpKIiWBuEgIaRGi3H6hKrBzFVLSpVqaRB9rfCI9OwroAmZ94nDuG3b9iyMK7gf-0p5hC8WIoHIkQCfqCkcgg=w258-h64-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0h4LsCrEVinEvmv74-wPfbml9J2LAoAM3Gy2QlZYIsHES17lqRPQZ7PD0v4VlRdDLBSsT9Z6sXmashs0AZ9P4B7kNGzoUk-g8q6sSXUJisPtTdjsA0j8VSWrD5m7_9viJPmBUcew=w452-h62-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2c67PuaLsoJVkQMkoDDpECTXF36jFmK02ExPCQT3pSkbGEwmHn38_m9u7mR06jyJMSqPL5WJ-NSdHlBkvQujMBXnVUHAQOPwl6V4X9v-vhwVh-utWIiWv4SXqJ6hpla7o-7Bj2Fw=w256-h241-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv07_J3ki1FsYc2PJ8EbqtiXeJSBiSVFj1JDjoiHkdLKfmz2rznsCwu4unmumzJ4yXRFhLeOc53GrWtyXPYR5CetH2G-zdb_fJforatQ544H93j-g30Y0h2LYMBsB85H8xUrrZyRNA=w256-h242-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1srpk6fl4bsVfumQEaQC8IZ5yffgoKesPdwCCI3njn5mT6N9PCBDU1Lwz88be_Wi1nexJAYPbObTgOhDAN8z-J4mk5RtnjxzS0NVH5rF0aUjK5VPyR9nVA90aRNmjUEbbDpCRNIA=w256-h242-v0?authuser=0)

**FIGURE 18.**Application slicing layer.
G. ENERGY EFFICIENT TECHNIQUES
Massive connectivity of smart devices and the requirement
of high data rates have increased the energy consumption
levels. Various new applications like AR, VR, XR, Tactile
applications, etc. require high data rates and high battery
capabilities, which makes energy efficiency a critical issue
of next-generation wireless systems. Various energy-efficient
algorithms and techniques are required to be implemented
so that the power utilization can be optimized and green
communication will be promoted.
In [86], an energy-efficient scheme referred to as Energy-
Efficient Adaptive Resource Block Allocation with Low
Complexity (E2ARC) is implemented for adaptively allo-
cating resources to the user. The scheme makes the system
energy efficient by improving the throughput and reducing
the power consumption. Along with it, the scheme is helpful
in ensuring the extended battery life of the system. In [87],
a Zonal Based Green algorithm (ZBGreen) is introduced
for determining the energy consumed during the transfer
of data from one transmitter to the number of receivers
present in different zones. It is assumed that the increased
distance between the transmitter and the receiver increases
the required transmission power and battery life time for
carrying out communication. When the transmitter fails to
achieve the target rates, it will coordinate with relay. The relay
simply amplifies the signal and reduces the transmission time.
The ZBGreen algorithm thus extends the battery lifetime of
the PT by up to 46.28%.
Therefore the schemes like E2ARC and ZBGreen helps to
promote green communication and extending battery life in
the next-generation wireless network. At Last, RAN slicing
is performed on the basis of the demanded application. Dif-
ferent slices of RAN operates on different technologies for
ensuring the services of 6G. Each RAN slice is connected
with the intelligent virtual cloud for enabling various appli-
cations of the 6G network.
*Application Slicing:*Application Slicing is similar to
the business layer in network slicing. It provides sup-
port to numerous applications like haptic communication,
telesurgery, autonomous vehicle, AR, VR, IIoT, holographic
imaging, IoV, U2X and IoR as shown in Figure 18. In Appli-
cation slicing layers, N number of application slices are
formed based on the different types of applications. These
applications differ from one another in terms of performance
and QoS requirements. The layer collects all the details about
the demanded application and encodes it in the form of per-
formance metrics. These metrics will include requested QoS,
latency requirements, Packet Error Rate (PER) and required
bandwidth. At the RAN Slicing layer, based on the perfor-
mance metrics, a slice is selected from the already present
slices, stored in the repository. If in any case, the required
RAN slice is not present, then a new RAN slice is generated
by NFL.
The Slicing architecture of 6G opens up various new appli-
cations that were dormant previously. Some of the revolu-
tionary applications and services enabled by 6G network are
briefed as under:
H. HAPTIC COMMUNICATION
Haptic deals with the human sense of touch. Haptic com-
munication generally includes the control and management
of the object from the distant place by using the sense of
touch. Haptic communication also includes audiovisual com-
munications. It provides an environment where a user can
experience the actual immersion of the digital world with the
real world for carrying out various tasks. These communi-
cations will enable the physical interaction of the user with
digital devices that are placed remotely. In [77], Telepresence
and Teleaction (TPTA) are considered as the main target of
haptic communication. TPTA include the presence of a user
in the remote environment without being there. The system
that can enable these communications is generally referred to
as Telehaptic systems. These systems include various tech-
nologies that are capable of providing a scenario to the user,
which deals with the ability of a person to feel something
from a remote place.
Telehaptic systems consist of two main components,
Human system Interface (HSI) and a teleoperator (gener-
ally digital device/machine). In between these two com-
ponents, there exist a two-way communication channel,
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1BtS9u4owBn-6fCYD20EO9uv1NTsJU8gDUM7ThdEs1oJk-9fNivvkTDO1eVMKTzoTcqkV6uBLlSdihmAX0DXMHZFfSzPU4cSuFk0fFJ1NhfdYU6V7jov6KJf9v0JZO4HPyQ0Pg=w657-h201-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1Nt4TdjwgCF5wcLMbsAQfvJjj7aqnUNl0BLL7YiPlxckWdkAGoXD6gbWINmRddmm5R9l3uUOWsI6Or3leAirvXrzrgVM3qK636wx0CHMkCGlnW1U2Hm9dGq8KhMI0kqTu-YvYLiw=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2z8pes2nvndIBF3gffATaOs8KRDomUu326cy0lff69MPzixKp61c8ojbnIsLjAv3AUUyL5Y3ZP6bFKZZjRtC85iKFyCJRcx9pSoIcPVnTMC4-KtN7wPlhtl519iA83v-1L0dPU=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3uaW2SwEtDAfP05MYe1o8336FXmRUOi7Zd1FC-3Qv17PdMaq7f4NeFNzatrMlZ0U6rs_A2rKCRYQOX0J4W0zIPWRbyBLUxR8GrP4k3w0pnT96Hna9QAFJq2IuoYcsZJh5KGTtB=w68-h68-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3PEJq7slREFV9YF2hasyuZsi0dPSKr8p6Zv3IYJrSVzHzt5LneFBHh0nmVI8oTB7a8mhCP3CeJtPLlTI0nlJEzDlLyOibcEB2wQelUGUAZSypIuaOM-dyU4DRGm7g72sKHbGI3wg=w106-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3Kr-N34Npbs9Nh7oE-PM11xOHolA6eaSHAL0S_KIGgMg7I5csFRADfxdGpXNPczfpChT_ETyp13KhomO-XRzTi37R3vKTJkUkNASbuuXXj5zEnI_jHyVTs-rzn_ko8lSjTv-oljA=w106-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3e0ltVGeoT4L44p6wqZ16pRLXuGf895Mpvni4678IlmMFVAXp1q3_ikDOQmeTHMNo9Msqft_snTKq5qPY2Xpb_d6FCvKxjodKZKkWD3TwaLgJiipia0lxsiRuw-QEv-IWpLabWBQ=w57-h35-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv19vgvZZ22CPwgUTLspdmDbwbQuV7oykXgZtbBzJwfqtkxIpddt9aS0UzoHIXckhayy7I_3FndMfdpixuj1bj5K-xe5bcpGGQZvluZvQ6zawR-7lD1l_0NZluEeR2j7wHNxEcRfNQ=w57-h35-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3yJRB51wkdF6ooGUxApKS3yxH5nqtkdvwfDpeO7SgspEaFl-taMxtOK03OO67r_7kJAcfVXmvbPGPWkIJgxNPGCNUuEfrz4eIE0FOcvwnw3w7ax_PsLp5zTzyhEyuqoSQAKmBVUw=w141-h79-v0?authuser=0)

**FIGURE 19.**Telehaptic system.
as in Figure 19. At the user end, there is a haptic interface that
contains sensors and the operator/human who will interact
with these sensors. Each movement (in terms of velocity
and position) of the operator is sensed by the sensors and
is transmitted as the motion data to the teleoperator through
the communication channel. As a result, any action at the
remote digital device can be taken. These actions will include
changing the position and direction of an object, telesurgery,
teleoperations, etc.
Haptic links require very low latency of less than 1 ms
with the least packet loss which is necessary for the reliability
of the system. The stability of the network and communica-
tion link is of significant concern in haptic communication.
Even small delay or data loss in the network can hamper
the quality of the task or service [88]. Tactile internet is
the key enabler of haptic communication. In this section,
Figure 19 shows the interaction of humans with telerobots,
teledriving, and telesurgery. Here the HSI is connected to
teleoperators through a two-way communication link. Haptic
communication is facing several challenges related to latency,
reliability, stability, hardware, and security. Various novel
applications enabled by haptic communication are mentioned
below:
1) TELESURGEY
Telesurgery eliminates the barrier of distance in the absence
of a surgeon and can save many lives. Robotics in medical
science has already improved the quality of treatments by
providing modified machines and devices that can operate
more effectively than the previous systems. In case of serious
accidents, if the surgeon is in some other country, then with
the help of the telesurgery feature provided by haptic com-
munication, the patient can be operated from distant places
also. In [89], an architecture is presented for enabling the
telesurgery with the help of tactile internet. It is concluded
in this paper that low latency, less reliability, high packet
loss can lead to the failure of these systems. Telesurgery is
carried out by operating surgery on the virtual body image of
the patient, where the surgeon can touch and feel the injured
muscles and operate it more effectively, even from a remote
place. These kinds of surgeries will require very low latency
(less than 1ms) and high reliability (99.999%) of the system,
which can be provided only through haptic technology.
2) TELEROBOTICS
Industry 4.0, the fourth industrial revolution, which generally
includes digitalization and automation. It includes smartman-
ufacturing where, with the help of robots, multiple functions
can be performed. Telerobotics is very similar to smart man-
ufacturing, with slight modification in the control system.
In industries, Telerobotics controls the manufacturing units
or industrial robots from remote places. It helps in operating
any machine or instrument from a distant place by the pro-
fessional and saves both time and money. It is also helpful
in smart home automation for operating domestic robots and
carrying out household activities from distant places. Teler-
obotics has its application in health care also, where medical
instruments or robots are controlled from the distant place.
3) TELEDRIVING
Vehicle to everything communication lays out the way to
autonomous driving, where various sensors and actuators
interact with each other for driving a vehicle autonomously.
But any failure in the functioning of any sensor or actuator
due to weather conditions may lead to severe accidents. Dur-
ing any sensor failure, human interaction is required so that
the best decision can be taken in time. Teledriving means
to drive and controlling the operations of the vehicle from
a remote place. It is helpful in the absence of driver where
any driver from distance place feel the virtual environment of
the road and take necessary decisions according to the traffic
conditions.
I. HOLOGRAPHIC IMAGING
Holographic Imaging produces the holographic view of the
remote place. The holographic view contains several holo-
graphic images that are projected in the form of a 3D
hologram. For producing these images, a large number of
cameras are used. These cameras operate on a very high data
rate in the order of terabits per second. Nowadays, Holo-
graphic imaging is combined with telepresence, which will
be helpful in enabling the interaction of human beings with
the things that are at the remote place [90]. It enables the
actual immersion of human beings into a distant environment
and provides a platform for 3D video conferencing with
a real-time 3D image of the person present at the remote
place.
In conventional holographic communication, several cam-
eras have been used for capturing the image of an indi-
vidual and its surrounding objects. The images are then
compressed and transferred through the communication
channel. At the other end, the received images are decom-
pressed and projected with the help of laser beams. In 6G,
along with image transfer, motion and audio data will
also be transmitted. These types of transmissions require
high data rates and high computational power. Holographic
imaging will help to enable real-time interactions in future
networks by providing the hologram views for haptic
communication.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2pAXPnc7ILkt1KCEEJvcwcrtX291t76Vpjcrc6w-0CDpvfTMTK4xcbpFtbCvm5YytJUIWOCEbNaFPss-5OkMeKezkdHCavwkKrMxFdDpPhRF-iXFegrq_6o241qCmvzjDCkNt5=w321-h160-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0y5jHLZTP1WQSTP-o6Lu8ci1YqOaF5m1rwZkbyrkm6EOLC9bZAgfAffV-Gcvrg4vW4WyA4n0ck5vLgCq6Kr3M20VaFjU5Rn4TeFnRoXP34Io25Z_nMwYiK4OwCCGCntrDVkgou=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2A7Gg55II7D11x7oSHxF7o7TGcXr9LNe0o_hkULNyE-IJbKhPzi2jCvZ33MXK5W1KdFrzuDubOUlmV9fAkE5juCzASEAOzK3HNjqSGWXTZ1YccgTvqsikx-SPXSLS8is4VzB744Q=w256-h256-v0?authuser=0)

**FIGURE 20.**Zone-Based Green (ZBGreen) Algorithms.
J. LOW POWER CONSUMPTION
6G networks are expected to provide high performance with
low power consumption and better efficiency. In the coming
years, the user traffic will be very high with the massive
number of connected users. New-sprung applications will
consume high power for their operation. Thus, power opti-
mization is foremost essential. It is required to implement var-
ious new techniques that can optimize the power consumption
level of the devices and enhance the energy efficiency of the
network. Techniques like E2ARC will help in optimizing the
power consumption level of devices [86].
In E2ARC, the Resource blocks are adaptively allocated
to the user on the basis of demand and thus optimize the
power consumption level. Previously, in 5G networks, spec-
trum sharing has been promoted for effectively utilizing the
available spectrum and increasing the spectrum efficiency.
D2D and relaying have helped in optimizing power consump-
tion by offloading the dense network demand. In 6G, several
adaptive techniques must be adopted for ensuring low power
consumption. Various AI based schemes and algorithms are
required to be employed that will be low cost and less power
consuming.
K. HIGH BATTERY LIFE
The limited battery life of devices puts a barrier in adopting
modern applications. 6G networks are expected to facilitate
an assorted range of new applications. Thus the researchers
have to focus on enhancing the battery life of the devices
so that with one-time charging, the device can sustain up to
one week. Enhanced battery life will also make the network
energy efficient. A technique like ZBGreen helps in extend-
ing the battery life of the device by deploying a secondary
transmitter for a remote device [87]. In ZBGreen, a spec-
trum sharing based network is considered with a primary
transmitter that can form multiple D2D pairs with different
receivers distributed around it in different zones. These zones
are formed on the basis of distance between the receivers
and the transmitter as shown in Figure 20. Various primary
receivers (PR1, PR2, PR3, PR4, and PR5) are distributed in
different zones (Z1, Z2, Z3, Z4, and Z5) around one primary
transmitter (PT). Secondary Transmitters (ST) (acting as a
relay) are also considered. These STs will transmit in coop-
eration with the PT for fulfilling the target rates.
The Increasing density of users intensifies the require-
ment of transmission power, which further adds up with
the successive zones. Thus the PT finally cooperates with
the ST for maximizing the target rate and serves secondary
receiver with the demanded application. ZBGreen improves
the energy efficiency of the system and helps in optimizing
power. Further, it also keeps a track on energy consumed by
devices in different zones. The energy consumed while file
transfer for ‘j’ application from PT to the ‘p PRs’ in zone ‘k’
is given by:
*E p consumed(p,j)*=
*ETbatteryT k p,j*
3600*Wh*(9)
where,*T kp,j*is the transmission time in zone k and*ETbattery*is the battery consumption by PT in watt-hour (Wh). The
energy consumedwill affect the battery lifetime of the device,
which is equivalent to the current drawn from the battery. The
battery lifetime of PT for serving ‘j’ application to ‘p PRs’ in
‘k’ zone is given by the equation below:
*L k,j b*=
*C capacity battery*
*Ck PT ,j*
∗ 0.7(in hours)
where*Ck PT ,j*is the total amount of drawn current for serving
‘j’ application to ‘p PRs’ in zone ‘k’,*C capacity battery*is the total
battery available at the PT and the term 0.7 will include the
external factors.
The ZBGreen algorithm is helpful in enhancing the battery
lifetime of the PT to 46.28%. Similarly, several potential
techniques and algorithms are required to be developed for
extending the battery lifetime of the devices. Innovative tech-
niques based on harvesting solar energy, utilizing radio waves
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv181zxtwtCe0KAxCD6stvy_QQefT96zOQBt8dH0EE49JOSLXv-tRa1l0gW16v0LUJU6x9AldTDOPudc8TuoGWQIESqzROHg8TgMGXxkO9vAN0sHBf7g67grr6QcK4RF5PdE2FPS=w581-h230-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3BlILIqDp_asI1MKt9wY6dJIigDDpqW81hhgLlRL2CVlsR9jmpuuEmOu3Q8-_Ks-mg4hhYAaupRX40YCGsfpjl207u_IQK6Qu_OVyF5OA92WBKMsvtuAOZJ2e6EUu68XcLL75VbA=w188-h32-v0?authuser=0)

and laser beams for device charging must be designed. Edge
computing is another technique that can also help in enhanc-
ing the battery life of devices. It reduces the computation time
and provide enhanced services at the device’s edge.
L. AUGMENTED REALITY (AR), VIRTUAL REALITY (VR),
AND MIXED REALITY (MR)
AR, VR, and MR are the critical applications of the next-
generation system. VR comprises of complete immersion of
the user in the artificial world or the digital world. 360◦ video streaming is an example of VR. AR deals with the employ-
ment of digital objects in real-world scenarios. Google Glass
is an AR-based headset that will display digital content on
a small screen. Moreover, MR anchors the real world with
the virtual world. These technologies will require high data
rates for uninterrupted services, which can be achieved with
the help of terahertz frequencies or visible light bands. In 6G,
AR, VR, and MR will become the critical enabler of haptic
technology. VR with haptic technology will help in generat-
ing virtual environments of the remote place. It will produce
an immersive environment where a person can feel the things
that are virtually generated. AR combined with haptic com-
munication will help in carrying out various operations from
the distant place.
M. INTERNET OF EVERYTHING (IOE)
IoE is an extension of IoT, which will intelligently connect
the persons, physical objects, processes, and data. IoE will be
more complex with a large number of devices and humans
connected to each other. It is based on the concept that
everything surrounding us is intelligent. It is an autonomous
and seamless coordination of a large number of comput-
ing devices. IoE includes various well-known applications
like the Internet of Vehicles (IoV), Unmanned Aerial Vehi-
cle (UAV) to everything, and the Internet of Robots (IoR),
etc. These applications are discussed in detail as follow:
1) INTERNET OF VEHICLES (IOV) OR VEHICLE TO
EVERYTHING (V2X)
It refers to the connection between two vehicles and vehicles
to the surrounding environment. It will assist the real-time
traffic management for facilitating autonomous driving and
intelligent transportation system. The real-time management
of traffic requires enormous data collection and accurate
decision making. 6G will incorporate Edge AI for providing
advanced computing techniques. The information about the
road activities is collected on the edge nodes of the net-
work and based on the collected data, specific tasks will
be performed. However, the increasing number of vehicles
may result in overloading of edge nodes that can hamper the
performance of the system. In [72], the author has focused
on offloading the collected data from the overloaded edge
node to the idle node. A Computation Offloading Method
for IoV (CoV) is proposed for appropriate determination
of destination node with optimized offloading delay and
cost. In order to realize these objectives of optimization,
an algorithm named as strength pareto evolutionary algo-
rithm 2 is adapted. It is noted that CoV can provide a fair
distribution of load and helps in better utilization of resources
with very less wastage.
2) UAV TO EVERYTHING (U2X)
U2X is a collaborated term of the internet of UAV with wire-
less network. The networking of UAV to everything relies on
three communication modes: UAV to UAV, UAV to device
and UAV to network. A UAV can switch from one communi-
cation mode to another based on the location and networking
environment. UAV to UAV is beneficial for broadcasting
data in various directions. UAV to device mode provides an
offloading option in case of low latency applications. UAV
to network mode can benefit the network by providing a
high data rate and reducing transmission delay [91]. U2X
is an example of an airborne network that integrates the
terrestrial network. It extends the capabilities of 6G network
by providing access to the inaccessible places.
3) INTERNET OF ROBOTS (IOR)
It will integrate autonomous robots with IoT. The IoR will
interconnect sensors and actuators with the network. Here
autonomous machines will collect data from sensors and
perform several tasks based on the gathered information.
Robotics and automation have revolutionized the field of
manufacturing and processing in Industry 4.0 but in 6G, it will
be combined with AI. The combination of AI with robotics
will help in automating the tasks outside the factories that
are in the surrounding environment. AI will improve the
learning capability and accurate decision-making feature of
robots in real-time applications. Briefly, the IoR will ensure
an autonomous society of smart robots in future networks that
will make human life much easier.
In short, Network slicing has its relevance in 6G/beyond
5G networks also. It lays out a manifesto for enabling vari-
ous new services. In Network slicing based 6G architecture,
Application Slicing works on the differentiation of the slices
on the basis of demanded services and requirements. For
providing support to the specific Application Slice, RAN
slicing is made functional by connecting necessary net-
work functions according to the requirement. Cloud slicing
provides cloud services to the virtual resource mapping to
the demanded service. The intelligent cloud layer controls
and manages the resource allocation for ensuring automa-
tion services. Figure 21 shows some of the enabling slices
in 6G architecture. Different network slices enable different
applications.
The Haptic communication slice, utilizes the Tactile
empowered RAN network and AI-based intelligent cloud for
enabling haptic technology at the user end. Haptic communi-
cation has various requirements in terms of latency and relia-
bility that can be imparted only by operating it on a dedicated
slice. Applications based on AR, VR, UHD streaming, etc.
required ultra-broadband services and hence required RAN
slice that is empowered with mobile broadband services.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv26lAvyCWNKE6sP-L9INl48-WiHyG3-88eQLJI21wLxZWQYUbN8HUBdkNDlFAJnBo9EopUvM_gvMjy6gTUBY2uaMdF1ejZTXTouAzk-TgcmG0jQYIJcoK0LnMGLuFq-Gg9W_iO2Ew=w188-h32-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv06Msf5O9iG-qLxWB_WIBfihNsbECVx8HfgmvWj_MOes-V8zwvjaZghd8OTkhi4TkX0mGPm3CRYT3eJOnpZ6xmM0iDgZR6ol49eMSO0xA6RLGRAs4qoDzEugV7WVYz7WZW9JvvNzA=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3zPaixF1A4bUUySdearVLPrXgU7nNEBjB9zNpDC3xOQOjvwIJP7z6cte4UCdEciy3uLKNU_uRcEkZVmQAFNzTYsl2KS9W0AWHj8YfG6Ea9iFga6bCxm8NpgfdbrTL5KGVGHW9n=w89-h89-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv055A3Hq9o4DiR9nAjJeC99It8D9IUyLJZKkMvOauyEDBDa1sqouNm2ZjaYZ1cU82UwrEy52IXmJzGa8eU7tUBvoCaC9T5dvviM1M1a7LZk5No5N_fQMAVL-RUarpf73EeMqxeUyQ=w89-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0yCOFRCXms8Bq1Zz6gRmtgygEhsdopPapBk8fxDs0aBQ7EJkBxtCj_y7BhASs-ICRDAJkI4rZgxEOb8ebI7zGf616LFsbiuBZatAkTKEFYqWCOG8V4CKPzucSGO-9_zS-lNmiCoQ=w89-h38-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3e0JUaqYSWyA2X99tkANx_8inb3WjKMOkrcEwWXFmK6D1rmgSYpjHrBKwRa7dF6nnxi0Zigxo06zFEJ3Teev9X8K-SNFRo6Ue9QuLtc3sCIKFIIsBSS99PwL8ZBxk4kNPf-tRv3g=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0aw2oRvrXCPHe6SqY0JeLqtFIBgaLsRtuXOucmVESSqQTmh-JLy13rnTe5GQg6EevbSvE7Yj5kAqzK3PZMXGqgiJRUggaks3I4Wo2Fn90KWSIPtoK7LnoKQk42QruMzYlT_6IWiw=w47-h43-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1XxGOUKzJpcJWh46mFrd7RDeaE82Bxq50Ke-9eOfkuzrstboonyG6uxsefk6rgi94-0F_eGp-Cuh5C9XNsFI6bdh82Fhqa7M8NTyXvJZQOtxqvcPM6nRqAQ4RV4ywY7igbglDE1Q=w128-h128-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3cqLJ9vgLVwQyWnuZ13ZYSoOyfHR-_402U1nCrG0wKgeeJxsC0pahwGPCkiSfXP5lIk-P1VRbMPuetU0F9ixikM_YmWsw7lSUax9R4NIxwpFQmBUZFHXYhcwvoAvc71oQRAHrF-w=w89-h89-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1x9reSlozHAWYEelOOVsUrV1yTl3ZA8sE7Np31dKf5QNPhNwRbw0AyJwRAnpiY-T7tFpW9IhIUsy2fkM0vosVF-xw_SHn73nU8adOURjyzDgX9wdwM4BN0hMwn3mcStTS_QloMag=w86-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1P_WTKjO1hBQn_qhMwjLsqOUYeLVo-1nbWDU9fbcPWmzGBY8-oOGTMFNNJztg9TfU8y27nXupWqGF_XgdEvKqvLaR2mun_cZAhQ1iaJEF-2Wh49iaDf-XxZiWyrG6AvXT2tJpR=w89-h37-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv00UZcJopU59WxXPReetJH2mnGHWzv2kBWrDo9EO1Qb4kXRyzw6jWo3u47JZHdyTy0jV-BoV6p9mfMs4bkL9NQdy14WvIKvarvdmL__26AwgupslQQctpK5vDh9yyFVpO8lDU06=w88-h89-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2ERztKgTGue7ppiOiL9K2lTrdehLWKiCaMthf69Go-Rj3_RmxZhANeno0fGPZqH2647g173eqOJyoAMCRaCVyaC7gN7XUpXOhJFspv91IM92xHqytKHmtbXZvl5BBci0e6gCrpuw=w84-h34-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2Ex5FqtlIxYZBQhzvHOCaXhFTsUxdmk-bqQBKRQwvg15Cp-Bmt8pIvgVjezWThXocZRfArKpnNqWGoeRSbtyWflRyXaunOWsKRqVUTC_0fb0tdEnRLhA2VWedAr38PjF7ogOsTwA=w87-h37-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0FoHVDIOIWtw4zEGqnd18AqIMPpBPVHJdrzfqt-CrP3Ma8hsGG7BBr_uUHywRKgK1pbSNYZWR1lijBU4CbsMeZDDkSSdrYeAC9YKG6AoP-5fSUenakA3yG361P8IPGaHwjX8whuQ=w201-h67-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1hU6XS3_Zl86CHHt2t3H3ZSoDxK7EGZEVBP-hlMh8ONDAqU6_KeE77RwOF59JIjoCcvBaQzYbXWXcmNLZ9fX6RALK2xOfoEIhe0mo94fPtqf73s0lSd3whD33M3kUiFc0PZnSlRw=w187-h33-v0?authuser=0)

**FIGURE 21.**The Various application enabled with proposed 6G architecture.
Similarly, Ultra-high density of users generally in the case
of IIoT, UAV network, smart cities and smart homes etc.
requires RAN with high computation and manipulation
capabilities.
6G networks will lead to the advancement of present tech-
nologies and layout many ways to develop new technolo-
gies [92]. Holographic telepresence is presently becoming
very popular which combines holographic imaging with hap-
tic technology. Tele-education is another future application
that deals with the generation of virtual environments like a
classroom where students from different areas can study in
a group. 6G networks will be solely dependent on AI-based
applications with machine learning and deep learning algo-
rithms for enabling automation and various new services.
It will provide support to complex tasks that require a large set
of data manipulation and computation. In short, 6G networks
basically incorporates the sense of touch and feeling with the
virtual environment. It provides a platform for enabling a lot
of future applications that are yet to be explored.
**VIII. CHALLENGES AND FUTURE SCOPE**
The research on 6G network is in its infant stage. Therefore,
there are numerous issues and challenges that are required
to be resolved. 6G networks are presumed to be intelligent
and flexible with several potential techniques and use cases.
In this section, some issues related to the technologies of 6G
network are discussed:
Recently, THz communication is emerging as the tempt-
ing technology of 6G network that will extend the capac-
ity of the system by providing more spectrum ranges.
However, these frequencies are susceptible to blockages
and high absorption losses, which may limit its deploy-
ment to short-range communications only. Moreover,
for supporting such high frequencies advance devices,
miniature circuitry and small-sized transceivers design
with low noise and reduced inter-component interfer-
ences are required [93]. Therefore, researchers should
focus on investigating the abilities of devices to operate
at such high frequencies and modify it accordingly so
that high-performance gain can be obtained.
Present models for channel estimations are not suffi-
cient enough for determining the uncertain and highly
varying nature of higher frequencies. Thus, it is fore-
most essential to develop new channel and propagation
models for estimating the behavior of such complex
environments. 6G is presumed to collaborate space, air,
ground and water networks. Therefore, flexible schemes
and dynamic protocols are needed to be designed
that can adapt themselves according to the environ-
ment for providing seamless connectivity and network
interoperability.
6G will integrate different networks, like terrestrial and
satellite networks for achieving extensive coverage and
high mobility. However, realizing satellite communi-
cation with ground communication is quite challeng-
ing in terms of large delay, apparent Doppler shift and
inter-satellite links [60]. These challenges can affect
the processes of synchronization, random access, signal
detection, receiving performance and so on. Thus, for
successfully deriving the advantages of an integrated
communication system, advanced techniques must be
furnished that can minimize the challenges related to
them.
Edge computing or edge intelligence will drastically
increase the computational capacity of the network. But
with the limited availability of resources and storage,
it is very difficult to operate highly complex AI-based
algorithms that require enormous data collection on
edge nodes. Thus, researches are required to design
fine and novel AI algorithms for edge nodes. Moreover,
the development of effective mobile edge scheduling
and offloading techniques for enhancing the system’s
performance is also needed.
6G will be AI-driven which requires high power
from computing and manipulating complex data. Thus,
energy efficiency and power optimization will be the
important aspects of 6G network. Various applications
like holographic imaging, haptic communication, AR,
VR and MR are power-hungry applications. Power
optimization and energy-efficient techniques for next-
generation networks are required to be developed.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3IGOZnZ_tEJHtyCtQQKxTN9RxGgyY0R3ZxrKp82EZE1-UXxWd05pjKuOz5L3BKDq-6ZcvWl2gIXgKvxqdP7neQWD9-BNSIC7gPS3C84NnwlBqR8CMtby8lTimTw7tgTVGby68R4w=w606-h193-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1t6woyHgjWMhQYR8mVzpTs4iQ1f7mFE2lvKbYfgIyQD4ah8lHANGHdW9zsN2m-vt6qZdLCbgrMWRh5HVpKU2bTg_FdNzWLwifbcVSU6HyFQ0oAffjod8Bpu8twuCPSCEE02zC9NQ=w188-h32-v0?authuser=0)

**TABLE 11.**6G related ongoing projects and working research groups and institutes.
LIS communication is presently in discussion for its low
cost, simple installation, lightweight and high energy
efficiency. It is suggested as one of the tempting tech-
nology for 6G network.
Data security and privacy are the primary issues of
wireless networks. The prominent technologies of 6G
network require enormous data collection and transmis-
sion. In order to ensure security and privacy, several
PHY security techniques and encryption algorithms are
required to be developed. 6G networks are presumed
to provide immunity against new threats. In future,
the economy and society will be totally dependent on the
digital world. Thus, a trusted architecture with required
secrecy and privacy is mandatory.
**IX. CONCLUSION**
In this paper, a detailed survey of various novel fea-
tures and use cases of 5G NR systems is done. The fea-
tures like scalable numerology and flexible spectrum impart
**TABLE 12.**List of abbreviations.
extensive coverage and flexibility to the network. Forward
compatibility and ultra-lean design of 5G NR enable the
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv3azzSi1I4dywa4qJwAV7ohbzS4Y4DQIMsmADWpHGdRBlQs5crQM_QBqf9KJ9n_KwpHL1lsDnPjYk4jO_sWdMEc3CmqfreBHYVM0GAgP9Yw5EO6FdZ5mRiw0Hq3pkKGMv6lHTmy=w318-h549-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv16tbpES5qqyA3v962lxxLlZREe4QARmTxoIwo0NaSdrFCJYJuJhZHnfDYOqWhpUADaY0vS2EeH4yFLnSZY_mSHc1UVqBPxkDyDKtk0xGIV4MNvFOIZ7UKTjNuL1KuVRJCOpNkS=w287-h861-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv03k9mczrWCiWc7iCoNv1awKSvs7ryYOGW4YaldHEMWxw2JkJMv6ou1LGrTACNCk6WV3v2i0n4uOcCQiE6Inz4WofSPoaqC-pxkcko9lRDxVgq1zjSy1T57tkES3Gkk9092unPUIQ=w188-h32-v0?authuser=0)

**TABLE 12.**(Continued.) List of abbreviations.
system to be compatible with the future technologies and
makes it energy-efficient by reducing the interferences due
**TABLE 12.**(Continued.) List of abbreviations.
to ‘‘always-on’’ signals. In this paper, an architecture for
next-generation wireless network is proposed. This architec-
ture connects the 5G network with beyond 5G/ 6G network.
Presently, the 5G technology is on the verge of its commer-
cialization. But its deployment has various issues in terms of
effective utilization of services. The heterogeneous deploy-
ment of three different use cases poses various issues that can
be handled by using the technique of network slicing on the
basis of service demanded. In this paper, challenges due to the
adaptation of high modulation schemes and inter-RAT con-
nectivity are well addressed. For the migration of the 5G net-
work to the 6G network, these challenges are required to be
resolved. A virtualized network slicing based 6G architecture
is proposed. The architecture comprises of three sliced layers:
intelligent cloud layer slicing, RAN slicing and Application
slicing. The proposed architecture will be capable of enabling
various technologies and applications of 6G network. Tactile
internet is incorporated as the essential service provided by
6G and it is termed as the enabler of haptic communication.
At last, various challenges related to the technologies of 6G
network are discussed. This paper may provide a platform for
further research in the next generation of the wireless system.
**APPENDIX**
A. LIST OF ONGOING RESEARCH PROJECTS
A list of current research projects and research institutes/
groups working on 6G technologies are given in Table 11.
B. LIST OF ABBREVIATIONS
A list of abbreviations used in this paper has been shown
in Table 12.
**ACKNOWLEDGMENT**
The authors gratefully acknowledge the support provided by
5G and IoT Lab, DoECE, Shri Mata Vaishno Devi University,
Katra, Jammu
**REFERENCES**
[1] A. Gupta and R. K. Jha, ‘‘A survey of 5G network: Architecture and
emerging technologies,’’*IEEE Access,*vol. 3, pp. 1206–1232, 2015.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv1Xv64_xbLswyBDWhCbDQiRfDnMtTdrWRlLzTVZqHo316SliXrZwefqr-z5q_WnfANtVpzeberjKlol4Z3STxsJy5QaoX40rd4X2sLJfqCVO3u2QUDbBtKPVJLnPfduKMKAJwFI=w287-h858-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2uvKE5URjYx5iGDu2UgkHQiKMrkgHkmbAtN3gmpVKRXTjBjDVs775g0064AjpywFQSxM5Pp6jXv_3FOcDI984R__ETpKKQGbo7_l5QTrlBlzad5tCSlMkfQn8buQCizV_JG8gQ=w293-h184-v0?authuser=0)

![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2YAcjPKPMef0TaIvq5oy6iTc7T7GH0H2n42F-lPhs800I58ykFoGOJsk71TN0ArLivy9eI-dtdVtfyQBNvB2UakbJifUwmTUruRgz3Sk2QoV6bxQKVm9AQjx72LAEQN_EIS2reEg=w188-h32-v0?authuser=0)

[2]*Minimum Requirements Related to Technical Performance for IMT-2020*
*Radio Interface (S),*document ITU-R SG05, Feb. 2017. [Online]. Avail-
able: https://www.itu.Int/md/R15-SG05-C-0040/en
[3]*Study on Scenarios and Requirements for Next Generation Access*
*Technologies; (Release 15),*document TR 38.913 V15.0.0, 3GPP,
Jun. 2018.
[4] C.-X. Wang, J. Bian, J. Sun, W. Zhang, and M. Zhang, ‘‘A survey of 5G
channelmeasurements andmodels,’’*IEEECommun. Surveys Tuts.,*vol. 20,
no. 4, pp. 3142–3168, 4th Quart., 2018.
[5] M. Shafi, A. F. Molisch, P. J. Smith, T. Haustein, P. Zhu, P. De Silva,
F. Tufvesson, A. Benjebbour, and G. Wunder, ‘‘5G: A tutorial overview
of standards, trials, challenges, deployment, and practice,’’*IEEE J. Sel.*
*Areas Commun.,*vol. 35, no. 6, pp. 1201–1221, Jun. 2017.
[6] A. Abrol and R. K. Jha, ‘‘Power optimization in 5G networks: A step
towards GrEEn communication,’’*IEEE Access,*vol. 4, pp. 1355–1374,
2016.
[7] S. Parkvall, E. Dahlman, A. Furuskar, and M. Frenne, ‘‘NR: The new 5G
radio access technology,’’*IEEE Commun. Standards Mag.,*vol. 1, no. 4,
pp. 24–30, Dec. 2017.
[8] S.-Y. Lien, S.-L. Shieh, Y. Huang, B. Su, Y.-L. Hsu, and H.-Y. Wei, ‘‘5G
new radio: Waveform, frame structure, multiple access, and initial access,’’
*IEEE Commun. Mag.,*vol. 55, no. 6, pp. 64–71, Jun. 2017.
[9] M. Giordani, M. Polese, A. Roy, D. Castor, and M. Zorzi, ‘‘A tuto-
rial on beam management for 3GPP NR at mmWave frequencies,’’
*IEEE Commun. Surveys Tuts.,*vol. 21, no. 1, pp. 173–196, 1st Quart.,
2019.
[10] J. Liu, K. Au, A. Maaref, J. Luo, H. Baligh, H. Tong, A. Chassaigne,
and J. Lorca, ‘‘Initial access, mobility, and user-centric multi-beam oper-
ation in 5G new radio,’’*IEEE Commun. Mag.,*vol. 56, no. 3, pp. 35–41,
Mar. 2018.
[11] P. Zhou, X. Fang, X. Wang, Y. Long, R. He, and X. Han, ‘‘Deep learning-
based beam management and interference coordination in dense mmWave
networks,’’*IEEE Trans. Veh. Technol.,*vol. 68, no. 1, pp. 592–603,
Jan. 2019.
[12] Z. Gulgun and A. O. Yilmaz, ‘‘Detection schemes for high order*M*-Ary
QAMunder transmit nonlinearities,’’*IEEE Trans. Commun.,*vol. 67, no. 7,
pp. 4825–4834, Jul. 2019.
[13] Y.Wu, Y. Gu, and Z.Wang, ‘‘Channel estimation for mmWaveMIMOwith
transmitter hardware impairments,’’*IEEE Commun. Lett.,*vol. 22, no. 2,
pp. 320–323, Feb. 2018.
[14]*Study on Enhancement of 3GPP Support for 5G V2X Services (Release*
*16),*document 3GPP TR 22.886 v16.0.0, Jun. 2018.
[15] A. Ghosh, A. Maeder, M. Baker, and D. Chandramouli, ‘‘5G evolution:
A view on 5G cellular technology beyond 3GPP release 15,’’*IEEE Access,*
vol. 7, pp. 127639–127651, 2019.
[16]*5G in Release 17—Strong Radio Evolution.*Accessed: Dec. 14, 2019.
[Online]. Available: https://www.3gpp.org/news-events/2098-5g-in-
release-17%E2%80%93-strong-radio-evolution
[17]*NR; Physical Channels and Modulation—Release 15,*
document TS 38.211, V. 15.4.0, 3GPP, 2018.
[18]*5G Spectrum Public Policy Position,*Huawei, Shenzen, China, 2017.
[19]*Study on New Radio (NR) Access Technology, (Release 14),*
document TR 38.912 version 14.0.0, 3GPP, 2017.
[20] A. A. Esswie and K. I. Pedersen, ‘‘Opportunistic spatial preemptive
scheduling for URLLC and eMBB coexistence in multi-user 5G net-
works,’’*IEEE Access,*vol. 6, pp. 38451–38463, 2018.
[21] M. Alsenwi, N. H. Tran, M. Bennis, A. K. Bairagi, and C. S. Hong,
‘‘EMBB-URLLC resource slicing: A risk-sensitive approach,’’*IEEECom-*
*mun. Lett.,*vol. 23, no. 4, pp. 740–743, Apr. 2019.
[22] N. Xia, H.-H. Chen, and C.-S. Yang, ‘‘Radio resource management
in machine-to-machine communications—A survey,’’*IEEE*
*Commun. Surveys Tuts.,*vol. 20, no. 1, pp. 791–828, 1st Quart.,
2018.
[23] M. El Tanab and W. Hamouda, ‘‘Machine-to-machine communications
with massive access: Congestion control,’’*IEEE Internet Things J.,*vol. 6,
no. 2, pp. 3545–3557, Apr. 2019.
[24] T. Lv, Y. Ma, J. Zeng, and P. T. Mathiopoulos, ‘‘Millimeter-wave
NOMA transmission in cellular M2M communications for Internet
of Things,’’*IEEE Internet Things J.,*vol. 5, no. 3, pp. 1989–2000,
Jun. 2018.
[25] P. Popovski, C. Stefanovic, J. J. Nielsen, E. de Carvalho,
M. Angjelichinoski, K. F. Trillingsgaard, and A.-S. Bana, ‘‘Wireless
access in ultra-reliable low-latency communication (URLLC),’’*IEEE*
*Trans. Commun.,*vol. 67, no. 8, pp. 5783–5801, Aug. 2019.
[26] H. Chen, R. Abbas, P. Cheng, M. Shirvanimoghaddam, W. Hardjawana,
W. Bao, Y. Li, and B. Vucetic, ‘‘Ultra-reliable low latency cellular net-
works: Use cases, challenges and approaches,’’*IEEE Commun. Mag.,*
vol. 56, no. 12, pp. 119–125, Dec. 2018.
[27] Z. Hou, C. She, Y. Li, L. Zhuo, and B. Vucetic, ‘‘Prediction and com-
munication co-design for ultra-reliable and low-latency communications,’’
*IEEE Trans. Wireless Commun.,*vol. 19, no. 2, pp. 1196–1209, Feb. 2020,
doi: 10.1109/TWC.2019.2951660.
[28] W. Kim, H. Ji, and B. Shim, ‘‘Channel aware sparse transmis-
sion for ultra low-latency communications in TDD systems,’’*IEEE*
*Trans. Commun.,*vol. 68, no. 2, pp. 1175–1186, Feb. 2020, doi:
10.1109/TCOMM.2019.2955465.
[29] Y. Liu, P. M. Olmos, and D. G. M. Mitchell, ‘‘Generalized LDPC codes for
ultra reliable low latency communication in 5G and beyond,’’*IEEE Access,*
vol. 6, pp. 72002–72014, 2018, doi: 10.1109/ACCESS.2018.2880997.
[30] T. S. Rappaport, Y. Xing, O. Kanhere, S. Ju, A. Madanayake, S. Mandal,
A. Alkhateeb, and G. C. Trichopoulos, ‘‘Wireless communications and
applications above 100 GHz: Opportunities and challenges for 6G and
beyond,’’*IEEE Access,*vol. 7, pp. 78729–78757, 2019.
[31] L. Zhang, Y.-C. Liang, and D. Niyato, ‘‘6G visions: Mobile ultra-
broadband, super Internet-of-Things, and artificial intelligence,’’*China*
*Commun.,*vol. 16, no. 8, pp. 1–14, Aug. 2019.
[32] D. Van Den Berg, R. Glans, D. De Koning, F. A. Kuipers, J. Lugtenburg,
K. Polachan, P. T. Venkata, C. Singh, B. Turkovic, andB. VanWijk, ‘‘Chal-
lenges in haptic communications over the tactile Internet,’’*IEEE Access,*
vol. 5, pp. 23502–23518, 2017.
[33] J. Li, L. Xiao, X. Xu, and S. Zhou, ‘‘Robust and low complexity
hybrid beamforming for uplink multiuser mmWave MIMO
systems,’’*IEEE Commun. Lett.,*vol. 20, no. 6, pp. 1140–1143,
Jun. 2016.
[34] P. Popovski, K. F. Trillingsgaard, O. Simeone, and G. Durisi,
‘‘5G wireless network slicing for eMBB, URLLC, and mMTC: A
communication-theoretic view,’’*IEEE Access,*vol. 6, pp. 55765–55779,
2018.
[35] H. D. R. Albonda and J. Pérez-Romero, ‘‘An efficient RAN slicing strategy
for a heterogeneous network with eMBB and V2X services,’’*IEEE Access,*
vol. 7, pp. 44771–44782, 2019.
[36]*Base Station (BS) Radio Transmission and Reception, (Release 15),*
document 3GPP TS 38.104 version 15.5.0.
[37] J. S. Roessler, ‘‘Lte-advanced (3gpp rel. 12) technology introduction,’’
Rohde & Shwarz, Munich, Germany, White Paper 1MA252, 2015.
[38] Q. Zhang, Y. Yang, C. Guo, X. Zhou, Y. Yao, A. P. T. Lau, and C. Lu,
‘‘Algorithms for blind separation and estimation of transmitter and receiver
IQ imbalances,’’*J. Lightw. Technol.,*vol. 37, no. 10, pp. 2201–2208,
May 15, 2019.
[39] L. J.Wong,W. C. Headley, andA. J.Michaels, ‘‘Specific emitter identifica-
tion using convolutional neural network-based IQ imbalance estimators,’’
*IEEE Access,*vol. 7, pp. 33544–33555, 2019.
[40] H. Minn, Q. Zhan, N. Al-Dhahir, and H. Huang, ‘‘In-phase and quadra-
ture timing mismatch estimation and compensation in millimeter-wave
communication systems,’’*IEEE Trans. Wireless Commun.,*vol. 16, no. 7,
pp. 4317–4331, Jul. 2017.
[41] M. Ramakrishnan Kuppusamy, S. M. Bokhari, and B. M. Anjaneyalu,
‘‘Error vector magnitude (EVM)-based constellation combiner for coop-
erative relay network,’’*IEEE Commun. Lett.,*vol. 20, no. 2, pp. 304–307,
Feb. 2016.
[42] L. Chen, W. Chen, Y.-J. Liu, Y. He, X. Liu, T. Cao, F. M. Ghannouchi, and
Z. Feng, ‘‘Linearization of a directional modulation transmitter using low-
complexity cascaded digital predistortion,’’*IEEE Trans. Microw. Theory*
*Techn.,*vol. 67, no. 11, pp. 4467–4478, Nov. 2019.
[43] H. A. Mahmoud and H. Arslan, ‘‘Error vector magnitude to SNR conver-
sion for nondata-aided receivers,’’*IEEE Trans. Wireless Commun.,*vol. 8,
no. 5, pp. 2694–2704, May 2009.
[44] A. Goldsmith,*Wireless Communication.*Cambridge, U.K.:
Cambridge Univ. Press, 2005.
[45] A. Omri, M. Shaqfeh, A. Ali, and H. Alnuweiri, ‘‘Synchronization proce-
dure in 5G NR systems,’’*IEEE Access,*vol. 7, pp. 41286–41295, 2019.
[46]*Physical Layer Procedures for Control, (Release 15),*document 3GPP TS
38.213, V.15.4.0, 2018.
[47]*Requirements for Support of Radio Resource Management, (Release 15),*
document 3GPP TS 38.133 version 15.6.0, 2019.
[48] M. Giordani, M. Polese, A. Roy, D. Castor, and M. Zorzi, ‘‘Standalone
and non-standalone beam management for 3GPP NR at mmWaves,’’*IEEE*
*Commun. Mag.,*vol. 57, no. 4, pp. 123–129, Apr. 2019.
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv0UP_Kx-vbYgFriwb4lTvJDCoqniAgjBdKiG4r2uExmv3c5U2gcfqWwuAne8ykfaKvfhpPxLiALhQ69nBJ0fb3OuszW1Jr8N0uuDeZ9p-TXdEbJ25vKXsWIi9XwZj-d73f4QQZTkw=w188-h32-v0?authuser=0)

[49]*System Architecture for the 5G System (Release 15),*document3GPP TS
23.501 version 15.3.0, 2018.
[50]*Procedures for the 5G System, (Release 15),*document 3GPP TS 23.502
version 15.2.0, 2018.
[51]*Coexistence Issues: Coming to 5G New Radio.*Accessed: Aug. 7, 2018.
[Online]. Available: https://www.ednasia.com/news/article/Coexistence-
issues–Coming-to-5G-New-Radio
[52] M. Katz, P. Pirinen, and H. Posti, ‘‘Towards 6G: Getting ready for the next
decade,’’ in*Proc. 16th Int. Symp. Wireless Commun. Syst. (ISWCS),*Oulu,
Finland, Aug. 2019, pp. 714–718.
[53] K. David and H. Berndt, ‘‘6G vision and requirements: Is there any need
for beyond 5G?’’*IEEE Veh. Technol. Mag.,*vol. 13, no. 3, pp. 72–80,
Sep. 2018, doi: 10.1109/MVT.2018.2848498.
[54] Q. Bi, ‘‘Ten trends in the cellular industry and an outlook on 6G,’’
*IEEE Commun. Mag.,*vol. 57, no. 12, pp. 31–36, Dec. 2019, doi:
10.1109/MCOM.001.1900315.
[55] S. Dang, O. Amin, B. Shihada, and M.-S. Alouini, ‘‘What should 6G be?’’
*Nature Electron.,*vol. 3, no. 1, pp. 1131–2520, 2020.
[56] I. Tomkos, D. Klonidis, E. Pikasis, and S. Theodoridis, ‘‘Toward the
6G network era: Opportunities and challenges,’’*IT Prof.,*vol. 22, no. 1,
pp. 34–38, Jan. 2020, doi: 10.1109/MITP.2019.2963491.
[57] X. Huang, J. A. Zhang, R. P. Liu, Y. J. Guo, and L. Hanzo,
‘‘Airplane-aided integrated networking for 6G wireless: Will it work?’’
*IEEE Veh. Technol. Mag.,*vol. 14, no. 3, pp. 84–91, Sep. 2019, doi:
10.1109/MVT.2019.2921244.
[58] Z. Zhang, Y. Xiao, Z. Ma, M. Xiao, Z. Ding, X. Lei, G. K. Karagiannidis,
and P. Fan, ‘‘6G wireless networks: Vision, requirements, architecture, and
key technologies,’’*IEEE Veh. Technol. Mag.,*vol. 14, no. 3, pp. 28–41,
Sep. 2019, doi: 10.1109/MVT.2019.2921208.
[59] H. Viswanathan and P. E. Mogensen, ‘‘Communications in the
6G era,’’*IEEE Access,*vol. 8, pp. 57063–57074, 2020, doi:
10.1109/ACCESS.2020.2981745.
[60] S. Chen, Y.-C. Liang, S. Sun, S. Kang, W. Cheng, and M. Peng, ‘‘Vision,
requirements, and technology trend of 6G: How to tackle the chal-
lenges of system coverage, capacity, user data-rate and movement speed,’’
*IEEE Wireless Commun.,*vol. 27, no. 2, pp. 218–228, Apr. 2020, doi:
10.1109/MWC.001.1900333.
[61] K. B. Letaief,W. Chen, Y. Shi, J. Zhang, andY.-J.-A. Zhang, ‘‘The roadmap
to 6G: AI empowered wireless networks,’’*IEEE Commun. Mag.,*vol. 57,
no. 8, pp. 84–90, Aug. 2019.
[62] B. Zong, C. Fan, X. Wang, X. Duan, B. Wang, and J. Wang, ‘‘6G
technologies: Key drivers, core requirements, system architectures, and
enabling technologies,’’*IEEEVeh. Technol.Mag.,*vol. 14, no. 3, pp. 18–27,
Sep. 2019.
[63] M. Giordani, M. Polese, M.Mezzavilla, S. Rangan, andM. Zorzi, ‘‘Toward
6G networks: Use cases and technologies,’’*IEEE Commun. Mag.,*vol. 58,
no. 3, pp. 55–61, Mar. 2020, doi: 10.1109/MCOM.001.1900411.
[64] W. Saad, M. Bennis, and M. Chen, ‘‘A vision of 6G wireless sys-
tems: Applications, trends, technologies, and open research prob-
lems,’’*IEEE Netw.,*vol. 34, no. 3, pp. 134–142, May 2020, doi:
10.1109/MNET.001.1900287.
[65] Y. Yuan, Y. Zhao, B. Zong, and S. Parolari, ‘‘Potential key technologies for
6G mobile communications,’’*Sci. China Inf. Sci.,*vol. 63, no. 8, pp. 1–19,
Aug. 2020.
[66] N. Alliance, ‘‘Description of network slicing concept,’’ NGMN, Frankfurt,
Germany, Jan. 2016.
[67] V. P. Kafle, Y. Fukushima, P. Martinez-Julia, and T. Miyazawa, ‘‘Con-
sideration on automation of 5G network slicing with machine learning,’’
*ITU Kaleidoscope, Mach. Learn. 5G Future (ITU K),*Santa Fe, NM, USA,
2018, pp. 1–8.
[68] I. Afolabi, T. Taleb, K. Samdanis, A. Ksentini, and H. Flinck, ‘‘Net-
work slicing and softwarization: A survey on principles, enabling tech-
nologies, and solutions,’’*IEEE Commun. Surveys Tuts.,*vol. 20, no. 3,
pp. 2429–2453, 3rd Quart., 2018.
[69] N. Nikaein, E. Schiller, R. Favraud, K. Katsalis, D. Stavropoulos,
I. Alyafawi, Z. Zhao, T. Braun, and T. Korakis, ‘‘Network store: Exploring
slicing in future 5G networks,’’ in*Proc. 10th Int. Workshop Mobility*
*Evolving Internet Archit. (MobiArch),*Sep. 2015, pp. 8–13.
[70] N. Hassan, K.-L.-A. Yau, and C. Wu, ‘‘Edge computing in 5G: A review,’’
*IEEE Access,*vol. 7, pp. 127276–127289, 2019.
[71] C. She, R. Dong, Z. Gu, Z. Hou, Y. Li, W. Hardjawana, C. Yang, L. Song,
and B. Vucetic, ‘‘Deep learning for ultra-reliable and low-latency com-
munications in 6G networks,’’ Feb. 2020,*arXiv:2002.11045.*[Online].
Available: http://arxiv.org/abs/2002.11045
[72] S. Wan, X. Li, Y. Xue, W. Lin, and X. Xu, ‘‘Efficient computation offload-
ing for Internet of Vehicles in edge computing-assisted 5G networks,’’
*J. Supercomput.,*vol. 76, no. 4, pp. 2518–2547, Apr. 2020.
[73] S. J. Nawaz, S. K. Sharma, S. Wyne, M. N. Patwary, andM. Asaduzzaman,
‘‘Quantum machine learning for 6G communication networks: State-of-
the-art and vision for the future,’’*IEEE Access,*vol. 7, pp. 46317–46350,
2019.
[74] X. Zhou, R. Li, T. Chen, and H. Zhang, ‘‘Network slicing as a ser-
vice: Enabling enterprises’ own software-defined cellular networks,’’*IEEE*
*Commun. Mag.,*vol. 54, no. 7, pp. 146–153, Jul. 2016.
[75] M. Simsek, A. Aijaz, M. Dohler, J. Sachs, and G. Fettweis, ‘‘5G-enabled
tactile Internet,’’*IEEE J. Sel. Areas Commun.,*vol. 34, no. 3, pp. 460–473,
Mar. 2016.
[76] A. Aijaz,M. Dohler, A. H. Aghvami, V. Friderikos, andM. Frodigh, ‘‘Real-
izing the tactile Internet: Haptic communications over next generation 5G
cellular networks,’’*IEEE Wireless Commun.,*vol. 24, no. 2, pp. 82–89,
Apr. 2017.
[77] K. Antonakoglou, X. Xu, E. Steinbach, T. Mahmoodi, and M. Dohler,
‘‘Toward haptic communications over the 5G tactile Internet,’’*IEEE*
*Commun. Surveys Tuts.,*vol. 20, no. 4, pp. 3034–3059, 4th Quart.,
2018.
[78] C. Li, C.-P. Li, K. Hosseini, S. B. Lee, J. Jiang, W. Chen, G. Horn, T. Ji,
J. E. Smee, and J. Li, ‘‘5G-based systems design for tactile Internet,’’*Proc.*
*IEEE,*vol. 107, no. 2, pp. 307–324, Feb. 2019.
[79] G. P. Fettweis, ‘‘The tactile Internet: Applications and challenges,’’*IEEE*
*Veh. Technol. Mag.,*vol. 9, no. 1, pp. 64–70, Mar. 2014.
[80] T. Huang, W. Yang, J. Wu, J. Ma, X. Zhang, and D. Zhang, ‘‘A survey on
green 6G network: Architecture and technologies,’’*IEEE Access,*vol. 7,
pp. 175758–175768, 2019.
[81] S. S. Bawazir, P. C. Sofotasios, S. Muhaidat, Y. Al-Hammadi, and
G. K. Karagiannidis, ‘‘Multiple access for visible light communica-
tions: Research challenges and future trends,’’*IEEE Access,*vol. 6,
pp. 26167–26174, 2018, doi: 10.1109/ACCESS.2018.2832088.
[82] Y. Al-Eryani and E. Hossain, ‘‘The D-OMA method for massive
multiple access in 6G: Performance, security, and challenges,’’*IEEE*
*Veh. Technol. Mag.,*vol. 14, no. 3, pp. 92–99, Sep. 2019, doi:
10.1109/MVT.2019.2919279.
[83] G. Chopra, R. K. Jha, and S. Jain, ‘‘Rank-based secrecy rate improvement
using NOMA for ultra dense network,’’*IEEE Trans. Veh. Technol.,*vol. 68,
no. 11, pp. 10687–10702, Nov. 2019.
[84] M. Zeng, A. Yadav, O. A. Dobre, and H. V. Poor, ‘‘Energy-efficient
joint user-RB association and power allocation for uplink hybrid
NOMA-OMA,’’*IEEE Internet Things J.,*vol. 6, no. 3, pp. 5119–5131,
Jun. 2019.
[85] F. Naqshbandi and R. K. Jha, ‘‘TWDM-PON—AN optical backhaul solu-
tion for hybrid optical wireless networks,’’*J. Modern Opt.,*vol. 63, no. 19,
pp. 1899–1916, Apr. 2016.
[86] P. Gandotra, R. K. Jha, and S. Jain, ‘‘E2ARC: Energy-efficient adaptive
resource block allocation with low complexity in device-to-device com-
munication,’’*Trans. Emerg. Telecommun. Technol.,*vol. 29, p. 11, 2018,
Art. no. e3525.
[87] P. Gandotra and R. K. Jha, ‘‘Zonal-based GrEEn algorithm for augmenting
the battery life in spectrum shared networks via D2D communication,’’
*IEEE Trans. Veh. Technol.,*vol. 68, no. 1, pp. 405–419, Jan. 2019.
[88] E. Steinbach, S. Hirche, M. Ernst, F. Brandi, R. Chaudhari, J. Kammerl,
and I. Vittorias, ‘‘Haptic communications,’’*Proc. IEEE,*vol. 100, no. 4,
pp. 937–956, Apr. 2012.
[89] R. Gupta, S. Tanwar, S. Tyagi, and N. Kumar, ‘‘Tactile-Internet-based
telesurgery system for healthcare 4.0: An architecture, research chal-
lenges, and future directions,’’*IEEE Netw.,*vol. 33, no. 6, pp. 22–29,
Nov. 2019.
[90] E. Calvanese Strinati, S. Barbarossa, J. L. Gonzalez-Jimenez, D. Ktenas,
N. Cassiau, L. Maret, and C. Dehos, ‘‘6G: The next frontier: From holo-
graphic messaging to artificial intelligence using subterahertz and visible
light communication,’’*IEEE Veh. Technol. Mag.,*vol. 14, no. 3, pp. 42–50,
Sep. 2019.
[91] S. Zhang, H. Zhang, and L. Song, ‘‘Beyond D2D: Full dimension UAV-
to-everything communications in 6G,’’*IEEE Trans. Veh. Technol.,*vol. 69,
no. 6, pp. 6592–6602, Jun. 2020, doi: 10.1109/TVT.2020.2984624.
[92] P. Yang, Y. Xiao,M. Xiao, and S. Li, ‘‘6Gwireless communications: Vision
and potential techniques,’’*IEEE Netw.,*vol. 33, no. 4, pp. 70–75, Jul. 2019.
[93] F. Tariq, M. Khandaker, K.-K. Wong, M. Imran, M. Bennis, and
M. Debbah, ‘‘A speculative study on 6G,’’ 2019,*arXiv:1902.06700.*
[Online]. Available: http://arxiv.org/abs/1902.06700
![image](https://lh3.googleusercontent.com/notebooklm/ABzcPv2enjHmdB4KVCh_oxoFH8qXc2nXvm7L75Z1u0TWwg44JExgfbKt4g8PznihCb8EJP-_AHU5RlCmgnLQrsMh2Z467GDdPsza9SoQTFtuY9Jkaao6FBgR-u0UKCSf4ftu8nOL8EaL=w188-h32-v0?authuser=0)

ANUTUSHA DOGRA received the B.E. degree in
electronics and communication engineering from
Jammu University, Jammu and Kashmir, India,
in 2016, and the M.Tech. degree in electronics and
communication engineering from I.K. Gujral Pun-
jab Technical University, Jalandhar, India, in 2018.
She is currently pursuing the Ph.D. degree in elec-
tronics and communication engineering with Shri
Mata Vaishno Devi University, Katra, India.
Her research interests include the emerging
technologies of 5G and beyond 5G/6G wireless communication networks.
She is currently doing her research work on power optimization and security
in next generation networks. She is working on Matlab tools for wireless
communication. She has received teaching assistantship from MHRD.
RAKESH KUMAR JHA (Senior Member,
IEEE) received the B.Tech. degree in electron-
ics and communication engineering and the
M.Tech. degree from NIT Jalandhar, India,
in 2008, and the Ph.D. degree from NIT Surat,
India, in 2013.
He is currently an Associate Professor with the
Department of Electronics and Communication
Engineering, Shri Mata Vaishno Devi University,
Katra, India. He is carrying out his research in
wireless communication, power optimizations, wireless security issues,
and optical fiber communication. He has published more than 101 journal
articles, out of which more than 61 are SCI journal articles, including IEEE
TRANSACTIONS, IEEE journal, Elsevier, Springer, Taylor & Francis, Hindawi,
and so on. He has published more than 20 interference, including ITU-T,
IEEE ANTS, INDICON, IEEE ANTS, and APAN. His one concept related
to the router of Wireless Communication has accepted by the International
Telecommunication Union (ITU-T) in 2010. He has filed seven patents, out
of which four are published. He had ten years of rich academic, industrial,
and research experience in various institutes/university, including NIT-Surat,
Capgemini India Pvt. Ltd., and SMVD University. He has also served as
organizing member and TPC member for several national and international
conferences. He has organizedmanyworkshops and invited as a resource per-
son in many workshops organized by prestigious research institutes. He has
guided a total of five Ph.D. students, out of which four students are currently
pursuing. He has guided more than 15 M.Tech. and over 41 B.Tech. students
for various projects. He holds more than 3001 citations in his credit in the
area of wireless communication.
Dr. Jha is a Senior Member of the GISFI and SIAM, International Asso-
ciation of Engineers (IAENG), Advanced Computing and Communication
Society (ACCS), CSI, and so on. He has received the Young Scientist
Author Award by ITU in December 2010. He has received an APAN Fel-
lowship in 2011, 2012-Srilanka, 2016, and in 2017-China, 2018-Singapore,
2018-New Zealand, 2019-South Korea, and a Student Travel Grant from
COMSNET 2012.
SHUBHA JAIN received the bachelor’s degree
in electronics and telecommunications from
SGSITS, Indore, India. He is currently pursuing
the master’s degree in telecommunications from
the University of Maryland, College Park, MA,
USA.