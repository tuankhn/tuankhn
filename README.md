<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Nguyen Tuan Khang — Data Engineer · AI Engineer · DSAI" src="./assets/hero-dark.svg" width="100%" />
</picture>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/tracks-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/tracks-light.svg" />
  <img alt="Three-Pillar Engineering Focus: Data Engineering, DSAI, AI Engineering" src="./assets/tracks-dark.svg" width="100%" />
</picture>

</div>

---

### Architecture Focus · Data → Intelligence Loop

> Bridging **Data Engineering**, **Data Science / Applied AI (DSAI)**, and **AI Agent Systems** around one rule: clean data upstream prevents brittle intelligence downstream.

```mermaid
flowchart LR
    A["01 · Ingestion<br/>APIs · Logs · MySQL"] --> B["02 · ETL & Validation<br/>Python · Schema Checks"]
    B --> C["03 · Features & Modeling<br/>NumPy · Pandas · DSA"]
    C --> D["04 · AI Routing & RAG<br/>Gemini 2.5 · Groq · Prompting"]
    D --> E["05 · 2-Pass Verification<br/>Trace + Audit · Latency Guard"]
```

---

### Featured Systems & Projects

| System | Track | Stack | Highlights |
| --- | --- | --- | --- |
| [**`rikkei-lms-autopilot`**](https://github.com/tuankhn/rikkei-lms-autopilot) | **AI Engineering · Agents** | `JavaScript` `Shadow DOM` `Gemini` `Groq` | Autonomous LMS agent (`v5.3.2`) with isolated Shadow DOM control panel, multi-key pool + 5s hedged failover, 2-Pass Trace/Audit verification, and React Fiber timeline orchestration. |
| [**`ss23-fastapi-auth`**](https://github.com/tuankhn/ss23-fastapi-auth) | **Data Engineering · Backend** | `Python` `FastAPI` `MySQL` | Backend authentication & relational persistence service pairing typed API routing with MySQL data modeling. |
| [**`homework-repo-tool`**](https://github.com/tuankhn/homework-repo-tool) ★ | **Tooling · Automation** | `Python` `Git` `CLI` | Developer workflow CLI automating repository scaffolding and structured assignment submissions. |
| [**`so-ban-hang-me`**](https://github.com/tuankhn/so-ban-hang-me) | **Product · Data Apps** | `TypeScript` `Mobile Web` `PDF` | Mobile-first ledger & agricultural inventory POS generating printable PDF receipts on iOS. |
| [**`reading-hub-library`**](https://github.com/tuankhn/reading-hub-library) | **Full-Stack · Knowledge** | `JavaScript` `Web` | Interactive digital reading hub for structured document curation and lookup. |
| [**`ctdl_gt` Series (`135+` Python Repos)**](https://github.com/tuankhn?tab=repositories&language=python) | **DSAI · Algorithms** | `Python` `DSA` `SQL` | Extensive problem-solving library across stacks, queues, trees, recursion, and database systems (`KS25-CNTT6`). |

---

### Engineering Stack & Current Roadmap

<table>
  <tr>
    <td width="33%" valign="top">
      <strong>01 · Data Engineering</strong>
      <ul>
        <li><code>[x]</code> Python scripting &amp; automation</li>
        <li><code>[x]</code> SQL &amp; MySQL schema design</li>
        <li><code>[x]</code> FastAPI ingestion endpoints</li>
        <li><code>[~]</code> ETL pipelines, Airflow &amp; dbt</li>
        <li><code>[~]</code> Parquet, Lakehouse &amp; Spark</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <strong>02 · DSAI &amp; Applied ML</strong>
      <ul>
        <li><code>[x]</code> Data Structures &amp; Complexity</li>
        <li><code>[x]</code> Statistics &amp; Problem Modeling</li>
        <li><code>[~]</code> NumPy, Pandas &amp; Polars EDA</li>
        <li><code>[~]</code> Scikit-learn &amp; Experiment Tracking</li>
        <li><code>[~]</code> PyTorch &amp; Deep Learning Foundations</li>
      </ul>
    </td>
    <td width="33%" valign="top">
      <strong>03 · AI Engineering</strong>
      <ul>
        <li><code>[x]</code> Multi-Provider LLM Routing</li>
        <li><code>[x]</code> 2-Pass Self-Verification (Trace + Audit)</li>
        <li><code>[x]</code> Hedged Failover &amp; Latency Telemetry</li>
        <li><code>[~]</code> Hybrid RAG &amp; Vector Indexing</li>
        <li><code>[~]</code> Automated Agent Evals &amp; Guardrails</li>
      </ul>
    </td>
  </tr>
</table>

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/terminal-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/terminal-light.svg" />
  <img alt="tuankhn@workstation — manifest.py" src="./assets/terminal-dark.svg" width="100%" />
</picture>

<br />

<sub>
  <strong>Self-Hosted Telemetry Pipeline:</strong> Vector banners in <code>./assets/</code> are generated via Python (<code>scripts/generate_assets.py</code>) and refreshed weekly by GitHub Actions — zero external stat-card timeouts.
</sub>

</div>
