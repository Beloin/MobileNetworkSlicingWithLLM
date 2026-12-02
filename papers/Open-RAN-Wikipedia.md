
Open RAN - Wikipedia
[Jump to content](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23bodyContent)[-]
Main menu
Main menu
move to sidebar hide
Navigation
Main page
Contents
Current events
Random article
About Wikipedia
Contact us
Contribute
Help
Learn to edit
Community portal
Recent changes
Upload file
Special pages
[WikipediaThe Free Encyclopedia](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FMain_Page)
[Search](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FSpecial%3ASearch)
Search[-]
Appearance
Donate
Create account
Log in [-]
Personal tools
Donate
Create account
Log in
## Contents
move to sidebar hide
(Top)
1 Key components Toggle Key components subsection
1.1 Near-RT RIC
1.1.1 Open Source Near-RT RICs
1.2 Non-RT RIC
1.1 Near-RT RIC
1.1.1 Open Source Near-RT RICs
1.1.1 Open Source Near-RT RICs
1.2 Non-RT RIC
2 O-RAN ALLIANCE
3 References
4 External links [-]
Toggle the table of contentsOpen RAN
[-]
2 languages
Français
한국어
[Edit links](https://www.google.com/url?sa=E&q=https%3A%2F%2Fwww.wikidata.org%2Fwiki%2FSpecial%3AEntityPage%2FQ116923275%23sitelinks-wikipedia)
Article
Talk [-]
English
Read
Edit
View history [-]
Tools
Tools
move to sidebar hide
Actions
Read
Edit
View history
General
What links here
Related changes
Upload file
Permanent link
Page information
Cite this page
Get shortened URL
Switch to legacy parser
Edit interlanguage links
Print/export
Download as PDF
Printable version
In other projects
Wikidata item
Appearance
move to sidebar hide
Text
[-] 0Small[x] 1 Standard[-] 2 Large
This page always uses small font size
Width
[x] 1Standard[-] 0 Wide
The content is as wide as possible for your browser window.
Color
[-] osAutomatic[x] day Light[-] night Dark
This page is always in light mode.
From Wikipedia, the free encyclopedia
Open radio access network standard
**Open RAN**, or**Open Radio Access Network**architecture is based on[3GPP](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2F3GPP)standards for[Radio Access Networks](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FRadio_Access_Network)(RAN) but contains many extensions, disaggregates RAN components and makes their interfaces open, aiming to improve flexibility and interoperability. RAN hardware and software are cloudified/virtualized, and it includes intelligent management (SMO).[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)
Those open interfaces aim for mixing components from different vendors and quicker deployment of new services.[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)Open RAN standardization is led by the[O-RAN ALLIANCE](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FO-RAN_Alliance%3Faction%3Dedit%26redlink%3D1).[[2]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-2)
*Cloudification*means disaggregating hardware and software, making RAN software cloud-native functions running on a general-purpose hardware.[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)
*Intelligent open management*includes automated management and orchestration systems which can utilize Artificial Intelligence and Machine Learning for life cycle management of network functions.[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)
*Open interfaces*: standardized open interfaces, such as the O-RAN ALLIANCE's specifications and 3GPP-defined interfaces, facilitate interoperability between disaggregated RAN components.[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)
## Key components
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D1)]
A Benetel open radio unit. Communicates with the distributed unit through the open fronthaul interface.
In Open RAN, the RAN is split into three main blocks: the Radio Unit (RU), the Distributed Unit (DU), and the Centralised Unit (CU).[[3]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-3)The RU performs basic RF and low-PHY functions such as precoding and[beamforming](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FBeamforming).[[4]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-%3A0-4)The DU performs additional PHY functions such as scrambling and modulation, and handles MAC and RLC functions such as radio resource allocation.[[4]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-%3A0-4)The CU handles functions such as SDAP and RRC.[[4]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-%3A0-4)
The disaggregation scheme of O-RAN according to a 7.2x functional split.
*RAN Intelligent Controller*(RIC) is an optional virtualized optimization technology for 5G. It adds programmability to a new or existing RAN and allows SON-like (Self-Optimizing Networks) capabilities. The optimization in RIC is boosted by policy-driven closed loop automation and AI/ML.[[5]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-NOR-5)In O-RAN deployments, there are the*near real-time RIC*(near-RT RIC) which operates on sub-100 millisecond intervals, and the*non real-time RIC*(non-RT RIC) which operates on intervals longer than 1 second.[[4]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-%3A0-4)The near-RT RIC houses*xApps*, which are programs that optimize functions such as beamforming, traffic steering, and power control. The non-RT RIC houses*rApps*, which manage longer-term policies such as[network slicing](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2F5G_network_slicing).[[4]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-%3A0-4)
The fronthaul is an eCPRI-based interface with various splits, the most popular being 7.2x. It connects radio units with distributed units of different vendors. It is a focus area in Open RAN.[[5]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-NOR-5)
### Near-RT RIC
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D2)]
The near-RT RIC houses xApps, which require numerous components to support their adequate and safe functioning:
Internal messaging infrastructure connects the xApps, platform services, and interface (O1, A1, E2) terminations to each other. O-RAN Alliance specifies not what technology the near-RT RIC must use, but there are certain functionalities that this internal messaging infrastructure must provide. [4]
The subscription manager allows xApps to listen to functions exposed over the E2 interface. [4]
The security sub-system prevents malicious xApps from leaking sensitive RAN data or negatively affecting RAN performance. [4]
The RAN Network Information Base (NIB) Database stores information from the E2 interface, typically KPMs from RANs and UEs. The UE-NIB contains information about UEs, specifically their identity key (UE-ID), which allows for xApps to control UEs. These NIBs may be queried through the Shared Data Layer API, usually by xApps. [4]
Conflict mitigation prevents RAN performance from being degraded by xApps making conflicting managing decisions on RANs. This is an emerging functionality and is not included in all near-RT RIC implementations. [4]
xApps are typically realized as Kubernetes or Docker containers. The O-RAN alliance only stipulates that a few KPIs are exposed to the xApps. [4]Open Source Near-RT RICs
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D3)]
Popular open source implementations of Near-RT RICs include FlexRIC[[6]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-6)and ORAN SC RIC[[7]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-7). Research is continuously being done on facilitating compliance with Open RAN standards and interoperability between RICs and RANs of different vendors.
### Non-RT RIC
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D4)]
The non-RT RIC houses rApps, which handle functions of RANs on a timescale greater than 1 second. The R1 termination connects rApps to the non-RT RIC.[[4]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-%3A0-4)
## O-RAN ALLIANCE
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D5)]
O-RAN ALLIANCE (O-RAN) was founded in 2018 by[AT&T](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FAT%26T),[China Mobile](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FChina_Mobile),[Deutsche Telekom](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FDeutsche_Telekom),[NTT DOCOMO](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FNTT_DOCOMO)and[Orange](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOrange_S.A.)to promote[open mobile](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_Mobile)networks.[[8]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-8)[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)O-RAN has over 30 operator members and almost 300 contributors.[[1]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-Er-1)
O-RAN specifications define the parts of the O-RAN Architecture, which can be used to develop Open RAN solutions.[[9]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-9)
O-RAN ALLIANCE also handles the activities of the earlier xRAN and C-RAN forums.[[5]](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%23cite_note-NOR-5)
## References
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D6)]
Jump up to: 1 2 3 4 5 6 7 "Open RAN (O RAN)". Ericsson. 2025.
↑ "O-RAN ALLIANCE e.V." O-RAN ALLIANCE e.V.
↑ "Update: Open RAN explained". Nokia.
Jump up to: 1 2 3 4 5 6 7 8 9 10 11 12 Polese, Michele; Bonati, Leonardo; D'Oro, Salvatore; Basagni, Stefano; Melodia, Tommaso (2022-08-01). "Understanding O-RAN: Architecture, Interfaces, Algorithms, Security, and Research Challenges". arXiv: 2202.01032 [ cs.NI].
Jump up to: 1 2 3 "Open RAN". Nokia.
↑ "mosaic5g / Flexric · GitLab". GitLab. Retrieved 2026-09-14.
↑ srsran/oran-sc-ric, srsRAN, 2026-09-02, retrieved 2026-09-14
↑ "About O-RAN ALLIANCE". O-RAN ALLIANCE e.V.
↑ "What We Do". O-RAN ALLIANCE e.V.
## External links
[[edit](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26action%3Dedit%26section%3D7)]
O-RAN ALLIANCE
Retrieved from "[https://en.wikipedia.org/w/index.php?title=Open_RAN&oldid=1374887067](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fw%2Findex.php%3Ftitle%3DOpen_RAN%26oldid%3D1374887067)"
[Category](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FHelp%3ACategory):
Radio technology
Hidden categories:
Articles with short description
Short description is different from Wikidata
This page was last edited on 14 September 2026, at 17:14 (UTC).
Page was rendered with Parsoid.
Text is available under the Creative Commons Attribution-ShareAlike 4.0 License; additional terms may apply. By using this site, you agree to the Terms of Use and Privacy Policy. Wikipedia® is a registered trademark of the Wikimedia Foundation, Inc., a non-profit organization.
Privacy policy
About Wikipedia
Disclaimers
Contact Wikipedia
Legal & safety contacts
Code of Conduct
Developers
Statistics
Cookie statement
Mobile view
Search
Search[-]
Toggle the table of contents
Open RAN
2 languages[Add topic](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN)[](https://www.google.com/url?sa=E&q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FOpen_RAN%3Faction%3Dedit)