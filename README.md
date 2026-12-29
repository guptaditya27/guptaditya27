<div align="center">
  <img src="./assets/header.svg" alt="Aditya Gupta — Systems, Backend & Algorithmic Engineering" width="100%" />
</div>

<p align="center">
  <a href="#featured-work">Selected Work</a> &nbsp;·&nbsp;
  <a href="#technical-stack">Stack</a> &nbsp;·&nbsp;
  <a href="#problem-solving">Competitive Programming</a> &nbsp;·&nbsp;
  <a href="#currently">Currently</a> &nbsp;·&nbsp;
  <a href="mailto:adgupta285@gmail.com">Contact</a>
</p>

---

I build backend systems, anomaly-detection pipelines, and clean low-level architectures in **C++** and **Python**. Currently finishing my B.Tech. in Computer Science at **Galgotias University** (Greater Noida, '27), focused on writing predictable, measurable software—from real-time log parsing to algorithmic optimization.

<br />

## Featured Work

| Project | Domain & Focus | Stack | Links |
| :--- | :--- | :--- | :--- |
| **LogHeal-X** | Real-time distributed log anomaly detection, explainability, and automated remediation. Combines template parsing with Bi-LSTM sequence modeling and attribution-based root-cause insights. | `Python` `PyTorch` `Drain3` `Captum` `FastAPI` `WebSockets` | [Repo](https://github.com/Guptaditya27/LogHeal-X) |
| **ParkSphere** | Extensible parking lot management engine engineered around SOLID principles, modular class hierarchies, and clean STL-backed lookup structures. | `C++` `OOP` `STL` `LLD` | [Repo](https://github.com/Guptaditya27/ParkSphere) |
| **DSA Mastery** | Curated practice tracker organizing 600+ algorithmic problems with fast topic filtering and persistent progress state. | `Python` `FastAPI` `HTML` `CSS` | [Live](https://dsa-mastery-project-henna.vercel.app) · [Repo](https://github.com/Guptaditya27/DSA-Mastery-Project) |
| **JSON Validator Engine** | Recursive schema constraint checker featuring custom validation rules and structured, pinpointed error reporting. Built during my AICTE–EduSkills virtual internship. | `Python` `Recursion` `Schema Design` | [Repo](https://github.com/Guptaditya27/JSON-Validator-Engine) |

<details>
<summary><b>Architectural notes — why these projects are built the way they are</b></summary>
<br />

- **LogHeal-X:** Instead of treating raw logs as noisy free text, Drain3 extracts structured log templates first, cutting vocabulary drift before feeding sequences into a Bi-LSTM. Captum attributes anomalies back to specific tokens/events so remediation logic has interpretable signals rather than black-box flags.
- **ParkSphere:** Designed explicitly to test extensibility—adding a new vehicle tier or pricing strategy requires implementing a contract rather than rewriting core allocation loops.
- **JSON Validator Engine:** Avoids regex shortcuts in favor of recursive AST-like traversal, ensuring nested type mismatches and missing required keys return exact field paths.

</details>

<br />

## Technical Stack

```text
Languages      C++  ·  C  ·  Python  ·  SQL  ·  HTML/CSS
Backend        FastAPI  ·  REST APIs  ·  WebSockets
Databases      MySQL  ·  MongoDB
AI / Systems   PyTorch  ·  Drain3  ·  Captum
Foundations    Data Structures & Algorithms  ·  OOP  ·  STL  ·  Low-Level Design  ·  DBMS
Environment    Linux/PowerShell  ·  Git  ·  VS Code  ·  LaTeX (Overleaf)
