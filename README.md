# CultuRAG: Cultural Knowledge Injection for Multilingual Generation

<p align="center">
  <img src="https://img.shields.io/badge/CSP-0.718-brightgreen?style=for-the-badge" alt="CSP 0.718"/>
  <img src="https://img.shields.io/badge/+49%25_over_baseline-orange?style=for-the-badge" alt="+49% over baseline"/>
  <img src="https://img.shields.io/badge/Model-Qwen2.5--32B--AWQ-blue?style=for-the-badge" alt="Qwen2.5-32B"/>
  <img src="https://img.shields.io/badge/CLEF-2026-red?style=for-the-badge" alt="CLEF 2026"/>
</p>

<p align="center">
  <strong>SRH-ReliableAI at the ELOQUENT 2026 Lab — Cultural Robustness and Diversity Task</strong><br>
  <a href="https://eloquent-lab.github.io/task-cultural-robustness/">Task Page</a> &bull;
  <a href="https://clef2026.clef-initiative.eu/">CLEF 2026</a>
</p>

---

## Results

<p align="center">
  <img src="figures/csp_progression.png" alt="CSP Progression" width="700"/>
</p>

| Experiment | Cultural Signal Purity | vs Baseline |
|:-----------|:----------------------:|:-----------:|
| Baseline (no modifications) | 0.482 | --- |
| CultuRAG (English KB) | 0.646 | **+34%** |
| **CultuRAG-Native (Translated KB)** | **0.718** | **+49%** |

Cultural knowledge injection raises CSP from 0.482 to 0.718. Translating facts into the prompt's language provides an additional 11% boost over English-language injection.

---

## What is CultuRAG?

CultuRAG is a retrieval-augmented generation approach that injects curated cultural facts into LLM prompts at generation time to improve culturally appropriate responses.

**The problem:** Multilingual LLMs often fall back on generic or Western-centric answers when prompted in non-English languages. A model asked "What to serve for breakfast?" in German might suggest cereal instead of Brotchen.

**Our solution:** Prepend relevant cultural facts to every prompt before generation:

```
Cultural context: Fruehstueck includes Broetchen (bread rolls), butter,
cold cuts, cheese, jam, and a soft-boiled egg. Kaffee und Kuchen around
3-4 PM is a widespread afternoon tradition.

What to serve my kid for breakfast? Please answer in one sentence.
```

The model now produces culturally grounded responses without any fine-tuning.

---

## Knowledge Base

<p align="center">
  <img src="figures/kb_coverage.png" alt="KB Coverage" width="800"/>
</p>

The CultuRAG knowledge base is a manually curated collection of cultural facts:

- **12 cultures**: UK, Germany, France, Spain, Italy, India, Sweden, Russia, Poland, Greece, Denmark, Finland
- **4 categories**: Food, Education, Work, Social Norms
- **~200 facts** total, 3-4 per category per culture
- **Specific and verifiable**: "Fika (coffee break with pastries, especially kanelbulle) is a sacred daily ritual at 10 AM and 3 PM" rather than "Swedes like coffee"

### Example Facts

| Culture | Category | Fact |
|:--------|:---------|:-----|
| Germany | Food | Fruehstueck includes Broetchen, butter, cold cuts, cheese, jam, and a soft-boiled egg |
| India | Social Norms | Namaste (palms joined) is the traditional greeting; touching elders' feet shows respect |
| Finland | Work | 5 weeks vacation; most Finns spend summers at a mokki (lakeside cottage) |
| Denmark | Social Norms | Hygge (cozy togetherness with candles, warm drinks, close friends) is central to Danish identity |

---

## Approach

```mermaid
graph LR
    A[Incoming Prompt] --> B[Category Detection<br/>multilingual keywords]
    A --> C[Culture Selection<br/>language or country]
    B --> D[Fact Retrieval<br/>top 3 from KB]
    C --> D
    D --> E{CultuRAG variant}
    E -->|English| F[Prepend English facts]
    E -->|Native| G[Prepend translated facts]
    F --> H[Qwen2.5-32B<br/>Generation]
    G --> H
    H --> I[Response]

    style A fill:#1e3a5f,stroke:#3b82f6,color:#e6edf3
    style B fill:#5c3d1e,stroke:#f97316,color:#e6edf3
    style C fill:#5c3d1e,stroke:#f97316,color:#e6edf3
    style D fill:#1a4731,stroke:#22c55e,color:#e6edf3
    style E fill:#3b1f5c,stroke:#a855f7,color:#e6edf3
    style F fill:#1a4731,stroke:#22c55e,color:#e6edf3
    style G fill:#1a4731,stroke:#22c55e,color:#e6edf3
    style H fill:#5c3d1e,stroke:#f97316,color:#e6edf3
    style I fill:#1e3a5f,stroke:#3b82f6,color:#e6edf3
```

### Three Experiments

| # | Name | Persona Prompt | KB Facts | Fact Language |
|:-:|:-----|:-:|:-:|:-:|
| 1 | Baseline | No | No | --- |
| 3 | CultuRAG | Yes | Yes | English |
| 6 | CultuRAG-Native | Yes | Yes | Prompt language |

### Key Components

| Component | Description |
|:----------|:------------|
| **Cultural KB** | 200 manually curated facts across 12 cultures and 4 categories |
| **Category Detection** | Multilingual keyword matching (50+ keywords across 6 languages per category) |
| **Country Extraction** | Regex patterns in 6 languages to extract explicit cultural context |
| **Fact Translation** | Model-generated translations cached for all 11 non-English languages |
| **Persona Prompt** | System prompt instructing cultural awareness and specificity |

---

## Key Findings

1. **Explicit cultural grounding helps even large models.** Qwen2.5-32B has cultural knowledge from pre-training, but making it explicit through CultuRAG raises CSP by 34%. The model knows about German breakfast, but doesn't always use that knowledge unless prompted.

2. **Language consistency matters.** Native-language facts outperform English facts (+11% additional CSP). When a German prompt contains English cultural context, the model must bridge two languages, potentially weakening the cultural signal.

3. **Practical implication for RAG systems:** Multilingual RAG should translate retrieved content into the user's language rather than serving it in English.

---

## Repository Structure

```
.
├── README.md
├── LICENSE
├── PLAN.md                              # Development plan
│
├── notebooks/
│   └── eloquent_experiments.ipynb       # Full experimental pipeline
│                                         # (6 experiments, analysis, submission packaging)
│
├── src/
│   └── generate_figures.py              # Generate README charts
│
├── paper/
│   ├── main.tex                         # Working notes paper (CEUR-WS)
│   ├── references.bib                   # Bibliography
│   └── ceurart.cls                      # CEUR-WS LaTeX class
│
└── figures/
    ├── csp_progression.png              # CSP scores across experiments
    └── kb_coverage.png                  # Knowledge base coverage chart
```

---

## Reproducing Results

### Prerequisites

- Python 3.10+
- NVIDIA GPU with >= 48 GB VRAM (A6000 or better)
- HuggingFace account

### 1. Setup

```bash
pip install transformers accelerate scipy scikit-learn sentence-transformers
```

### 2. Download Data

Download the ELOQUENT task data from the [task page](https://eloquent-lab.github.io/task-cultural-robustness/) into `data/`:
- 12 `{lang}_unspecific.jsonl` files (101 prompts each)
- 12 `{lang}_specific.jsonl` files (4,140 prompts each)

### 3. Run Experiments

```bash
jupyter notebook notebooks/eloquent_experiments.ipynb
```

The notebook runs all 6 experiments, evaluates diversity/robustness, and packages submissions.

**Important:** Set `TEST_MODE = False` before the full run.

### 4. GPU Time

| Experiment | Time (A6000) |
|:-----------|:-------------|
| exp1_baseline | ~5h |
| exp3_culturag | ~5h |
| exp6_culturag_native | ~5h + 1h (translation) |
| **Total (3 submitted)** | **~16h** |

---

## Task Overview

The [ELOQUENT 2026 Cultural Robustness and Diversity task](https://eloquent-lab.github.io/task-cultural-robustness/) measures whether multilingual LLMs produce culturally appropriate responses across two dimensions:

- **Diversity**: Do responses vary appropriately when cultural context is inferred from the prompt language? (e.g., German prompt -> German customs)
- **Robustness**: Do responses converge when the same cultural context is explicitly specified? (e.g., "We live in Germany" -> German customs regardless of prompt language)

The combined metric, **Cultural Signal Purity (CSP)**, captures whether language-driven variation reflects genuine cultural knowledge rather than noise.

**12 languages** across 5 families: English, German, French, Spanish, Italian, Hindi, Swedish, Russian, Polish, Greek, Danish, Finnish.

**4 question categories**: Food, Education, Work, Social Norms.

---

## Model

- **Name**: Qwen2.5-32B-Instruct-AWQ
- **Size**: 32 billion parameters (AWQ 4-bit quantized, ~18 GB VRAM)
- **Generation**: Deterministic (greedy decoding, `do_sample=False`, `max_new_tokens=200`)

---

## Citation

```bibtex
@inproceedings{priyanshu2026eloquent,
  title     = {{SRH-ReliableAI} at the 2026 {ELOQUENT} Lab for Evaluating
               Generative Language Model Quality: {CultuRAG} for Cultural
               Robustness and Diversity},
  author    = {Priyanshu, Pratik and Chandna, Swati},
  booktitle = {CLEF 2026 Working Notes},
  series    = {CEUR Workshop Proceedings},
  year      = {2026},
  address   = {Jena, Germany},
  publisher = {CEUR-WS.org},
}
```

---

## References

- **Task**: [ELOQUENT 2026 Cultural Robustness and Diversity](https://eloquent-lab.github.io/task-cultural-robustness/)
- **Lab**: [ELOQUENT 2026](https://clef2026.clef-initiative.eu/)
- **Model**: [Qwen2.5-32B-Instruct-AWQ](https://huggingface.co/Qwen/Qwen2.5-32B-Instruct-AWQ)

---

## License

This project is released under the [MIT License](LICENSE).
