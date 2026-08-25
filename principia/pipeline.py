from principia.engines.liquidity import calculate_protected_capital, total_assets
from principia.engines.portfolio import generate_strategies, select_strategy
from principia.engines.stress import stress_strategy
from principia.reasoning.decompose import decompose
from principia.reasoning.falsify import falsify


def analyze(profile):
    reasoning = decompose(profile)
    liquidity = calculate_protected_capital(profile)
    long_term_capital = max(
        total_assets(profile) - liquidity["protected_capital"], 0
    )
    strategies = generate_strategies(long_term_capital)
    stress_results = {
        strategy["name"]: stress_strategy(strategy)
        for strategy in strategies
    }
    recommendation = select_strategy(strategies, profile.risk_tolerance)
    challenges = falsify(profile, reasoning, recommendation)

    return {
        "reasoning": reasoning,
        "liquidity": liquidity,
        "long_term_capital": long_term_capital,
        "strategies": strategies,
        "stress_results": stress_results,
        "recommendation": recommendation,
        "challenges": challenges,
    }
