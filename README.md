# langchain-project-4

A CLI tool built with LangChain Expression Language (LCEL) and Google Gemini that turns any technical question into a structured, two-stage engineering breakdown.

## What It Produces

For a given technical concept, the pipeline outputs two composed Pydantic-validated sections:

1. **Foundational Overview (`Explanation`)**
   - **Definition**: Concise, accurate technical definition.
   - **Problem It Solves / Necessity**: The bottleneck or limitation that motivated the concept.
   - **Explanation**: First-principles explanation of the core idea.
   - **Analogy & Practical Example**: A real-world mental model paired with a software engineering example.

2. **Technical Deep Dive (`DeepDive`)**
   - **Internal Working**: Architectural overview, key components, and an ordered step-by-step execution flow.
   - **Pros & Cons**: Concrete advantages alongside operational trade-offs and cases where it should be avoided.
   - **Industry Applications**: Real-world production use cases, adopting systems or sectors, and engineering impact.

## How Chaining & Composition Work

The project keeps prompt construction, model schemas, and execution graphs modular:

- **Prompt Composition (`src/langchain_project_4/prompts/`)**: Shared system instructions (`teacher_role`, `quality_rules` in `common.py`) combine into `base_prompt`, which is composed with stage-specific human prompts via `+` and pre-bound with `.partial(audience="software engineer")`.
- **Structured Output Chains (`src/langchain_project_4/chains/`)**: `explanation_chain` and `deep_dive_chain` each pipe a composed prompt into `llm.with_structured_output(...)` using Pydantic models (`Explanation` and `DeepDive`).
- **Pipeline Composition (`chains/pipeline.py`)**: Stage 1 (`explanation_chain`) feeds Stage 2 using `RunnablePassthrough` and `RunnableLambda`:

```text
question
  └─▶ explanation_chain (Explanation)
        ├─▶ "explanation": RunnablePassthrough()
        └─▶ "deep_dive":   prepare_deep_dive_input ──▶ deep_dive_chain (DeepDive)
```

## Project Structure

```text
src/langchain_project_4/
├── config.py              # Pydantic Settings loaded from .env (GEMINI__*)
├── llm.py                 # ChatGoogleGenerativeAI client instance
├── main.py                # CLI entrypoint (interactive prompt or CLI args)
├── models/
│   ├── explanation.py     # Explanation schema
│   └── deep_dive.py       # DeepDive, InternalWorking, IndustryApplication schemas
├── prompts/
│   ├── common.py          # Shared system role and quality rules
│   ├── explanation.py     # Stage 1 prompt composition
│   └── deep_dive.py       # Stage 2 prompt composition
├── chains/
│   ├── explanation.py     # Stage 1 LCEL chain
│   ├── deep_dive.py       # Stage 2 LCEL chain
│   └── pipeline.py        # Composed two-stage pipeline
└── utils/
    └── display.py         # Terminal formatter for Explanation + DeepDive
tests/
└── test_pipeline.py       # Unit tests for prompts, schemas, pipeline, and CLI
```

## Setup & Usage

1. **Install dependencies** (requires Python `>=3.10` and `uv`):
   ```bash
   uv sync
   ```

2. **Configure environment variables** by copying `.env.example` to `.env` and adding a valid Gemini API key:
   ```env
   GEMINI__API_KEY=your_api_key_here
   GEMINI__MODEL=gemini-2.5-flash
   GEMINI__TEMPERATURE=0.3
   GEMINI__MAX_TOKENS=4096
   GEMINI__TIMEOUT=120
   GEMINI__MAX_RETRIES=2
   ```

3. **Run the CLI** (either pass the question as an argument or use the interactive prompt):
   ```bash
   uv run qa "What is consistent hashing?"
   # or interactively:
   uv run qa
   ```

4. **Run unit tests**:
   ```bash
   uv run python -m unittest discover -s tests -v
   ```
