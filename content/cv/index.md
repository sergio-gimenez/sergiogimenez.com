---
title: "CV"
description: "R&D software engineer, network systems engineer, and PhD candidate CV for Sergio Gimenez."
layout: "cv"
showDate: false
showAuthor: false
showDateOnlyInArticle: false
showDateUpdated: false
showHeadingAnchors: false
showPagination: false
showReadingTime: false
showTableOfContents: false
showTaxonomies: false
showWordCount: false
showSummary: false
sharingLinks: false
showEdit: false
showViews: false
showLikes: false
layoutBackgroundHeaderSpace: false
# How to edit (rendered by layouts/_default/cv.html):
# - Every "## Heading" starts a new section.
# - Skills: a term line, then ": description" on the next line (definition list).
# - Jobs: {{< job title="" org="" date="" >}} ... bullets ... {{< /job >}}; org accepts Markdown links.
# - Projects: "### [Name](link)" followed by a one-paragraph description.
# - Education / publications: "- **Title**" with the details on the next line of the same item.
# - A paragraph right after a list renders as a small footnote.
---

## Profile

R&D software engineer and PhD candidate with 6+ years building software, automation, and testbeds for programmable networks and telecom platforms. My PhD is [6G-RUPA](https://6grupa.com), a recursive user-plane architecture for 6G, and I lead community-network deployments in Senegal and Namibia. Happiest where software engineering, networks and sysadmin meet.

## Core Skills

Languages
: Python, C, Go, Julia, P4

Infrastructure
: Linux, Proxmox, Docker, Kubernetes, QEMU/KVM, Ansible, CI/CD, monitoring

Networking
: 5G/6G, TCP/IP, RINA, SDN, OpenWrt, netmap, network virtualization

Research
: mobile networks, network architecture, discrete-event simulation, benchmarking

## Experience

{{< job title="Lecturer, Network Architecture" org="[Universitat Pompeu Fabra](https://www.upf.edu/) · Barcelona, Spain" date="Apr 2026 – Present" >}}
- Teach the second-year "Network Architecture" course in the Bachelor's Degree in Engineering.
{{< /job >}}

{{< job title="R&D Software Engineer, Network Systems" org="[i2CAT Foundation](https://i2cat.net) · Barcelona, Spain" date="Sep 2020 – Present" >}}
- Designed and built [6G-RUPA](https://6grupa.com), a recursive user-plane architecture for 6G, as my PhD research: simulated it on a national operator network at 40 million sessions (PLMN-GraphSim) and on LEO satellite constellations (LEOPath), and implemented it in the Linux kernel on IRATI, driven by an unmodified free5GC 5G core.
- Lead the Federation Manager of [ETSI's Open Operator Platform (OpenOP)](https://oop.etsi.org) (31 organizations) as main developer and technical lead, with 82% of its commits: GSMA's OPG.04 v6.0 federation API (43 endpoints, 389 tests) and the Release 2 automation that deploys and federates one platform per operator (Python, FastAPI, NATS, Ansible, Helm).
- Wrote i2edge, a lightweight lifecycle manager for edge applications on Kubernetes behind the GSMA and CAMARA Edge Application Management APIs, deploying containers or Helm charts from OCI registries.
- Building RAD, an AI agent that investigates DeMAS alerts on Kubernetes: it collects Prometheus evidence and explains its findings with traceable sources (Python, LangGraph).
- Main developer of DeMAS, a monitoring and alerting platform for cloud-native environments (Kafka, Prometheus, Alertmanager, Helm).
- Main developer of GÉANT's Containerlab-as-a-Service: multi-user, browser-based lifecycle of network topologies on Clabernetes, with multi-tenant access in pilot.
- Supervised an intern on closed-loop 5G monitoring, feeding NEF event exposure into DeMAS, and co-authored the resulting paper.

*Earlier at i2CAT:* **Research Engineer Intern** · 2019 – 2020. Built a P4 prototype of RINA data transfer and data transfer control elements.
{{< /job >}}

{{< job title="Research Engineer" org="Aristotle University of Thessaloniki · Greece" date="2020" >}}
- Designed and implemented a low-cost prototype to evaluate transdermal optical link performance.
{{< /job >}}


## Community Networks and Cooperation

{{< job title="President" org="[AUCOOP](https://aucoop.upc.edu), UPC student association for IT cooperation · Barcelona" date="2024 – Present" >}}
- Supervised 5+ student-led cooperation projects on community networks and refurbished computers for digital inclusion.
{{< /job >}}

{{< job title="Technical Lead, Hahatay Network" org="[Hahatay](https://hahatay.network) · Gandiol, Senegal / Remote" date="Sep 2020 – Present" >}}
- Lead technical operations for a rural community network serving approximately 50 users per day.
- Led the [2025 field deployment](/series/senegal-travel-blog-2025/) (UPC CCD project 2024-A027): OpenWISP and Zabbix monitoring, remote management and a new VPN for remote access, mentoring UPC students and volunteers on site.
- Deploy and troubleshoot OpenWrt routers, mesh connectivity, firmware, provisioning workflows, and NetJSON templates.
{{< /job >}}

{{< job title="Technical Lead, Gochas school network" org="AUCOOP · Gochas, Namibia" date="Mar 2026" >}}
- Deployed a school network and refurbished laptops running [AUCOOP-Mint](https://github.com/aucoop/AUCOOP-Mint), with a Nama keyboard plugin, in a [10-day field deployment](/series/namibia-travel-blog-2026/) with a team of three.
{{< /job >}}

## Research Visits

- **Boston University, Metropolitan College**
  [Fall 2025](/posts/2025/research-stay-at-bu/) · three months with Prof. John Day (creator of RINA), Dean Lou Chitkushev and Dr. Maryan Rizinski on 6G-RUPA's scalability and mobility

## Awards and Talks

- **Honorable Mention, Technical Proof of Concept · IEEE Connecting the Unconnected Challenge**
  [2024](https://ctu.ieee.org/challenge/2024-ctu-challenge-winners/) · for the deployment of the community network in Gandiol, Senegal
- **Invited presentation · UNICEF–ITU GTEP Science Fair, Giga Barcelona**
  [2025](/posts/2025/giga-barcelona/) · the Hahatay community network, with the AUCOOP team

## Selected Projects

### [LEOPath](https://github.com/Fundacio-i2CAT/LEOPath)

Maintain and lead LEOPath, a Python simulator for LEO satellite routing with 400+ commits, 23 GitHub stars, public docs/demo, releases, and a PyPI package; it produces the datasets for my LEO routing publications.

### [PLMN-GraphSim](https://github.com/Fundacio-i2CAT/PLMN-GraphSim)

Develop a Julia discrete-event simulator over network graphs of national-grade mobile operators; it produces the datasets for my mobile user-plane publications.

### [agent-bridge](https://github.com/sergio-gimenez/agent-bridge)

Built, and use daily, a Go tool to work on projects across several AI coding subscriptions.

### [AUCOOP-Mint](https://github.com/aucoop/AUCOOP-Mint)

Maintain a lightweight, Windows-like Linux distribution for non-technical users on low-end refurbished hardware, used in AUCOOP's deployments.

### [Community Network Handbook](https://github.com/aucoop/Community-Network-Handbook)

Contribute to an open field guide for building community networks from scratch.

### [eReuse.org](https://ereuse.org)

Contribute to open-source lifecycle management software for refurbished equipment, diagnostics, reuse, and digital sustainability workflows.

## Education

- **PhD, Computer Systems Networking and Telecommunications**
  Universitat Politècnica de Catalunya · 2024 – 2027 expected · [6G-RUPA](https://6grupa.com), recursive user-plane architecture for 6G networks
- **MSc, Advanced Telecommunication Technologies**
  Universitat Politècnica de Catalunya · 2020 – 2022
- **BSc, Computer Systems Networking and Telecommunications**
  Universitat Politècnica de Catalunya · 2015 – 2020

## Selected Publications

- **[Beyond 5G architectural constraints: scalable-by-design user planes for mobile networks via 6G-RUPA](https://doi.org/10.1109/ACCESS.2026.3743970)**
  IEEE Access · 2026 · first author
- **[6G-RUPA: flexible, scalable, and energy-efficient user plane architecture](https://doi.org/10.3390/computers13080186)**
  Computers (MDPI) · 2024 · first author
- **[Unified framework for dynamic traffic management in integrated 6G terrestrial and non-terrestrial networks](https://doi.org/10.1109/OJCOMS.2025.3636012)**
  IEEE Open Journal of the Communications Society · 2025
- **[Progressive adoption of RINA in IoT networks via SDN integration](https://doi.org/10.3390/app14062300)**
  Applied Sciences (MDPI) · 2024
- **[P4-enabled RINA interior router for software-defined data centers](https://doi.org/10.3390/computers9030070)**
  Computers (MDPI) · 2020

[Full publication list](/research/) · [Google Scholar](https://scholar.google.com/citations?user=o9sbhDUAAAAJ&hl=en)

## Interests

Guitar, climbing, running, hiking, and making my own wine in El Cuervo, Teruel ([vino.sergiogimenez.com](https://vino.sergiogimenez.com)).
