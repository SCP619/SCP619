# Hi, I'm Shaktiman Choudhury

<!-- Theme-sensitive header banner -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="readmefile/dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="readmefile/light.svg">
  <img alt="Shaktiman Choudhury: AI agents, computer vision, bio-signals and data pipelines" src="readmefile/dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://scp619.github.io/Shaktiman-Choudhury-Portfolio-Website/"><img src="https://img.shields.io/badge/Portfolio-View_site-0D9488?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio"></a>
  <a href="https://scp619.github.io"><img src="https://img.shields.io/badge/Resume-scp619.github.io-0D9488?style=for-the-badge&logo=readdotcv&logoColor=white" alt="Resume"></a>
  <a href="https://www.linkedin.com/in/shaktiman-choudhury"><img src="https://img.shields.io/badge/LinkedIn-shaktiman--choudhury-10B981?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:priyoshaktiman@gmail.com"><img src="https://img.shields.io/badge/Email-priyoshaktiman%40gmail.com-34D399?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
  <a href="https://doi.org/10.1109/ICCIT60459.2023.10441367"><img src="https://img.shields.io/badge/IEEE-Publication-0D9488?style=for-the-badge&logo=ieee&logoColor=white" alt="IEEE publication"></a>
</p>

## About Me

I’m a data analyst in Turku, Finland, and an MSc student in Data Analytics at the University of Turku. I build tools that help people review data and make decisions. I was named to the Dean’s Honour List for 2025–2026.

I started in contract analytics. I built data pipelines, analysed survey data, and helped teams decide what to measure. That work taught me to make every result easy for someone else to check. I bring that habit to my software and machine learning projects.

For my master’s thesis, I’m working on how to create realistic synthetic image datasets. I also study health technology, including wearable sensors.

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
| 🛰️ **[AstraSync](https://github.com/SCP619/AstraSync)** | A screening tool that helps reviewers identify frequency notices that could affect radio use in Finland. I implemented the radio propagation model, built screening pipelines, and checked the results. The screening run flagged 15 of 1,867 terrestrial notices and 55 of 196 space notices for review. The model reproduced all 54 reference cases with a maximum deviation of 0.000051 dB. | Python · FastAPI · PostgreSQL · DuckDB · React · TypeScript |
| 🧫 **[Antibiotic Efficacy Indicator (AEI)](https://github.com/SCP619/aei-antibiotic-efficacy-indicator)** | A dashboard that shows resistance by ward, how many samples each rate represents, and why some results are withheld. I built the statistical pipeline and wrote independent checks for its results. The 99-test suite included 48 checks against expected values and 29 checks that compared outputs. The independent validation caught two bugs. | Python · DuckDB · FastAPI · React |
| 🧭 **[DuuniScript](https://github.com/SCP619/DuuniScript-JobHunt-AI)** | A Windows app for finding jobs in Finland, reviewing matches, and tracking applications on your own PC. I built the app, from collecting job postings to tracking applications. The app brings job collection, ranking, drafts, and application tracking into one workspace. The screenshots show the workflow using sample job postings. | Python · FastAPI · SQLite · React · TypeScript · Ollama |
| 🏒 **[PuckLights](https://scp619.github.io/Shaktiman-Choudhury-Portfolio-Website/#project/pucklights)** | A team prototype that flags possible goals and saves short clips of the play around them. I built the original YOLOv8 engine and the notebook that extracts clips. The prototype produced annotated clips around possible goals. The demo shows the upload, detection, and highlight review screens. | Python · YOLOv8 · OpenCV · PyTorch · TensorRT |
| 🫀 **[Bio-signal Synthesis (ECG / PPG)](https://github.com/SCP619/Health-wearables-analytics_synthetic-data-generation)** | Synthetic ECG and PPG generator with sinus rhythm, atrial fibrillation, ST elevation and configurable noise, plus a heart-rate extraction algorithm for raw ECG scored by MAE ([competition](https://github.com/SCP619/Health-wearables-competition)). | NumPy · SciPy Signal · WFDB |
| 🎥 **[RGB + NIR Sensor-Fusion Segmentation](https://github.com/SCP619/Computer-Vision-and-Sensor_Fusion-Comparision-between-single-stream-and-dual-stream)** | Dual-stream semantic segmentation that fuses RGB and near-infrared input, compared with single-stream baselines (87.7% test accuracy for fusion vs 87.4% for RGB only and 84.7% for NIR only). | PyTorch · torchvision · OpenCV |
| 🛠️ **[Portfolio Studio](https://scp619.github.io/Shaktiman-Choudhury-Portfolio-Website/)** | A private editor for updating my portfolio and résumé. It manages projects, case studies, certifications and media, with previews and publishing to both public sites through GitHub Pages. | Python · JavaScript · GitHub Codespaces · GitHub Pages |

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

## Education

🎓 **MSc (Tech), Information and Communication Technology: Data Analytics**, University of Turku, Finland *(2025 – expected 2027)*
Dean's Honour List 2025–2026 · Thematic module in Health Technology

🎓 **BSc, Computer Science and Engineering**, BRAC University, Dhaka, Bangladesh *(2019 – 2022)*

📜 **Certifications:** Machine Learning Specialization (Stanford University & DeepLearning.AI) · Katonic MLOps · Google Advanced Analytics

---

## GitHub Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://activity-graph.vercel.app/graph?username=SCP619&bg_color=030712&color=94A3B8&line=10B981&point=34D399&area_color=0D9488&area=true&hide_border=true&radius=12&v=combined-20261211-1915">
    <source media="(prefers-color-scheme: light)" srcset="https://activity-graph.vercel.app/graph?username=SCP619&bg_color=FFFFFF&color=475569&line=0D9488&point=10B981&area_color=E6FFFA&area=true&hide_border=true&radius=12&v=combined-20261211-1915">
    <img alt="Contribution activity graph" src="https://activity-graph.vercel.app/graph?username=SCP619&bg_color=030712&color=94A3B8&line=10B981&point=34D399&area_color=0D9488&area=true&hide_border=true&radius=12&v=combined-20261211-1915" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://contribkit.app/user/scp619.svg?palette=github&v=combined-20261211-1915">
    <source media="(prefers-color-scheme: light)" srcset="https://contribkit.app/user/scp619.svg?palette=github&v=combined-20261211-1915">
    <img alt="Shaktiman Choudhury GitHub contribution calendar" src="https://contribkit.app/user/scp619.svg?palette=github&v=combined-20261211-1915" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-livid-three.vercel.app/streak?user=SCP619&theme=dark&palette=forest&motion=0&v=combined-20261211-1915">
    <source media="(prefers-color-scheme: light)" srcset="https://github-stats-livid-three.vercel.app/streak?user=SCP619&theme=light&palette=forest&motion=0&v=combined-20261211-1915">
    <img alt="GitHub contribution stats" src="https://github-stats-livid-three.vercel.app/streak?user=SCP619&theme=dark&palette=forest&motion=0&v=combined-20261211-1915" width="48%" />
  </picture>
</p>

---

<p align="center">
  <b>Open to roles in AI and LLM applications, machine learning, computer vision and data in Finland.</b><br/>
  <sub>The fastest way to reach me is <a href="mailto:priyoshaktiman@gmail.com">email</a> or <a href="https://www.linkedin.com/in/shaktiman-choudhury">LinkedIn</a>. My full resume is at <a href="https://scp619.github.io">scp619.github.io</a>.</sub>
</p>
