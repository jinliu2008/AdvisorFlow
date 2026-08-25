SCENARIOS = {
    "equity_crash": {"equity": -0.35, "fixed_income": 0.02},
    "recession": {"equity": -0.25, "fixed_income": 0.05},
    "rate_shock": {"equity": -0.10, "fixed_income": -0.08},
}


def stress_strategy(strategy: dict) -> list[dict]:
    results = []
    for scenario, shocks in SCENARIOS.items():
        portfolio_return = (
            strategy["equity"] * shocks["equity"]
            + strategy["fixed_income"] * shocks["fixed_income"]
        )
        results.append(
            {
                "scenario": scenario,
                "return": portfolio_return,
                "ending_value": strategy["capital"] * (1 + portfolio_return),
            }
        )
    return results
