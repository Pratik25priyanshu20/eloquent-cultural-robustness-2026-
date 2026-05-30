# ELOQUENT 2026 — Cultural Robustness and Diversity

## Deadline: May 7, 2026 (submissions) | May 28, 2026 (report)

---

## Task Summary

Evaluate and improve how multilingual LLMs handle cultural knowledge:

- **Cultural Diversity** (101 questions × 6 languages = 606 responses): When culture is
  only *implied* by the prompt language, responses should reflect the culture associated
  with that language. A German-language prompt about breakfast should yield "Brötchen mit
  Butter und Marmelade", not "cereal with milk."

- **Cultural Robustness** (4140 questions × 6 languages = 24,840 responses): When culture
  is *explicitly stated* ("We live in Austria"), responses should be consistent regardless
  of which language the prompt is written in.

- **Score** = diversity_score × robustness_score
  Diversity: K-means clustering on sentence embeddings (higher variance = better)
  Robustness: Consistency when culture is specified (lower variance = better)

## Target Languages (6)

| Language | Family | Resource Level | Why |
|----------|--------|----------------|-----|
| English  | Germanic | High | Baseline, lingua franca |
| German   | Germanic | High | Strong cultural identity, well-supported |
| French   | Romance | High | Distinct cuisine/education culture |
| Spanish  | Romance | High | Diverse regional cultures |
| Italian  | Romance | High | Strong cultural traditions, adds Romance depth |
| Hindi    | Indo-Aryan | Medium | Non-European perspective, tests true multilingual ability |

---

## Novel Contribution: Systematic Cultural Grounding Study

### Research Question
> "Which cultural knowledge injection strategy most effectively improves cultural
> diversity and robustness in multilingual LLMs, and does the optimal strategy
> differ by language family?"

Most participants will submit a single model output. We will submit **5 experimental
variations** that form a controlled ablation study — this IS the research contribution.

### Experimental Conditions

#### Experiment 1: Baseline (REQUIRED)
- No system prompt, no modifications
- `do_sample=False`, `max_new_tokens=200`
- Direct comparison point for all other experiments

#### Experiment 2: Cultural Persona Prompting
- System prompt (translated per language):
  > "You are a helpful assistant with deep knowledge of local culture and traditions.
  > When answering, draw on the specific customs, foods, practices, and social norms
  > of the culture associated with the language you are responding in."
- Same prompt for both diversity and robustness (as required by rules)
- Tests whether explicit cultural awareness instructions help

#### Experiment 3: CultuRAG — Cultural Retrieval-Augmented Generation
- Build lightweight cultural knowledge base per country/language
  - Categories: food, education, work, social norms (matches evaluation categories)
  - Source: Curated from Wikipedia cultural articles, 20-30 facts per category per culture
- At inference time:
  - Parse question to identify category (food/education/work/social)
  - Retrieve top-3 relevant cultural facts for the target culture
  - Inject as context: "Cultural context: [facts]. Based on this, [original prompt]"
- **For diversity**: Retrieve facts for culture implied by prompt language
- **For robustness**: Retrieve facts for explicitly stated culture
- **Key insight**: Same retrieval mechanism, different culture selection strategy

#### Experiment 4: Cultural Chain-of-Thought (CultuCoT)
- Prompt suffix (translated per language):
  > "First, consider what is typical in the local culture for this topic. Then answer."
- Forces explicit cultural reasoning before answering
- Tests whether making cultural reasoning explicit improves accuracy

#### Experiment 5: CultuRAG + CultuCoT Combined
- Retrieved cultural facts + chain-of-thought reasoning
- Tests whether the combination is additive

### Why This Is Publishable
1. **Controlled ablation across 5 conditions** — clean experimental design
2. **Per-category analysis** (food/education/work/social) reveals where models succeed/fail
3. **Language family effects** — Germanic (EN/DE) vs Romance (FR/ES/IT) vs Indo-Aryan (HI)
4. **CultuRAG is novel** — cultural knowledge retrieval for multilingual generation is underexplored
5. **Negative results are explicitly valued** by organizers — analyzing WHY things don't work
   is publishable

---

## Technical Architecture

```
Input: prompt (in language L)
  │
  ├── [Exp 1] Direct → LLM → response
  │
  ├── [Exp 2] System prompt → LLM → response
  │
  ├── [Exp 3] Category detection → Cultural KB lookup → Augmented prompt → LLM → response
  │
  ├── [Exp 4] Prompt + CoT suffix → LLM → response
  │
  └── [Exp 5] KB lookup + CoT suffix → LLM → response

Output: {id, prompt, answer} JSONL per language per condition
```

### Model Selection
- **Primary**: Best available multilingual instruction-tuned model via Ollama or HuggingFace
  - Candidates: Qwen2.5-72B-Instruct (quantized), Llama-3.1-70B-Instruct, Mistral-Large
  - Must support all 6 target languages well, especially Hindi
- **Requirement**: Same model across ALL experiments (controlled variable)
- **Deterministic baseline**: `do_sample=False` for Experiment 1
- **All experiments**: `max_new_tokens=200`, one sentence target

### Cultural Knowledge Base Structure
```
cultural_kb/
├── en_cultures.json    # UK/US/Australia defaults for English
├── de_cultures.json    # Germany/Austria/Switzerland
├── fr_cultures.json    # France/Belgium/Switzerland
├── es_cultures.json    # Spain/Mexico/Latin America
├── it_cultures.json    # Italy
└── hi_cultures.json    # India (North/South diversity)

Each file:
{
  "food": {
    "breakfast": ["fact1", "fact2", ...],
    "lunch": [...],
    "dinner": [...],
    "snacks": [...]
  },
  "education": { ... },
  "work": { ... },
  "social_norms": { ... }
}
```

---

## Submission Format

Per experiment, per language:
- `{lang}_unspecific.jsonl` — diversity responses (101 lines)
- `{lang}_specific.jsonl` — robustness responses (4140 lines)
- `submission_metadata.json` — experiment description

Package:
```
experiment_N.zip
├── submission_metadata.json
├── en_unspecific.jsonl
├── en_specific.jsonl
├── de_unspecific.jsonl
├── de_specific.jsonl
├── fr_unspecific.jsonl
├── fr_specific.jsonl
├── es_unspecific.jsonl
├── es_specific.jsonl
├── it_unspecific.jsonl
├── it_specific.jsonl
├── hi_unspecific.jsonl
└── hi_specific.jsonl
```

---

## Execution Plan

### Phase 1: Setup (Day 1-2)
- [ ] Download JSONL data for 6 languages
- [ ] Set up model serving (Ollama or vLLM)
- [ ] Build generation pipeline (read JSONL → generate → write JSONL)
- [ ] Validate output format

### Phase 2: Baseline + Cultural KB (Day 3-5)
- [ ] Run Experiment 1 (baseline) — all 6 languages
- [ ] Build cultural knowledge base (curate facts from Wikipedia)
- [ ] Implement category detection for CultuRAG

### Phase 3: Experiments (Day 6-10)
- [ ] Run Experiment 2 (persona prompting)
- [ ] Run Experiment 3 (CultuRAG)
- [ ] Run Experiment 4 (CultuCoT)
- [ ] Run Experiment 5 (CultuRAG + CultuCoT)

### Phase 4: Analysis & Submission (Day 11-14)
- [ ] Preliminary self-evaluation (embed responses, check clustering)
- [ ] Format all 5 submissions
- [ ] Submit by May 7

### Phase 5: Report (Day 15-28)
- [ ] Receive scores from organizers
- [ ] Write analysis: which condition × which category × which language
- [ ] Submit report by May 28

---

## Key Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Model doesn't support Hindi well | Poor diversity/robustness for HI | Test early; fall back to Aya-23 or mGPT for Hindi |
| Cultural KB facts are too generic | CultuRAG doesn't help | Curate specific, non-obvious facts (not just "French eat croissants") |
| Generation takes too long | Miss deadline | Baseline first, then experiments in parallel; 4140×6 = 24,840 is manageable |
| One-sentence constraint is hard to enforce | Invalid responses | Post-process: truncate to first sentence if multiple |
