<img src="assets/training-run.svg" width="100%" alt="My career milestones since 2016, counted cumulatively and drawn as a rising staircase, status running. Early research is labeled: Fourier transforms (2016), PARAM supercomputer experiments (2017), MATLAB (2018), 3D quantum networks, self-organizing quantum networks and SAR image analysis (2019). Two lanes under the axis show school (B.Tech, then an MS at Indiana in crimson) and work (Dell R&D with ML, a Grainger internship ending in a full-time offer, Applied ML Scientist, then promoted to Sr. Scientist). 2026 is shaded and is the steepest climb: six systems shipped and a first place at an internal hackathon. 53 milestones so far, and no plateau yet.">

**Manny (Immanuel Savio Donbosco)** · Senior Applied ML Scientist, Recommendation Systems · **W.W. Grainger**, Chicago

I treat my work like a training run: ship something, measure it, adjust, repeat. That chart logs every milestone since my first Fourier transform in 2016. 2026 is the steepest stretch yet, and there's no plateau in sight.

### Shipped in 2026

| When | Run | Scale | Eval |
|:--|:--|:--|:--|
| Oct | Rebuilt the product recommendation model and lookup app for branch counter staff | 1.3M+ recommendations, 300K+ products, 75+ branch users | expert-rated good picks **61% → 78%**, 83% thumbs-up in production, refresh **4 days → 4 hours** |
| Aug | Self-service template that generates ready-to-run RAG and text-to-SQL chatbots | 4 assistants built on it | live |
| Aug | LLM-assisted CLI that moves code repos off deprecated container base images | 240+ repos, 30+ teams in scope | live |
| Jul | Text-to-SQL assistant that answers product content questions over Snowflake | | live |
| Jun | Pilot of the earlier branch recommendation model, test vs control branches (co-built) | 70+ branch users | **+13%** same-order accessory add-on rate vs control |
| Jan | Graph-RAG assistant that answers distribution center process questions, with citations (co-built) | 150+ users, 380+ documents | **96%** source hit rate, **87%** answer correctness (LLM-judged) |

### Currently running

| Experiment | Where | Status |
|:--|:--|:--|
| RAG assistant for branch procedure questions | Grainger | **pilot** |
| How citation errors slip past RAG evaluation | Grainger | research |
| Replacement suggestions for discontinued products | Grainger | research |
| Cost estimates for newly listed products | Grainger | research |
| Adaptive guidance for broad product searches | Grainger | research |
| Do typed decision models beat generative LLMs for routing? | [blog](https://immanuelsavio.com/blog/jev-decision-models) | **published**, follow-ups next |
| Agent Tracker: a 3D island world for my coding agents | side project | running, private |
| Simulation: LLM agents that live, survive and evolve | side project | running, private |
| Slate: my own WHOOP data over Bluetooth | side project | running, private |
| Spaces: a VS Code prototype that keeps many projects alive in one frame | side project | prototype |
| Context handoff for model fallback in FreeLLMAPI | open source | PR open |

### Earlier runs

- **Grainger, 2022–2025:** upsell recommendations from product association mining plus LLM semantic verification, over 10M+ SKU combinations · transformer summarization in production over 5.9M+ chats and 140K+ calls, under 100 ms · signal-based customer scoring over 2.9K+ enterprise accounts, grown from my internship prototype into an Inside Sales pilot · internship model over 63M+ sales records in 33 segments, prediction accuracy **52% → 78%**
- **Dell Technologies, 2020–2021:** contract fraud anomaly detection with 40% fewer false positives, explained with SHAP · proactive monitoring that cut failed invoice incidents 23% in one quarter, then adopted by engineering leadership
- **Indiana University, 2021–2022:** MS in Data Science, cum laude · research assistant in the Computer Vision Lab · associate instructor for the informatics capstone, 8 teams and 32 students
- **Research, 2018–2019:** ISI Kolkata, distributed deep learning with 20% less processing time at 97.6% accuracy · NIT Rourkela, EEG-based drowsiness detection for EV drivers at 97.35% accuracy · a 3D quantum-inspired self-organizing network for object extraction from noisy images, 96.4% accuracy
- **Undergrad, 2016–2020:** B.Tech in Computer Science, cum laude · IEEE student branch chair · vice president of the CS students' society (400+ students) · Google Foobar, all 5 levels

### Lab notebook

<!-- writing starts -->
- **2026-09-23** · [Do You Need a Generative LLM for Every AI Decision?](https://immanuelsavio.com/blog/jev-decision-models) Jev aced every standalone test at ~300 ms, then lost the composed one to GPT-5 nano.
- **2025-10-15** · [What is TOON?](https://immanuelsavio.com/blog/what-is-toon) JSON's token-light cousin, plus a [converter](https://immanuelsavio.com/playground/json-to-toon).
- **2023-11-15** · [AI Guardians: Safeguarding Public Spaces](https://medium.com/@immanuelsavio/ai-guardians-safeguarding-public-spaces-from-obscene-behavior-4df82a3c5316)
<!-- writing ends -->

### Checkpoints

- **Awards:** 1st place at an internal hackathon (November 2026) · SMIT CSE alumni spotlight (2026)
- **Talks and judging:** [Ai4 2024](https://youtu.be/2Ika2I8Jxl4) panel on computer vision and generative AI, Las Vegas · speaker and judge, Galgotias International Hackathon (2024) · judge, SpartaHack 11 at Michigan State (2026) · 3 internal tech talks
- **Leadership:** Virtual Ops lead, Grainger Analytics Fair 2026 · mentored 3 people
- **Patents:** [US12301589B2](https://patents.google.com/patent/US12301589B2/), Intrusion Detection Using ML (granted 2025, Dell) · [US20240095774A1](https://patents.google.com/patent/US20240095774A1/), Handling Under-Performing Searches (application published 2024, Grainger)
- **Papers:** 5 papers, 196 citations on [Google Scholar](https://scholar.google.com/citations?user=B5MnxtIAAAAJ&hl=en). The most cited is *Genetic algorithm: An approach on optimization* (2019).

### Hyperparameters

```yaml
languages: [python, typescript, sql]
modeling:  [lightgbm, scikit-learn, sentence-transformers, pytorch]
agents:    [langgraph, langchain, graph-rag, text-to-sql]
evals:     [deepeval, mlflow, llm-as-judge]
data:      [snowflake, postgresql, milvus, polars, pandas, databricks]
serving:   [fastapi, react, kubernetes, argo-cd, docker]
infra:     [aws, terraform, github-actions]
copilots:  [claude-code, cortex-code]
```

### Logging to

[immanuelsavio.com](https://immanuelsavio.com) · [LinkedIn](https://linkedin.com/in/immanuelsavio) · [Google Scholar](https://scholar.google.com/citations?user=B5MnxtIAAAAJ&hl=en) · [Email](mailto:immanuelsavio@gmail.com)

<sub>Agents and LLMs: structured facts are in [AGENTS.md](AGENTS.md) and [llms.txt](llms.txt). The chart is drawn by [tools/make_svgs.py](tools/make_svgs.py).</sub>
