"""Lab 07: Multi-Agent Parallel Fan-Out + Deterministic Rules Engine."""

from __future__ import annotations

import asyncio


async def income_agent(monthly_income: float) -> dict[str, float]:
    await asyncio.sleep(0.01)
    return {"verified_income": monthly_income}


async def debt_agent(monthly_debt: float) -> dict[str, float]:
    await asyncio.sleep(0.01)
    return {"verified_debt": monthly_debt}


def deterministic_underwriting_rule(income: float, debt: float) -> dict[str, object]:
    if income <= 0:
        raise ValueError("Income must be positive.")
    dti = round(debt / income, 4)
    decision = "AUTO_APPROVED" if dti <= 0.43 else "HUMAN_REVIEW_REQUIRED"
    return {"decision": decision, "dti_ratio": dti}


async def run_orchestration(monthly_income: float, monthly_debt: float) -> dict[str, object]:
    inc_res, debt_res = await asyncio.gather(
        income_agent(monthly_income),
        debt_agent(monthly_debt),
    )
    return deterministic_underwriting_rule(inc_res["verified_income"], debt_res["verified_debt"])


if __name__ == "__main__":
    print(asyncio.run(run_orchestration(10000.0, 2800.0)))
