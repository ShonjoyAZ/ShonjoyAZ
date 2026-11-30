<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
  <img alt="Shonjoy Chatterjee - software application engineer" src="./assets/banner-light.svg" width="100%">
</picture>

### Hi, I'm Shonjoy 👋

I'm a **Software Application Engineer at Komatsu** in Tucson, Arizona. I manage and
optimize the deployment of **fleet management, machine vision and high-precision GPS**
software on **Linux IoT devices** and **Windows VMs** at mining operations - and I do the
customer-facing half of that job too: demos, technical content, and getting people
comfortable with a platform that has a lot of moving parts.

Before Komatsu I spent almost four years at **Smart Label Solutions**, designing and
deploying **RFID systems** for retail, manufacturing and distribution sites around the
country. I studied **neuroscience** at the University of Arizona, which is where I picked
up the habit of changing one variable at a time and writing down what happened.

🌐 See the long version at **[shonjoyaz.github.io/portfolio-site](https://shonjoyaz.github.io/portfolio-site/)**

- 🔧 Day to day: field deployments, device fleets, GNSS corrections, and the scripts that make rollouts repeatable
- 🛠️ Most of what I publish here is field tooling: NMEA and RTCM analysers, RFID read pipelines, haul-cycle reporting, camera health checks
- 🏷️ Background: RFID system design, site surveys, Impinj platforms
- 🌱 Currently sharpening: Python tooling for logs and data, and a long-running algorithms practice
- 📜 Certified: MSHA training, Impinj Platform Certification, Impinj advanced use case (shipment verification), Cognex DATAMAN 150/260 install & deployment
- 📍 Tucson, Arizona

> Everything public here is my own side work and practice - not employer code.

---

## Field projects

Tools I wrote because the vendor platforms never shipped the view I needed. GNSS,
RFID, fleet telemetry and machine vision, all offline-first and standard library only.

| Project | What it is | Stack |
| :--- | :--- | :--- |
| **[nmea-toolkit](https://github.com/ShonjoyAZ/nmea-toolkit)** | Audit a GNSS receiver log: NMEA parsing, DOP to accuracy, fix quality scoring, tracks and a 0-100 position score | `Python` `GNSS` |
| **[rtk-log](https://github.com/ShonjoyAZ/rtk-log)** | Audit an RTK correction stream: RTCM3 framing and CRC-24Q, message mix, gaps, constellation coverage, and alerts when the base station coordinates go missing | `Python` `RTK` |
| **[tagstream](https://github.com/ShonjoyAZ/tagstream)** | RFID reader data: decode SGTIN and SSCC EPCs, de-duplicate flapping reads, and measure inventory accuracy against an expected list | `Python` `RFID` |
| **[fleet-health](https://github.com/ShonjoyAZ/fleet-health)** | Health-check a fleet of Linux and Windows field devices from an inventory plus telemetry snapshots, before anyone drives to site | `Python` `Linux` |
| **[haul-cycle](https://github.com/ShonjoyAZ/haul-cycle)** | Turn haul-truck telemetry into cycle times, queue time and utilisation, with per-truck comparison and outlier detection | `Python` `Mining` |
| **[camwatch](https://github.com/ShonjoyAZ/camwatch)** | Read machine-vision logs and report camera stream health: frame rate, jitter, drops, exposure clipping and reconnect churn | `Python` `Vision` |

---

## Tooling and practice

| Project | What it is | Stack |
| :--- | :--- | :--- |
| **[logtail](https://github.com/ShonjoyAZ/logtail)** | Streams and summarises JSON or plain-text logs live - useful when you are chasing a device issue at 2am | `Python` `CLI` |
| **[csv-insight](https://github.com/ShonjoyAZ/csv-insight)** | Profiles any CSV from the terminal: schema, nulls, distributions, correlations, quality score | `Python` `CLI` |
| **[schemadiff](https://github.com/ShonjoyAZ/schemadiff)** | Compares two schemas - CSV, JSONL or SQL DDL - and suggests a migration for every difference | `Python` `CLI` |
| **[repo-stats](https://github.com/ShonjoyAZ/repo-stats)** | Terminal report for any git repository: churn, authors, streaks, activity charts | `Python` `Git` |
| **[taskapi](https://github.com/ShonjoyAZ/taskapi)** | REST API with file persistence, rate limiting and an OpenAPI spec - no runtime dependencies | `Node.js` |
| **[notebox](https://github.com/ShonjoyAZ/notebox)** | Local-first markdown notes with SQLite FTS5 search and a read-only web viewer | `Python` `SQLite` |
| **[dsa-journal](https://github.com/ShonjoyAZ/dsa-journal)** | 120+ documented data structure and algorithm implementations, each self-tested | `Python` |
| **[ml-notes](https://github.com/ShonjoyAZ/ml-notes)** | Machine learning from scratch - notebooks plus a tested implementation library | `Python` `Jupyter` |
| **[py-toolbox](https://github.com/ShonjoyAZ/py-toolbox)** | Dependency-free helpers for strings, dates, files and sequences | `Python` |
| **[dotfiles](https://github.com/ShonjoyAZ/dotfiles)** | My Linux setup - bash, zsh, git, vim, tmux - one install command | `Shell` |

---

## Toolbox

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Windows](https://img.shields.io/badge/Windows%20VMs-0078D4?style=flat-square&logo=windows&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![GPS](https://img.shields.io/badge/GPS%2FGNSS-4B8BBE?style=flat-square&logo=googlemaps&logoColor=white)
![RFID](https://img.shields.io/badge/RFID-8A4B08?style=flat-square&logo=nfc&logoColor=white)

---

## By the numbers

<!-- STATS:START -->
| Repositories | Followers | Stars earned | Languages used |
| :---: | :---: | :---: | :---: |
| **20** | **0** | **0** | **4** |

<sub>Most used: `Python` · `CSS` · `JavaScript` · `Shell` - updated automatically by [`scripts/profile_stats.py`](scripts/profile_stats.py)</sub>
<!-- STATS:END -->

---

## GitHub

<p align="center">
  <img height="160" alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=ShonjoyAZ&show_icons=true&hide_border=true&include_all_commits=true&count_private=true&theme=tokyonight">
  <img height="160" alt="Most used languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=ShonjoyAZ&layout=compact&hide_border=true&langs_count=8&theme=tokyonight">
</p>

<p align="center">
  <img alt="GitHub streak" src="https://github-readme-streak-stats.herokuapp.com/?user=ShonjoyAZ&hide_border=true&theme=tokyonight">
</p>

<p align="center">
  <img alt="Contribution activity graph" src="https://github-readme-activity-graph.vercel.app/graph?username=ShonjoyAZ&bg_color=1a1b27&color=70a5fd&line=70a5fd&point=c0caf5&area=true&hide_border=true">
</p>

---

## How I work

```
site survey  →  deploy  →  verify on the device  →  document it  →  hand it over
```

Field engineering teaches you that "it works on my machine" is not a useful sentence.
What matters is whether the thing still works when it is bolted to a truck, on a network
nobody controls, three hours from the nearest coffee. I bring that same standard to my own
repos: runnable with the standard library, a test command in every README, and no
dependency you cannot explain.

---

<p align="center">
  <a href="https://github.com/ShonjoyAZ?tab=repositories">All repositories</a> ·
  <a href="https://shonjoyaz.github.io/portfolio-site/">Portfolio</a> ·
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=ShonjoyAZ&style=flat-square&color=70a5fd">
</p>
