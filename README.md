<img src="assets/training-run.svg" width="100%" alt="My career drawn as a training-loss curve from 2018 to now, status running. Checkpoints: MATLAB days; genetic algorithm paper with 175 citations; Dell fraud detection with 40% fewer false positives; MS at Indiana University's computer vision lab; recommendation systems at Grainger; promoted to senior in 2025. 2026 is shaded, with a dot for each of six things shipped and a first place at an internal hackathon. Each new domain causes a small spike. The loss is still going down and has not converged.">

**Manny (Immanuel Savio Donbosco)** · Senior Applied ML Scientist, Recommendation Systems · **W.W. Grainger**, Chicago

I treat my work like a training run: ship something, measure it, adjust, repeat. Eight years in, the loss is still going down. Every spike in that chart is a new domain I had to learn from scratch.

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

### Earlier runs

- **Grainger, 2022–2025:** upsell recommendations from product association mining plus LLM semantic verification, over 10M+ SKU combinations · transformer summarization in production over 5.9M+ chats and 140K+ calls, under 100 ms · signal-based customer scoring over 2.9K+ enterprise accounts (internship)
- **Dell Technologies, 2020–2021:** contract fraud anomaly detection with 40% fewer false positives, explained with SHAP
- **Indiana University:** MS in Data Science, research assistant in the Computer Vision Lab

### Lab notebook

<!-- writing starts -->
- **2026-09-23** · [Do You Need a Generative LLM for Every AI Decision?](https://immanuelsavio.com/blog/jev-decision-models) Jev aced every standalone test at ~300 ms, then lost the composed one to GPT-5 nano.
- **2025-10-15** · [What is TOON?](https://immanuelsavio.com/blog/what-is-toon) JSON's token-light cousin, plus a [converter](https://immanuelsavio.com/playground/json-to-toon).
- **2023-11-15** · [AI Guardians: Safeguarding Public Spaces](https://medium.com/@immanuelsavio/ai-guardians-safeguarding-public-spaces-from-obscene-behavior-4df82a3c5316)
<!-- writing ends -->

### Checkpoints

- **Awards:** 1st place at an internal hackathon (November 2026)
- **Leadership:** Virtual Ops lead, Grainger Analytics Fair 2026 · mentored 3 people
- **Patents:** [US12301589B2](https://patents.google.com/patent/US12301589B2/), Intrusion Detection Using ML (granted 2025, Dell) · [US20240095774A1](https://patents.google.com/patent/US20240095774A1/), Handling Under-Performing Searches (application published 2024, Grainger)
- **Talks:** [AI4 2024, Las Vegas](https://youtu.be/2Ika2I8Jxl4) · 3 internal tech talks
- **Papers:** 196 citations on [Google Scholar](https://scholar.google.com/citations?user=B5MnxtIAAAAJ&hl=en). The most cited is *Genetic algorithm: An approach on optimization* (2019).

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
