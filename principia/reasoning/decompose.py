from principia.schemas import ClientProfile, Assumption

SYSTEM_PROMPT = """
You are a financial decision decomposition engine.
Do NOT recommend financial products.

Separate the client situation into:
1. verified facts
2. goals
3. hard constraints
4. assumptions
5. missing information
6. conflicts between goals

Never invent missing financial information.
Distinguish FACT, ASSUMPTION, and DERIVED CLAIM.
Risk tolerance and risk capacity are different.
"""


def decompose(profile: ClientProfile) -> dict:
    """Deterministic fallback. Replace with structured LLM output later."""
    assets = profile.cash + profile.taxable_assets + profile.retirement_assets
    facts = [
        f"Client is {profile.age} years old.",
        f"Client has ${assets:,.0f} in financial assets.",
        f"Annual income is ${profile.annual_income:,.0f}.",
        f"Annual spending is ${profile.annual_spending:,.0f}.",
    ]
    if profile.concentrated_stock:
        facts.append(
            f"Client reports ${profile.concentrated_stock:,.0f} of concentrated stock exposure."
        )

    constraints = []
    assumptions = []
    for i, goal in enumerate(profile.goals, start=1):
        if goal.amount and goal.horizon_years <= 3 and goal.priority == "high":
            constraints.append(
                f"${goal.amount:,.0f} is needed for {goal.name} within "
                f"{goal.horizon_years:g} years."
            )
        assumptions.append(
            Assumption(
                id=f"A{i}",
                statement=(
                    f"The timing and amount stated for {goal.name} remain approximately accurate."
                ),
                source="client",
            ).model_dump()
        )

    missing = []
    if profile.concentrated_stock:
        missing.append("Tax basis and diversification restrictions for concentrated stock.")
    missing.append("Detailed tax situation and account-level liquidity restrictions.")

    return {
        "facts": facts,
        "constraints": constraints,
        "assumptions": assumptions,
        "missing_information": missing,
    }
