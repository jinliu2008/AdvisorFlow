STRATEGIES = {
    "conservative": {"equity": 0.45, "fixed_income": 0.55},
    "balanced": {"equity": 0.65, "fixed_income": 0.35},
    "growth": {"equity": 0.80, "fixed_income": 0.20},
}


def generate_strategies(long_term_capital: float) -> list[dict]:
    return [
        {"name": name, "capital": long_term_capital, **weights}
        for name, weights in STRATEGIES.items()
    ]


def select_strategy(strategies: list[dict], risk_tolerance: str) -> dict:
    preferred = {
        "conservative": "conservative",
        "moderate": "balanced",
        "moderate_high": "balanced",
        "aggressive": "growth",
    }[risk_tolerance]
    return next(s for s in strategies if s["name"] == preferred)
