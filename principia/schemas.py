from typing import Literal
from pydantic import BaseModel, Field


class Goal(BaseModel):
    name: str
    amount: float | None = None
    horizon_years: float
    priority: Literal["low", "medium", "high"]


class ClientProfile(BaseModel):
    age: int
    annual_income: float
    annual_spending: float
    cash: float
    taxable_assets: float
    retirement_assets: float
    concentrated_stock: float = 0
    risk_tolerance: Literal[
        "conservative", "moderate", "moderate_high", "aggressive"
    ]
    goals: list[Goal]


class Assumption(BaseModel):
    id: str
    statement: str
    source: Literal["client", "system", "derived"]


class DecisionState(BaseModel):
    facts: list[str] = Field(default_factory=list)
    constraints: list[str] = Field(default_factory=list)
    assumptions: list[Assumption] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    protected_capital: float = 0
    long_term_capital: float = 0
    strategies: list[dict] = Field(default_factory=list)
    stress_results: dict = Field(default_factory=dict)
    challenges: list[dict] = Field(default_factory=list)
    recommendation: dict | None = None
