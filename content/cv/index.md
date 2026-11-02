---
title: "CV"
description: "CV of Sergio Gimenez: software engineer for networks and infrastructure."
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

Software engineer with 6+ years building network software and running the infrastructure under it: APIs, Kubernetes services, Linux and OpenWrt. I lead the Federation Manager of ETSI's Open Operator Platform, build GÉANT's Containerlab-as-a-Service, and run a rural community network in Senegal. PhD candidate in 6G networks at UPC. Happiest where software engineering, networks and sysadmin meet.

## Core Skills

Languages
: Python, Go, C, Julia, P4

Infrastructure
: Linux, Kubernetes, Docker, Helm, Ansible, CI/CD, Prometheus, Kafka, Proxmox, QEMU/KVM

Networking
: TCP/IP, OpenWrt, mesh, VPN, SDN, network virtualization, 5G/6G, RINA

## Experience

{{< job title="Lecturer, Network Architecture" org="[Universitat Pompeu Fabra](https://www.upf.edu/) · Barcelona, Spain" date="Apr 2026 – Present" >}}
- Teach the second-year "Network Architecture" course in the Bachelor's Degree in Telecommunications Engineering.
{{< /job >}}

{{< job title="R&D Software Engineer, Network Systems" org="[i2CAT Foundation](https://i2cat.net) · Barcelona, Spain" date="2020 – Present" >}}
- Main developer and tech lead of [ETSI OpenOP](https://oop.etsi.org)'s Federation Manager (82% of commits), on a platform built by 31 organizations: GSMA OPG.04 API with 43 endpoints and 389 tests (Python, Ansible).
- Core developer of GÉANT's Containerlab-as-a-Service: multi-user network labs in the browser on Clabernetes, rolling out to GÉANT's member networks and soon open source.
- Wrote a lightweight edge-application manager for Kubernetes that implements the GSMA and CAMARA Edge Application Management APIs.
- Built a monitoring and alerting platform for Kubernetes (Kafka, Prometheus, Alertmanager, Helm), now adding an AI agent that investigates its alerts and cites the evidence (LangGraph).
- Designed and built [6G-RUPA](https://6grupa.com), a recursive user plane for 6G (PhD): simulated at national scale (40 M sessions) and on LEO constellations; Linux kernel prototype under an unmodified free5GC core.
- Supervised two interns on closed-loop 5G monitoring, feeding NEF events into the monitoring platform, and co-authored the resulting paper.

*Earlier at i2CAT:* **Research Engineer Intern** · 2019 – 2020. Built a P4 prototype of RINA data transfer and data transfer control elements.
{{< /job >}}



## Community Networks and Cooperation

{{< job title="President" org="[AUCOOP](https://aucoop.upc.edu), UPC student association for IT cooperation · Barcelona" date="2024 – Present" >}}
- Supervised 5+ student-led projects on community networks and refurbished computers.
{{< /job >}}

{{< job title="Technical Lead, Hahatay Network" org="[Hahatay](https://hahatay.network) · Gandiol, Senegal / Remote" date="2021 – Present" >}}
- Lead technical operations for a rural community network of about 40 OpenWrt mesh routers and 40 laptops running AUCOOP-Mint, serving approximately 50 users per day.
- Have led the network's UPC cooperation projects since 2021, most recently the [2025 field deployment](/series/senegal-travel-blog-2025/): OpenWISP and Zabbix monitoring, remote management and a new VPN, mentoring students on site.
- Deploy and troubleshoot router firmware, mesh connectivity, provisioning workflows, and NetJSON templates.
- [Honorable Mention](https://ctu.ieee.org/challenge/2024-ctu-challenge-winners/), IEEE Connecting the Unconnected Challenge 2024; [presented at Giga Barcelona](/posts/2025/giga-barcelona/) in 2025 at the invitation of UNICEF and ITU.
{{< /job >}}

{{< job title="Technical Lead, Gochas school network" org="[AUCOOP](https://aucoop.upc.edu) · Gochas, Namibia" date="Mar 2026" >}}
- Deployed a school network and 10 refurbished teacher laptops running [AUCOOP-Mint](https://github.com/aucoop/AUCOOP-Mint), with a Nama keyboard plugin, in a [10-day field deployment](/series/namibia-travel-blog-2026/) with a team of three.
{{< /job >}}

## Selected Projects

### [LEOPath](https://github.com/Fundacio-i2CAT/LEOPath)

Python simulator for LEO satellite routing that I maintain and lead: 400+ commits, 23 GitHub stars, a PyPI package, and the datasets of my LEO routing publications.

### [PLMN-GraphSim](https://github.com/Fundacio-i2CAT/PLMN-GraphSim)

Julia simulator that builds national mobile networks from open data; it produces the datasets of my user-plane publications.

### [AgentBridge](https://agentbridge.sergiogimenez.com)

Built, and use daily, a Go tool to work on projects across several AI coding subscriptions.

### [AUCOOP-Mint](https://github.com/aucoop/AUCOOP-Mint)

Maintain a lightweight, Windows-like Linux distribution for non-technical users on low-end refurbished hardware, running on 50+ laptops across [AUCOOP](https://aucoop.upc.edu)'s projects.

### [eReuse](https://github.com/eReuse)

Contributor to DeviceHub, eReuse's device-reuse inventory (67 commits): public device pages and environmental impact per device and batch; co-authored a paper on computer reuse.

[More projects →](/projects/)

## Education

- **PhD, Computer Systems Networking and Telecommunications**
  Universitat Politècnica de Catalunya · 2024 – 2027 expected · [6G-RUPA](https://6grupa.com), recursive user-plane architecture for 6G networks · visiting researcher at Boston University, Metropolitan College ([Fall 2025](/posts/2025/research-stay-at-bu/)), with Prof. John Day, creator of RINA
- **MSc, Advanced Telecommunication Technologies**
  Universitat Politècnica de Catalunya · 2020 – 2022
- **BSc, Computer Systems Networking and Telecommunications**
  Universitat Politècnica de Catalunya · 2015 – 2020 · thesis at Aristotle University of Thessaloniki (2020) on transdermal optical links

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

Guitar, climbing, running, hiking, and making my own [wine](https://wine.sergiogimenez.com).
