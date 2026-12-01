"""Lab 02: Foundry Model Deployment Tier & TPM Capacity Planner."""

from __future__ import annotations

import argparse
import os
from dataclasses import dataclass


VALID_RESIDENCIES = {"single_region", "eu_data_zone", "us_data_zone", "global"}


@dataclass(frozen=True)
class DeploymentRequest:
    task_complexity: str  # "low" or "high"
    residency: str        # "single_region", "eu_data_zone", "us_data_zone", "global"
    strict_latency_sla: bool
    steady_high_volume: bool
    requests_per_minute: int
    avg_tokens_per_request: int


def plan_deployment(req: DeploymentRequest) -> dict[str, object]:
    """Recommend Foundry model class, deployment tier, and TPM quota."""
    if req.residency not in VALID_RESIDENCIES:
        raise ValueError(f"Unsupported residency: {req.residency!r}")
    if req.requests_per_minute <= 0 or req.avg_tokens_per_request <= 0:
        raise ValueError("requests_per_minute and avg_tokens_per_request must be positive.")

    model_class = (
        "SLM (e.g., gpt-4o-mini / Phi-4)"
        if req.task_complexity == "low"
        else "LLM (e.g., gpt-4o)"
    )

    if req.strict_latency_sla and req.steady_high_volume:
        tier = "Provisioned Throughput (PTU) + Global Standard Spillover"
    elif req.residency == "eu_data_zone":
        tier = "Data Zone Standard (EU)"
    elif req.residency == "us_data_zone":
        tier = "Data Zone Standard (US)"
    elif req.residency == "single_region":
        tier = "Standard (Regional)"
    else:
        tier = "Global Standard"

    estimated_tpm = req.requests_per_minute * req.avg_tokens_per_request
    return {
        "deployment_tier": tier,
        "model_class": model_class,
        "estimated_tpm": estimated_tpm,
    }


def list_live_deployments() -> list[str]:
    from azure.ai.projects import AIProjectClient
    from azure.identity import DefaultAzureCredential

    client = AIProjectClient(
        endpoint=os.environ["PROJECT_ENDPOINT"],
        credential=DefaultAzureCredential(),
    )
    return [d.name for d in client.deployments.list()]


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 02: Foundry Deployment Planner")
    parser.add_argument("--mode", choices=["local", "azure"], default="local")
    args = parser.parse_args()

    if args.mode == "azure":
        print("Live deployments:", list_live_deployments())
        return

    s1 = DeploymentRequest("high", "global", True, True, 120, 1500)
    s2 = DeploymentRequest("low", "eu_data_zone", False, False, 60, 500)
    print(plan_deployment(s1))
    print(plan_deployment(s2))


if __name__ == "__main__":
    main()
