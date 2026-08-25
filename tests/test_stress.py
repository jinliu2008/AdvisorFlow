from principia.engines.stress import stress_strategy


def test_stress_returns_all_scenarios():
    strategy = {
        "name": "balanced",
        "capital": 2_200_000,
        "equity": 0.65,
        "fixed_income": 0.35,
    }
    results = stress_strategy(strategy)
    assert len(results) == 3
    assert all("ending_value" in x for x in results)
