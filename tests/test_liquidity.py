import json
from pathlib import Path
from principia.schemas import ClientProfile
from principia.engines.liquidity import calculate_protected_capital


def test_protected_capital():
    data = json.loads(
        (Path(__file__).parents[1] / "examples" / "complex_client.json").read_text()
    )
    profile = ClientProfile.model_validate(data)
    result = calculate_protected_capital(profile)
    assert result["emergency_reserve"] == 200000
    assert result["near_term_goals"] == 800000
    assert result["protected_capital"] == 1000000
