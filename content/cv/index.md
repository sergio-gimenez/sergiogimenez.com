---
title: "CV"
description: "CV of Sergio Gimenez: software engineer for networks and infrastructure."
layout: "cv"
headline: "Software Engineer · Networks & Infrastructure"
location: "Barcelona / Teruel, Spain"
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

Software and infrastructure engineer with 6+ years building APIs, Kubernetes services, and Linux networking software, and running the infrastructure underneath. Tech lead of [ETSI OpenOP](https://oop.etsi.org)'s Federation Manager (telco edge federation) and core developer of [GÉANT](https://www.geant.org)'s Containerlab-as-a-Service (network labs on Kubernetes). I also make technology accessible to people with few resources or little technical expertise: community networks in [Senegal](https://hahatay.network) and [Namibia](/series/namibia-travel-blog-2026/), an [easy-to-use Windows-like Linux desktop](https://github.com/aucoop/AUCOOP-Mint) for refurbished laptops, and contributions to [open-source software for computer refurbishers](https://github.com/eReuse). PhD candidate in 6G networking at UPC (thesis on [6G-RUPA](https://6grupa.com) in writing, defence expected Q3 2027).

## Core Skills

Languages
: Python, Go, C, Julia, P4

Infrastructure
: Linux, Kubernetes, Docker, Helm, Ansible, CI/CD, Prometheus, Kafka, Proxmox, QEMU/KVM, NATS, LXC, OpenStack

Networking
: RINA, 5G, TCP/IP, Linux networking, OpenWrt, mesh, SDN, network virtualization

## Experience

{{< job title="Software & Infrastructure Engineer, Network Systems" org="[i2CAT Foundation](https://i2cat.net) · Barcelona, Spain" date="2020 – Present" >}}
- Built [GUPF](https://gupf.6grupa.com), a Linux 6.12 kernel user plane for [6G-RUPA](https://6grupa.com) (120 patches, C and Go) driven over PFCP by unmodified free5GC and Open5GS cores: 7.0 Gb/s in software, 0 of 66.6 M datagrams lost across 160 handovers, with a reproducible Docker + KVM build and automated VM test harness.
- Tech lead and main developer (82% of commits) of [ETSI OpenOP](https://oop.etsi.org)'s Federation Manager across 31 organizations: built the GSMA-standard API that lets operators run applications on each other's infrastructure (43 endpoints, 389 automated tests) and its deployment automation (Python, Ansible).
- Core developer of GÉANT's Containerlab-as-a-Service: browser-based, multi-user network lab platform on Kubernetes and Clabernetes, rolling out to GÉANT's European member networks.
- Built a Kubernetes monitoring and alerting platform (Prometheus, Alertmanager, Kafka, Helm) and added an AI agent (LangGraph) that investigates alerts and cites its evidence.

*Earlier at i2CAT:* **Research Engineer Intern** · 2019 – 2020. Built a P4 data-plane prototype of RINA data transfer and control elements.
{{< /job >}}

{{< job title="Lecturer (Part-time), Network Architecture" org="[Universitat Pompeu Fabra](https://www.upf.edu/) · Barcelona, Spain" date="Apr 2026 – Present" >}}
- Teach the second-year "Network Architecture" course in the BSc in Telecommunications Engineering.
{{< /job >}}

## Field Operations & Community

{{< job title="Technical Lead, Hahatay Network" org="[Hahatay](https://hahatay.network) · Gandiol, Senegal / Remote" date="2021 – Present" >}}
- Lead operations for a [rural community network](https://hahatay.network) of ~40 OpenWrt mesh routers and 40 laptops running AUCOOP-Mint, serving ~50 users per day.
{{< /job >}}

{{< job title="Technical Lead, Gochas School Network" org="[AUCOOP](https://aucoop.upc.edu) · Gochas, Namibia" date="Mar 2026" >}}
- Deployed a school network and 10 refurbished teacher laptops running [AUCOOP-Mint](https://github.com/aucoop/AUCOOP-Mint), including a custom Nama keyboard plugin, during a [10-day field deployment](/series/namibia-travel-blog-2026/) with a team of three.
{{< /job >}}

{{< job title="President" org="[AUCOOP](https://aucoop.upc.edu), UPC association for IT cooperation · Barcelona" date="2024 – Present" >}}
- Supervised 5+ student-led projects on community networks and refurbished hardware.
{{< /job >}}

## Selected Projects

### [LEOPath](https://github.com/Fundacio-i2CAT/LEOPath)

Open-source Python simulator for LEO satellite routing ([live 3D visualizer](https://fundacio-i2cat.github.io/LEOPath/cesium/)) that I maintain and lead: 400+ commits, 23 GitHub stars, and a PyPI package.

### [AgentBridge](https://agentbridge.sergiogimenez.com)

Go tool for working on one project across several AI coding subscriptions. Open source; I built it and use it daily.

### [eReuse DeviceHub](https://github.com/eReuse)

Contributor (67 commits) to eReuse's production device-reuse inventory: public device pages and environmental-impact tracking per device and batch.

### [AUCOOP-Mint](https://github.com/aucoop/AUCOOP-Mint)

Turns a fresh install of Linux Mint (based on Ubuntu) into a lightweight, Windows-like desktop for non-technical users on low-end refurbished hardware. Runs on 50+ laptops across [AUCOOP](https://aucoop.upc.edu)'s deployments.

[More projects →](/projects/)

## Education & Research

- **PhD Candidate, Computer Systems Networking and Telecommunications**
  Universitat Politècnica de Catalunya · 2024 – Q3 2027 expected (thesis in writing) · visiting researcher at Boston University ([Fall 2025](/posts/2025/research-stay-at-bu/))\
  Thesis: [6G-RUPA](https://6grupa.com), a recursive networking approach for 6G
- **MSc, Advanced Telecommunication Technologies**
  Universitat Politècnica de Catalunya · 2020 – 2022
- **BSc, Computer Systems Networking and Telecommunications**
  Universitat Politècnica de Catalunya · 2015 – 2020 · thesis at Aristotle University of Thessaloniki (2020)
- **Publications**
  First author of 4 peer-reviewed papers (plus 1 under review) and co-author on 10+ more (IEEE, EuCNC, MDPI) covering mobile network architectures, SDN/P4, and LEO satellite routing. [Full publication list](/research/) · [Google Scholar](https://scholar.google.com/citations?user=o9sbhDUAAAAJ&hl=en)

## Interests

Guitar, climbing, running, hiking, and making my own [wine](https://wine.sergiogimenez.com).
