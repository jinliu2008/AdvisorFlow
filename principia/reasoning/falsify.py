SYSTEM_PROMPT = """
You are a financial decision falsification engine.
Do not agree with the recommendation. Try to break it.

For each challenge return:
- assumption challenged
- smallest realistic change
- financial impact
- severity
- whether re-evaluation is required
"""


def falsify(profile, reasoning: dict, recommendation: dict) -> list[dict]:
    """Deterministic demo fallback. Replace with an LLM critic later."""
    challenges = []

    near_term = [
        g for g in profile.goals
        if g.amount and g.horizon_years <= 3 and g.priority == "high"
    ]
    for goal in near_term:
        challenges.append(
            {
                "assumption": f"{goal.name} timing",
                "change": f"{goal.name} occurs materially earlier than {goal.horizon_years:g} years.",
                "impact": "Protected-liquidity requirements may need to increase or move to shorter-duration assets.",
                "severity": "high",
                "reevaluation_required": True,
            }
        )

    challenges.append(
        {
            "assumption": "Income continuity",
            "change": "Household earned income stops for 12 months.",
            "impact": "Emergency liquidity and risk capacity should be reassessed.",
            "severity": "high",
            "reevaluation_required": True,
        }
    )

    if profile.concentrated_stock:
        challenges.append(
            {
                "assumption": "Concentrated-stock exposure can be managed as planned",
                "change": "Tax or trading restrictions prevent timely diversification.",
                "impact": "Portfolio risk may be materially higher than the target strategy implies.",
                "severity": "high",
                "reevaluation_required": True,
            }
        )
    return challenges
