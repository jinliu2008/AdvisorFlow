from principia.schemas import ClientProfile


def total_assets(profile: ClientProfile) -> float:
    return profile.cash + profile.taxable_assets + profile.retirement_assets


def calculate_protected_capital(
    profile: ClientProfile,
    emergency_months: int = 12,
) -> dict:
    emergency_reserve = (profile.annual_spending / 12) * emergency_months
    near_term_goals = sum(
        goal.amount or 0
        for goal in profile.goals
        if goal.horizon_years <= 3 and goal.priority == "high"
    )
    protected = emergency_reserve + near_term_goals
    return {
        "emergency_reserve": emergency_reserve,
        "near_term_goals": near_term_goals,
        "protected_capital": protected,
    }
