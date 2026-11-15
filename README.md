# Hi, I'm Shaktiman Choudhury

<!-- Theme-sensitive header banner -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="readmefile/dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="readmefile/light.svg">
  <img alt="Shaktiman Choudhury: AI agents, computer vision, bio-signals and data pipelines" src="readmefile/dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://scp619.github.io"><img src="https://img.shields.io/badge/Resume-scp619.github.io-0D9488?style=for-the-badge&logo=readdotcv&logoColor=white" alt="Resume"></a>
  <a href="https://www.linkedin.com/in/shaktiman-choudhury"><img src="https://img.shields.io/badge/LinkedIn-shaktiman--choudhury-10B981?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:priyoshaktiman@gmail.com"><img src="https://img.shields.io/badge/Email-priyoshaktiman%40gmail.com-34D399?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://doi.org/10.1109/ICCIT60459.2023.10441367"><img src="https://img.shields.io/badge/IEEE-Publication-0D9488?style=for-the-badge&logo=ieee&logoColor=white" alt="IEEE publication"></a>
</p>

## About Me

I'm a **data analyst** and **MSc (Tech) candidate in Data Analytics** at the **University of Turku**, Finland, named to the Dean's Honour List for 2025–2026. I have close to two years of professional experience building **data pipelines, warehousing and event instrumentation** for organisations in the UK and Bangladesh.

I build end-to-end systems: **local-LLM agents with retrieval and grounded, citation-checked answers**, **real-time computer vision** on a single consumer GPU, **ECG/PPG bio-signal processing and synthesis**, and the **data pipelines and APIs** underneath them. I've authored a **peer-reviewed IEEE paper**, and my master's thesis is a pipeline for generating **realistic synthetic image datasets**.

I care about numbers you can trust: every rate with its denominator, every model claim with a test behind it.

- 🔭 **Currently:** MSc thesis on synthetic image dataset generation
- 🤖 **Building:** Private, local-first AI agents (Ollama, RAG, n8n) for real workflows
- 🫀 **Also into:** Bio-signal processing and health wearables
- 🇫🇮 **Based in:** Turku, Finland, with a Finnish residence and work permit
- 💼 **Open to:** Part-time roles alongside studies now, full-time from mid-2027
- 🗣️ **Languages:** Bengali (native), English (C1–C2), Finnish (learning)

---

## Featured Projects

| Project | What it does | Stack |
| :-- | :-- | :-- |
| 🛰️ **[AstraSync](https://github.com/SCP619/AstraSync)** | Radio-spectrum screening for Traficom, built for the Since AI 2026 challenge. Parses ITU BR IFIC notices, models ITU-R P.1546 field strength (validated on 54 ITU reference cases) and satellite PFD over Finland, and flags cases for expert review. A **local AI agent** (Ollama via n8n) drafts answers grounded in case evidence, with citations and numbers checked server-side. OIDC sign-in with tenant isolation; ships as web, Windows desktop and Android apps. | Python · FastAPI · PostgreSQL · DuckDB · Parquet · React · TypeScript · Tauri · Capacitor · Ollama · n8n |
| 🧫 **[AEI: Antibiotic Efficacy Indicator](https://github.com/SCP619/aei-antibiotic-efficacy-indicator)** | Ward-level antimicrobial-resistance surveillance for the JunctionX Turku 2026 Tyks Laboratories challenge. Every rate is published with its denominator, Wilson confidence interval and suppression reason. Checked against an independent pipeline with 99 tests, which caught two real defects. | Python · DuckDB · SciPy · FastAPI · SQLAlchemy · React · GitHub Actions |
| 🧭 **[DuuniScript](https://github.com/SCP619/DuuniScript-JobHunt-AI)** | A local-first, human-supervised AI job-search assistant for Finland. Removes duplicate postings, ranks jobs with **semantic search over local embeddings** and a model that learns from your decisions, reads screenshots with OCR, and drafts CVs and cover letters checked against verified facts. Nothing is sent without approval. | Qwen · bge-m3 embeddings · Ollama · FastAPI · SQLAlchemy · React 19 · TypeScript · TanStack |
| 🏒 **[PuckLights](https://github.com/SCP619/Pucklights_App)** | Real-time computer-vision pipeline that detects goals and saves in live or recorded ice-hockey footage and cuts them into highlight reels in a cross-platform app. I led the systems work: live-speed inference on a single RTX 3060, parallelised across concurrent streams and users. | PyTorch · Ultralytics · SlowFast · OpenCV · Hugging Face · FastAPI · Flutter |
| 🫀 **[Bio-signal Synthesis (ECG / PPG)](https://github.com/SCP619/Health-wearables-analytics_synthetic-data-generation)** | Synthetic ECG and PPG generator with sinus rhythm, atrial fibrillation, ST elevation and configurable noise, plus a heart-rate extraction algorithm for raw ECG scored by MAE ([competition](https://github.com/SCP619/Health-wearables-competition)). | NumPy · SciPy Signal · WFDB |
| 🎥 **[RGB + NIR Sensor-Fusion Segmentation](https://github.com/SCP619/Computer-Vision-and-Sensor_Fusion-Comparision-between-single-stream-and-dual-stream)** | Dual-stream semantic segmentation that fuses RGB and near-infrared input, compared with single-stream baselines (87.7% test accuracy for fusion vs 87.4% for RGB only and 84.7% for NIR only). | PyTorch · torchvision · OpenCV |

<details>
<summary><b>More work</b></summary>
<br/>

- **[Step counter on an LSM6DSO IMU](https://github.com/SCP619/Step-counter-LSM6DSO):** embedded C pedometer reading a 6-axis IMU over I²C.
- **[Bone-fracture classification](https://github.com/SCP619/bone_breaker_multiclass_cnn):** multiclass CNN for X-ray fracture types in PyTorch.
- **[CIFAR-100 CNN experiments](https://github.com/SCP619/IDL-Project):** architecture and hyperparameter study in TensorFlow/Keras.
- **[LOOCV vs Nested LOOCV](https://github.com/SCP619/Binary-Random-data-LOOCV-vs-Nested-LOOCV):** shows how plain cross-validation overstates performance on random data.
- **[Finnish Household Activity Analysis](https://github.com/SCP619/Finnish-Household-Activity-Analysis-Project):** statistical analysis of the Statistics Finland Time Use Survey.

</details>

---

## Research & Publication

📄 **"Comparative Analysis of Machine Learning Techniques in Optimal Site Selection"**
*International Conference on Computer and Information Technology (ICCIT), IEEE, Dec 2023*
[DOI: 10.1109/ICCIT60459.2023.10441367](https://doi.org/10.1109/ICCIT60459.2023.10441367)

I benchmarked several supervised learning models on a shared dataset with a common set of evaluation criteria, then presented the paper and defended the method to an international audience in Cox's Bazar, Bangladesh.

---

## Tech Stack

### 🤖 AI Agents & LLMs
![LLMs](https://img.shields.io/badge/Local_LLMs-10B981?style=flat-square&logo=ollama&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-0D9488?style=flat-square&logo=ollama&logoColor=white)
![RAG](https://img.shields.io/badge/RAG_%26_Embeddings-34D399?style=flat-square&logo=databricks&logoColor=white)
![AI Agents](https://img.shields.io/badge/AI_Agents-10B981?style=flat-square&logo=probot&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-0D9488?style=flat-square&logo=n8n&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-34D399?style=flat-square&logo=huggingface&logoColor=white)
![OCR](https://img.shields.io/badge/OCR-10B981?style=flat-square&logo=googlelens&logoColor=white)

### 👁️ Deep Learning & Computer Vision
![PyTorch](https://img.shields.io/badge/PyTorch-0D9488?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-34D399?style=flat-square&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-10B981?style=flat-square&logo=keras&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-0D9488?style=flat-square&logo=opencv&logoColor=white)
![Real-time Inference](https://img.shields.io/badge/Real--time_Inference-34D399?style=flat-square&logo=nvidia&logoColor=white)
![Sensor Fusion](https://img.shields.io/badge/Sensor_Fusion-10B981?style=flat-square&logo=opencv&logoColor=white)
![Synthetic Data](https://img.shields.io/badge/Synthetic_Data-0D9488?style=flat-square&logo=databricks&logoColor=white)

### 🫀 Bio-signals & Health Tech
![ECG / PPG](https://img.shields.io/badge/ECG_%2F_PPG_Processing-34D399?style=flat-square&logo=apple-health&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy_Signal-10B981?style=flat-square&logo=scipy&logoColor=white)
![WFDB](https://img.shields.io/badge/WFDB-0D9488?style=flat-square&logo=physicsforums&logoColor=white)
![Embedded C](https://img.shields.io/badge/Embedded_C-34D399?style=flat-square&logo=c&logoColor=white)
![IMU Sensors](https://img.shields.io/badge/IMU_Sensors-10B981?style=flat-square&logo=arm&logoColor=white)

### 🗄️ Data Engineering & Analytics
![Python](https://img.shields.io/badge/Python-0D9488?style=flat-square&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-34D399?style=flat-square&logo=postgresql&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-10B981?style=flat-square&logo=duckdb&logoColor=white)
![Apache Parquet](https://img.shields.io/badge/Parquet_%2F_Arrow-0D9488?style=flat-square&logo=apacheparquet&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-34D399?style=flat-square&logo=postgresql&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-10B981?style=flat-square&logo=pandas&logoColor=white)
![Statistics](https://img.shields.io/badge/Statistical_Inference-0D9488?style=flat-square&logo=r&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-34D399?style=flat-square&logo=powerbi&logoColor=white)
![Event Analytics](https://img.shields.io/badge/GA4_·_Segment_·_PostHog-10B981?style=flat-square&logo=googleanalytics&logoColor=white)

### ⚙️ Full-Stack & Platforms
![FastAPI](https://img.shields.io/badge/FastAPI-0D9488?style=flat-square&logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-34D399?style=flat-square&logo=pydantic&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-10B981?style=flat-square&logo=sqlalchemy&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-0D9488?style=flat-square&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-34D399?style=flat-square&logo=react&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-10B981?style=flat-square&logo=tailwindcss&logoColor=white)
![Tauri](https://img.shields.io/badge/Tauri-0D9488?style=flat-square&logo=tauri&logoColor=white)
![Capacitor](https://img.shields.io/badge/Capacitor-34D399?style=flat-square&logo=capacitor&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-10B981?style=flat-square&logo=flutter&logoColor=white)

### 🔐 Engineering Practice
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-0D9488?style=flat-square&logo=githubactions&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-34D399?style=flat-square&logo=pytest&logoColor=white)
![OIDC / JWT](https://img.shields.io/badge/OIDC_%2F_JWT-10B981?style=flat-square&logo=openid&logoColor=white)
![uv](https://img.shields.io/badge/uv-0D9488?style=flat-square&logo=uv&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff_·_mypy-34D399?style=flat-square&logo=ruff&logoColor=white)
![Git](https://img.shields.io/badge/Git-10B981?style=flat-square&logo=git&logoColor=white)

---

## Experience

| Role | Organisation | Period |
| :-- | :-- | :-- |
| **Data Analyst** (contract) | Bismo Technologies Ltd., Dhaka | Oct 2024 – Jun 2025 |
| **Data Analyst** (contract) | Marketingo Bangladesh, Dhaka | May 2024 – May 2025 |
| **Data Analytics & MarTech Strategist** | Growth and Analytics, London (remote) | Sep 2023 – Apr 2024 |

<details>
<summary><b>Highlights</b></summary>
<br/>

- Built data pipelines and warehousing for newly introduced internal systems, and ran self-hosted and cloud analytics stacks for privacy-sensitive data.
- Designed analytics and marketing-technology instrumentation for new clients, and built the analytics layer for a cross-team mobile product.
- Analysed large survey datasets for a multi-partner research programme and turned the statistics into written recommendations.
- Wrote measurement plans for international clients, including custom event schemas and tag implementation, and ran product, cohort and marketing analyses.

</details>

---

## Education

🎓 **MSc (Tech), Information and Communication Technology: Data Analytics**, University of Turku, Finland *(2025 – expected 2027)*
Dean's Honour List 2025–2026 · Minor in Health Technology and Wearables

🎓 **BSc, Computer Science and Engineering**, BRAC University, Dhaka, Bangladesh *(2019 – 2022)*

📜 **Certifications:** Machine Learning Specialization (Stanford University & DeepLearning.AI) · Katonic MLOps · Google Advanced Analytics

---

## GitHub Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://activity-graph.vercel.app/graph?username=SCP619&bg_color=030712&color=94A3B8&line=10B981&point=34D399&area_color=0D9488&area=true&hide_border=true&radius=12">
    <source media="(prefers-color-scheme: light)" srcset="https://activity-graph.vercel.app/graph?username=SCP619&bg_color=FFFFFF&color=475569&line=0D9488&point=10B981&area_color=E6FFFA&area=true&hide_border=true&radius=12">
    <img alt="Contribution activity graph" src="https://activity-graph.vercel.app/graph?username=SCP619&bg_color=030712&color=94A3B8&line=10B981&point=34D399&area_color=0D9488&area=true&hide_border=true&radius=12" width="100%" />
  </picture>
</p>

<p align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://ghstats.dev/api/card?username=SCP619&bg=030712&title_color=10B981&text=94A3B8&icon_color=34D399&border_color=0D9488">
    <source media="(prefers-color-scheme: light)" srcset="https://ghstats.dev/api/card?username=SCP619&bg=FFFFFF&title_color=0D9488&text=475569&icon_color=10B981&border_color=E2E8F0">
    <img alt="GitHub stats" src="https://ghstats.dev/api/card?username=SCP619&bg=030712&title_color=10B981&text=94A3B8&icon_color=34D399&border_color=0D9488" width="48%" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://ghstats.dev/api/langs?username=SCP619&layout=grid&bg=030712&title_color=10B981&text=94A3B8&icon_color=34D399&border_color=0D9488">
    <source media="(prefers-color-scheme: light)" srcset="https://ghstats.dev/api/langs?username=SCP619&layout=grid&bg=FFFFFF&title_color=0D9488&text=475569&icon_color=10B981&border_color=E2E8F0">
    <img alt="Top languages" src="https://ghstats.dev/api/langs?username=SCP619&layout=grid&bg=030712&title_color=10B981&text=94A3B8&icon_color=34D399&border_color=0D9488" width="48%" />
  </picture>
</p>

<p align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=SCP619&theme=dark&background=030712&stroke=0D9488&ring=10B981&fire=34D399&currStreakNum=10B981&currStreakLabel=94A3B8&sideNums=94A3B8&sideLabels=94A3B8&dates=6B7280">
    <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=SCP619&theme=light&background=FFFFFF&stroke=E2E8F0&ring=0D9488&fire=10B981&currStreakNum=0D9488&currStreakLabel=475569&sideNums=475569&sideLabels=475569&dates=94A3B8">
    <img alt="GitHub streak" src="https://streak-stats.demolab.com?user=SCP619&theme=dark&background=030712&stroke=0D9488&ring=10B981&fire=34D399&currStreakNum=10B981&currStreakLabel=94A3B8&sideNums=94A3B8&sideLabels=94A3B8&dates=6B7280" />
  </picture>
</p>

---

<p align="center">
  <b>Open to roles in AI and LLM applications, machine learning, computer vision and data in Finland.</b><br/>
  <sub>The fastest way to reach me is <a href="mailto:priyoshaktiman@gmail.com">email</a> or <a href="https://www.linkedin.com/in/shaktiman-choudhury">LinkedIn</a>. My full resume is at <a href="https://scp619.github.io">scp619.github.io</a>.</sub>
</p>
