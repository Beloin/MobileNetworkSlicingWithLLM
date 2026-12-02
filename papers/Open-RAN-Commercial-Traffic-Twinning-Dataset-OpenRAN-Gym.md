
Open RAN Commercial Traffic Twinning Dataset | OpenRAN Gym
[Return to OpenRAN Gym Home](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopenrangym.com%2F)
About
Publications
Contribute
Home
Datasets
Open RAN Commercial Traffic Twinning Dataset
## Open RAN Commercial Traffic Twinning Dataset
This is the dataset for the paper L. Bonati, R. Shirkhani, C. Fiandrino, S. Maxenti, S. D'Oro, M. Polese, T. Melodia,*“Twinning Commercial Network Traces on Experimental Open RAN Platforms,”*ACM WiNTECH, Washington, DC, USA, November 2024. The dataset can be found[at this link](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgithub.com%2Fwineslab%2Fopen-ran-commercial-traffic-twinning-dataset).
We design a methodology to twin real-world cellular traffics traces in experimental Open RAN testbeds. We demonstrate our approach on the[Colosseum](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopenrangym.com%2Fexperimental-platforms%2Fcolosseum)wireless network emulator. The real-world traffic traces we use is the public dataset of LTE network obtained with FALCON from multiple BSs located in different areas of Madrid, Spain which can be found[at this link](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgit2.networks.imdea.org%2Fwng%2Fmadrid-lte-dataset). We instantiate an Open RAN deployment on Colosseum and perform an extensive data-collection compaign to collect a dataset of timestamped PHY-, MAC-, and APP-layer KMPs. We use[MGEN](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgithub.com%2FUSNavalResearchLaboratory%2Fmgen)to generate the twinned traffic traces and apply five different slicing configutaions, and two different schedualing policies.
We emulate a 5G network with a base station and 8 User Equipments (UEs) in the dense urban scenario of Rome, Italy. We consider a multi-slice scenario in which the users are statically assigned to a slice of the network. We use MGEN to generate the downlink traffic for the UEs, which are assigned to different classes. UEs 1-4 request enhanced Mobile Broadband (eMBB) traffic and are allocated to slice 0, while UEs 5-8 request Ultra-reliable Low-latency Communications (URLLC) traffic and are allocated to slice 1. The UE-slice allocation is summarized in the following table.
| UE ID | UE IMSI[1](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopenrangym.com%2Fdatasets%2Fopen-ran-commercial-traffic-twinning-dataset%23myfootnote1) | Traffic Type |
| --- | --- | --- |
| 1 | 001010123456002 | eMBB |
| 2 | 001010123456003 | eMBB |
| 3 | 001010123456004 | eMBB |
| 4 | 001010123456005 | eMBB |
| 5 | 001010123456006 | URLLC |
| 6 | 001010123456007 | URLLC |
| 7 | 001010123456008 | URLLC |
| 8 | 001010123456009 | URLLC |

UE ID
UE IMSI[1](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopenrangym.com%2Fdatasets%2Fopen-ran-commercial-traffic-twinning-dataset%23myfootnote1)
Traffic Type
1
001010123456002
eMBB
2
001010123456003
eMBB
3
001010123456004
eMBB
4
001010123456005
eMBB
5
001010123456006
URLLC
6
001010123456007
URLLC
7
001010123456008
URLLC
8
001010123456009
URLLC
Traffic is twinned from real-world traces from base stations in a suburban area of Madrid, covering three different spectrum bands (816 MHz, 1835 MHz, and 2650 MHz). For the same traffic and slicing configuration, we experiment with the proportionally fair and round-robin scheduling policies. The dataset contains five different slicing configurations, each showing how the 50 PRBs (10 MHz of spectrum) are allocated between the two slices. Details on the slice resource allocations in each of the considered slicing configurations are summarized in the following table.
| Slice Resource Allocation | eMBB Slice PRBs | URLLC Slice PRBs |
| --- | --- | --- |
| slicing 1 | 9 | 41 |
| slicing 2 | 21 | 29 |
| slicing 3 | 30 | 20 |
| slicing 4 | 39 | 11 |
| slicing 5 | 50 | 0 |

Slice Resource Allocation
eMBB Slice PRBs
URLLC Slice PRBs
slicing 1
9
41
slicing 2
21
29
slicing 3
30
20
slicing 4
39
11
slicing 5
50
0
The dataset can be found[at this link](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgithub.com%2Fwineslab%2Fopen-ran-commercial-traffic-twinning-dataset).
If you use this dataset, please reference the following paper:
L. Bonati, R. Shirkhani, C. Fiandrino, S. Maxenti, S. D'Oro, M. Polese, T. Melodia,*"Twinning Commercial Network Traces on Experimental Open RAN Platforms,"*in Proceedings of ACM WiNTECH, Washington, DC, USA, November 2024.[[pdf]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fdl.acm.org%2Fdoi%2Fpdf%2F10.1145%2F3636534.3697320)
[1](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopenrangym.com%2Fdatasets%2Fopen-ran-commercial-traffic-twinning-dataset): The UE IMSI is listed without the two leading zeros in the CSV files reported by the base station.[](mailto:melodia@northeastern.edu?cc=m.polese@northeastern.edu,s.doro@northeastern.edu,l.bonati@northeastern.edu&subject=[OpenRAN Gym])[](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.linkedin.com%2Fcompany%2Finstitute-for-the-wireless-internet-of-things-at-northeastern-university%2F)
[About](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopenrangym.com%2Fother%2Fabout)[WiNES Lab](https://www.google.com/url?sa=E&q=https%3A%2F%2Fece.northeastern.edu%2Fwineslab%2F)[Open6G](https://www.google.com/url?sa=E&q=https%3A%2F%2Fopen6g.net%2F)[AI EDGE Institute](https://www.google.com/url?sa=E&q=https%3A%2F%2Faiedge.osu.edu%2F)
[Northeastern Institute for Intelligent Networked Systems](https://www.google.com/url?sa=E&q=https%3A%2F%2Finsi.northeastern.edu%2F)
OpenRAN Gym is partially supported by the U.S. National Science Foundation under Grants CNS-1925601, CNS-2120447, and CNS-2112471, by the U.S. Office of Naval Research under Grant N00014-20-1-2132, and by OUSD (R&E) through Army Research Laboratory Cooperative Agreement Number W911NF-19-2-0221 and W911NF-24-2-0065. This project is also partially supported by the National Telecommunications and Information Administration (NTIA)'s Public Wireless Supply Chain Innovation Fund (PWSCIF) under Award No. 25-60-IF054.
© 2026 All rights reserved.
[Powered by Odin](https://www.google.com/url?sa=E&q=https%3A%2F%2Fgithub.com%2FTeaGuns%2Fodin)