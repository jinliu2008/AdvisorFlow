# Principia Wealth

**Auditable decision support for wealth advisors.**

Principia Wealth is a small starter repo demonstrating a first-principles workflow for complex wealth-planning cases:

`Client profile → Facts / Goals / Constraints / Assumptions → Deterministic calculations → Candidate strategies → Stress tests → Falsification → Human review`

> Educational prototype only. It does not provide investment advice and does not execute trades.

## Design principles

- **LLM:** understand, structure, explain, challenge
- **Python:** calculate
- **Advisor:** decide
- Never invent missing client facts.
- Keep facts, assumptions, and derived claims separate.
- Every recommendation should be challengeable and auditable.

## Quick start

Requires Python 3.11+.

```bash
uv sync
uv run streamlit run app.py
```

Or with pip:

```bash
pip install -e .
streamlit run app.py
```

## Demo

The included example is a 48-year-old client with $3.2M in financial assets, an $800K home purchase in two years, college expenses, retirement goals, and concentrated employer stock.

Click **Analyze** to see:

1. Decision map
2. Protected vs. long-term capital
3. Three candidate strategies
4. Deterministic stress tests
5. **What could make this wrong?**

The starter works without an LLM. `reasoning/` contains deterministic fallback logic and prompt templates so you can later connect OpenAI, Anthropic, xAI, or another structured-output model.

## Next steps

- Replace fallback decomposition/falsification with structured LLM output.
- Add advisor feedback capture.
- Turn anonymized advisor cases into golden eval cases.
- Add tax, cash-flow, and goal-success engines.
- Add audit/event storage.
