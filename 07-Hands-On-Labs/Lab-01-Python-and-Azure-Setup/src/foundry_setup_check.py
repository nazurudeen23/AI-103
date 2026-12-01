"""Lab 01: Validate Python & Microsoft Foundry project configuration."""

from __future__ import annotations

import argparse
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class FoundryConfig:
    """Validated configuration for connecting to a Microsoft Foundry project."""

    project_endpoint: str
    model_deployment: str


def load_config(
    endpoint_override: str | None = None,
    model_override: str | None = None,
) -> FoundryConfig:
    """Load and validate Foundry configuration from environment variables."""
    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass

    endpoint = (
        endpoint_override
        or os.getenv("PROJECT_ENDPOINT")
        or "https://example.services.ai.azure.com/api/projects/ai103-demo"
    ).strip()
    model = (model_override or os.getenv("MODEL_DEPLOYMENT_NAME") or "gpt-4o-mini").strip()

    if not endpoint.startswith("https://"):
        raise ValueError(f"PROJECT_ENDPOINT must start with https://, got: {endpoint!r}")
    if not model:
        raise ValueError("MODEL_DEPLOYMENT_NAME must not be empty.")

    return FoundryConfig(project_endpoint=endpoint, model_deployment=model)


def run_local_check(cfg: FoundryConfig) -> dict[str, object]:
    """Run a zero-cost local validation without calling Azure."""
    return {
        "mode": "local",
        "endpoint": cfg.project_endpoint,
        "model_deployment": cfg.model_deployment,
        "deployments": [cfg.model_deployment, "text-embedding-3-small"],
    }


def run_azure_check(cfg: FoundryConfig) -> dict[str, object]:
    """Connect to Microsoft Foundry using keyless DefaultAzureCredential."""
    from azure.ai.projects import AIProjectClient
    from azure.identity import DefaultAzureCredential

    client = AIProjectClient(
        endpoint=cfg.project_endpoint,
        credential=DefaultAzureCredential(),
    )
    deployments = [d.name for d in client.deployments.list()]
    return {
        "mode": "azure",
        "endpoint": cfg.project_endpoint,
        "model_deployment": cfg.model_deployment,
        "deployments": deployments,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 01: Microsoft Foundry setup check")
    parser.add_argument("--mode", choices=["local", "azure"], default="local")
    args = parser.parse_args()

    cfg = load_config()
    result = run_local_check(cfg) if args.mode == "local" else run_azure_check(cfg)
    print(f"[OK] Mode: {result['mode']}")
    print(f"[OK] Endpoint format valid: {result['endpoint']}")
    print(f"[OK] Deployments: {result['deployments']}")


if __name__ == "__main__":
    main()
