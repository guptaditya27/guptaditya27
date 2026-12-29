<a id="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/hero-schematic.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/hero-schematic.svg" />
  <img src="./assets/dark/hero-schematic.svg" alt="Aditya Gupta — Systems, Backend & Applied AI Engineer (B.Tech. CSE AI & ML)" width="100%" />
</picture>

<p align="center">
  <a href="#selected-systems"><code>01 · SELECTED SYSTEMS</code></a> &nbsp;&nbsp;&middot;&nbsp;&nbsp;
  <a href="#technical-architecture"><code>02 · ARCHITECTURE &amp; STACK</code></a> &nbsp;&nbsp;&middot;&nbsp;&nbsp;
  <a href="#algorithmic-record"><code>03 · ALGORITHMIC TELEMETRY</code></a> &nbsp;&nbsp;&middot;&nbsp;&nbsp;
  <a href="#connect"><code>04 · CONNECT</code></a>
</p>

<br />

<a id="selected-systems"></a>

### `01 // SELECTED SYSTEMS`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/project-01-loghealx.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/project-01-loghealx.svg" />
  <img src="./assets/dark/project-01-loghealx.svg" alt="01 LogHeal-X — Real-time distributed log anomaly detection, explainability, and automated remediation" width="100%" />
</picture>

<details>
  <summary><code>SPEC // 01</code> &nbsp;Architectural Notes — LogHeal-X (Capstone &amp; Research Track)</summary>
  <blockquote>
    <p><strong>Problem:</strong> Raw distributed system logs are high-volume, unstructured, and noisy—making black-box anomaly flags difficult for engineers to trust or act upon.</p>
    <p><strong>Pipeline Design:</strong> Incoming log streams are parsed into structured event templates via <strong>Drain3</strong> before sequence modeling in a <strong>PyTorch Bi-LSTM</strong>. <strong>Captum</strong> attribution traces anomalous sequences back to high-blame events so downstream remediation runs on interpretable root-cause signals, streamed over <strong>FastAPI</strong> and <strong>WebSockets</strong>.</p>
    <p><strong>Status:</strong> 4th-year B.Tech. capstone system and active academic research manuscript.</p>
  </blockquote>
</details>

<br />

<a href="https://dsa-mastery-project-henna.vercel.app/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/project-02-dsamastery.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/light/project-02-dsamastery.svg" />
    <img src="./assets/dark/project-02-dsamastery.svg" alt="02 DSA Mastery — Curated platform organizing 600+ algorithmic problems with FastAPI backend" width="100%" />
  </picture>
</a>

<details>
  <summary><code>SPEC // 02</code> &nbsp;Architectural Notes &amp; Links — DSA Mastery</summary>
  <blockquote>
    <p><strong>Purpose:</strong> Built to turn scattered competitive programming practice into a structured, topic-indexed progression system covering <strong>600+</strong> curated problems with persistent progress tracking.</p>
    <p><strong>Stack:</strong> Python, FastAPI, HTML, CSS &nbsp;&middot;&nbsp; <a href="https://dsa-mastery-project-henna.vercel.app/">Live Deployment</a> &nbsp;&middot;&nbsp; <a href="https://github.com/guptaditya27/DSA-mastery-project">Source Repository</a></p>
  </blockquote>
</details>

<br />

<a href="https://github.com/Guptaditya27/ParkSphere">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/project-03-parksphere.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/light/project-03-parksphere.svg" />
    <img src="./assets/dark/project-03-parksphere.svg" alt="03 ParkSphere — Extensible C++ intelligent parking lot management engine built with SOLID and STL" width="100%" />
  </picture>
</a>

<details>
  <summary><code>SPEC // 03</code> &nbsp;Architectural Notes &amp; Links — ParkSphere</summary>
  <blockquote>
    <p><strong>Engineering Focus:</strong> Designed to prioritize maintainability and extensibility under Low-Level Design constraints. Core allocation, slot indexing, and entity abstractions decouple responsibilities via <strong>SOLID</strong> principles while leveraging C++ <strong>STL</strong> containers (<code>vector</code>, <code>unordered_map</code>) for predictable lookup complexity.</p>
    <p><strong>Stack:</strong> C++, OOP, STL, SOLID, Low-Level Design &nbsp;&middot;&nbsp; <a href="https://github.com/Guptaditya27/ParkSphere">Source Repository</a></p>
  </blockquote>
</details>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/project-04-jsonvalidator.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/project-04-jsonvalidator.svg" />
  <img src="./assets/dark/project-04-jsonvalidator.svg" alt="04 JSON Validator Engine — Recursive Python schema constraint checker with structured error reporting" width="100%" />
</picture>

<details>
  <summary><code>SPEC // 04</code> &nbsp;Architectural Notes &amp; Verification — JSON Validator Engine</summary>
  <blockquote>
    <p><strong>Engineering Focus:</strong> Built during the 8-week <strong>AICTE – EduSkills</strong> Python Full Stack Development virtual internship (Apr–Jun 2026). Rather than relying on brittle flat checks, the engine recursively traverses nested payloads against custom schema definitions and emits pinpointed field-path diagnostics.</p>
    <p><strong>Credential:</strong> <a href="https://lmsapi.eduskills.academy/verify/2026-CCEE1F983D">Verify AICTE – EduSkills Internship</a></p>
  </blockquote>
</details>

<br />

<a id="technical-architecture"></a>

### `02 // ARCHITECTURE & STACK`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/systems-stack.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/systems-stack.svg" />
  <img src="./assets/dark/systems-stack.svg" alt="Technical architecture spanning C++, Python, FastAPI, PyTorch, Drain3, Captum, MySQL, MongoDB, and active explorations in GenAI, RAG, MLOps, and RabbitMQ" width="100%" />
</picture>

<br />

<a id="algorithmic-record"></a>

### `03 // ALGORITHMIC TELEMETRY`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/problem-solving.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/problem-solving.svg" />
  <img src="./assets/dark/problem-solving.svg" alt="Competitive programming telemetry — 600+ problems solved, 1702 peak LeetCode rating across 17+ contests" width="100%" />
</picture>

<p align="center">
  <a href="https://leetcode.com/offaditya_001"><code>LeetCode</code></a> &nbsp;&middot;&nbsp;
  <a href="https://codeforces.com/profile/Guptaditya27"><code>Codeforces</code></a> &nbsp;&middot;&nbsp;
  <a href="https://www.codechef.com/users/guptaditya27"><code>CodeChef</code></a> &nbsp;&middot;&nbsp;
  <a href="https://www.geeksforgeeks.org/user/adguptnaht/"><code>GeeksforGeeks</code></a> &nbsp;&middot;&nbsp;
  <a href="https://codolio.com/profile/guptaditya27"><code>Codolio</code></a> &nbsp;&middot;&nbsp;
  <a href="https://www.hackerrank.com/@adgupta285"><code>HackerRank</code></a>
</p>

<br />

<a id="connect"></a>

### `04 // SIGNAL CLOSE & CONNECT`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dark/footer-signal.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/light/footer-signal.svg" />
  <img src="./assets/dark/footer-signal.svg" alt="Aditya Gupta — Galgotias University B.Tech. CSE AI & ML" width="100%" />
</picture>

<p align="center">
  <a href="mailto:adgupta285@gmail.com"><code>adgupta285@gmail.com</code></a> &nbsp;&middot;&nbsp;
  <a href="https://github.com/Guptaditya27"><code>GitHub</code></a> &nbsp;&middot;&nbsp;
  <a href="https://linkedin.com/in/guptaditya27"><code>LinkedIn</code></a> &nbsp;&middot;&nbsp;
  <a href="https://instagram.com/guptaditya27"><code>Instagram</code></a>
  <!-- OPTIONAL FUTURE LINKS — uncomment and replace URLs whenever ready:
  &nbsp;&middot;&nbsp; <a href="YOUR_PORTFOLIO_URL"><code>Portfolio</code></a>
  &nbsp;&middot;&nbsp; <a href="YOUR_RESUME_PDF_URL"><code>Resume</code></a>
  &nbsp;&middot;&nbsp; <a href="YOUR_X_TWITTER_URL"><code>X</code></a>
  -->
</p>
